"""Execute the exported logistic-loss graph and compare every result with the expected loss and gradient."""
import argparse
import math
from pathlib import Path
import re
import subprocess
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exporter", type=Path)
    parser.add_argument("--device", choices=("local-task", "vulkan"), default="local-task")
    parser.add_argument("--iree-compile", default="iree-compile")
    parser.add_argument("--iree-run", default="iree-run-module")
    parser.add_argument("--legacy", action="store_true")
    args = parser.parse_args()
    exporter = args.exporter.resolve()
    shapes = ((1, 4),) if args.legacy else ((2, 3), (1, 4))
    export = ["logistic-loss", "1", "4"] if args.legacy else ["bundle", "logistic-loss", "2x3", "1x4", "2x3"]
    module = subprocess.check_output([exporter, *export], timeout=20)
    with tempfile.TemporaryDirectory() as tmp:
        graph, vm = Path(tmp)/"program.mlir", Path(tmp)/"program.vmfb"
        graph.write_bytes(module)
        compile_args = ["--iree-hal-target-backends=vulkan-spirv"] if args.device == "vulkan" else [
            "--iree-hal-target-backends=llvm-cpu", "--iree-llvmcpu-target-cpu=generic"]
        subprocess.run([args.iree_compile, graph, *compile_args, "-o", vm], timeout=120, check=True)
        for rows, width in shapes:
            shape = f"{rows}x{width}xf32"
            count = rows * width
            labels = [i % 2 for i in range(count)]
            symbol = "main" if args.legacy else f"main_{rows}x{width}"
            command = [args.iree_run, "--device=" + args.device, "--module=" + str(vm), "--function=" + symbol,
                       "--input=" + shape + "=" + " ".join("0" for _ in labels),
                       "--input=" + shape + "=" + " ".join(map(str, labels))]
            output = subprocess.check_output(command, timeout=120).decode()
            results = [line.split("=", 1)[1] for line in output.splitlines() if line.startswith(shape + "=")]
            if len(results) != 2:
                raise ValueError(f"Expected two output tensors, got {output!r}")
            references = [[math.log(2)] * count, [0.5 - n for n in labels]]
            for result, expected in zip(results, references):
                actual = [float(x) for x in re.findall(r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[Ee][-+]?\d+)?", result)]
                assert len(actual) == len(expected) and all(math.isclose(x, y, abs_tol=4e-5, rel_tol=4e-5)
                                                           for x, y in zip(actual, expected)), (symbol, actual, expected)
            print(f"{args.device} {symbol}: all {2 * count} loss and gradient values matched")


if __name__ == "__main__":
    main()
