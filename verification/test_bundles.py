"""Compare every Flightdeck bundle entry point with its float64 reference on the requested IREE devices."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import platform
import subprocess
import tempfile

import iree.runtime as runtime
import numpy as np

from fixtures import inputs
from specs import specs
from test_gpu import exporter, host, reference


SHAPES = ((2, 3), (1, 4))
SEEDS = (12, 96)


def export_workflow(spec):
    slug = spec['slug']
    graph = subprocess.check_output([exporter, 'bundle', slug, '2x3', '1x4', '2x3'], timeout=30)
    assert graph.startswith(b'module {\n') and graph.endswith(b'\n}\n')
    assert graph.count(b'func.func @main_2x3(') == graph.count(b'func.func @main_1x4(') == 1
    functions = graph[len(b'module {\n'):-len(b'\n}\n')]
    # Give each module a distinct function prefix so all 100 exports compile together.
    return functions.replace(b'func.func @main_', b'func.func @' + slug.replace('-', '_').encode() + b'_')


def check_device(source, driver, compiler):
    image = source.with_suffix('.' + driver + '.vmfb')
    target = ['--iree-hal-target-backends=vulkan-spirv'] if driver == 'vulkan' else [
        '--iree-hal-target-backends=llvm-cpu', '--iree-llvmcpu-target-cpu=host']
    subprocess.run([compiler, source, *target, '-o', image], check=True, timeout=300)
    config = runtime.Config(driver)
    module = runtime.load_vm_flatbuffer(image.read_bytes(), driver=driver)
    tensors = values = 0
    maximum_error = 0.0
    for index, spec in enumerate(specs):
        for rows, cols in SHAPES:
            name = f"{spec['slug'].replace('-', '_')}_{rows}x{cols}"
            for seed in SEEDS:
                arguments = inputs(spec, rows, cols, seed + index)
                results = module[name](*arguments.values())
                targets = reference(spec, arguments)
                for field, result, target in zip(spec['outputs'], results, targets, strict=True):
                    actual = host(result, config, 'cpu' if driver == 'local-task' else 'vulkan')
                    np.testing.assert_allclose(actual, target, atol=4e-5, rtol=4e-5, err_msg=f'{driver} {name} {field}')
                    tensors += 1
                    values += actual.size
                    maximum_error = max(maximum_error, float(np.max(np.abs(actual - target))))
    return {'driver': driver, 'output_tensors': tensors, 'output_values': values, 'maximum_absolute_error': maximum_error}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--device', action='append', choices=['local-task', 'vulkan'])
    parser.add_argument('--iree-compile', default='iree-compile')
    parser.add_argument('--json', type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory)/'workflows.mlir'
        with ThreadPoolExecutor(3) as workers:
            bodies = b'\n'.join(workers.map(export_workflow, specs))
        source.write_bytes(b'module {\n' + bodies + b'\n}\n')
        measurements = [check_device(source, device, args.iree_compile) for device in (args.device or ['local-task', 'vulkan'])]
    report = {'exporter': subprocess.check_output([exporter, '--version'], text=True).strip(),
              'exporter_sha256': hashlib.sha256(exporter.read_bytes()).hexdigest(),
              'platform': platform.system() + ' ' + platform.machine(), 'iree_runtime': version('iree-base-runtime'),
              'iree_compiler': version('iree-base-compiler'), 'numpy': np.__version__, 'workflows': len(specs),
              'shapes': SHAPES, 'seed_offsets': SEEDS, 'rtol': 4e-5, 'atol': 4e-5, 'measurements': measurements}
    data = json.dumps(report, indent=2) + '\n'
    print(data, end='')
    if args.json:
        args.json.write_text(data, encoding='utf-8')


if __name__ == '__main__':
    main()
