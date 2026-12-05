"""Compare each native export with the checked-in package API from the same source revision."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess


def run(command, cwd=None):
    result = subprocess.run(command, cwd=cwd, capture_output=True, timeout=120, check=True)
    if result.stderr:
        raise RuntimeError(result.stderr.decode(errors="replace"))
    return result.stdout


def bundle_from_singles(executable, slug):
    shapes = ((2, 3), (1, 4))
    bodies = []
    for rows, width in shapes:
        module = run([executable, slug, str(rows), str(width)])
        assert module.startswith(b"module {\n") and module.endswith(b"\n}\n"), slug
        body = module[len(b"module {\n"):-len(b"\n}\n")]
        assert body.count(b"@main(") == 1 and f"tensor<{rows}x{width}xf32>".encode() in body
        bodies.append(body.replace(b"@main(", f"@main_{rows}x{width}(".encode()))
    return b"module {\n" + b"\n".join(bodies) + b"\n}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path)
    parser.add_argument("compiler", type=Path)
    parser.add_argument("source", type=Path)
    parser.add_argument("--legacy", action="store_true")
    args = parser.parse_args()
    executable, compiler, source = (p.resolve() for p in (args.executable, args.compiler, args.source))
    slugs = [p["slug"] for p in json.loads((source / "catalog.json").read_bytes())]
    assert len(slugs) == len(set(slugs)) == 50
    if not args.legacy:
        assert run([executable, "--version"]) == b"flightdeck 0.4.0\n"
        assert run([executable, "list"]).decode().splitlines() == slugs
        assert b"bundle WORKFLOW" in run([executable, "--help"])

    def check(slug):
        expected = bundle_from_singles(executable, slug)
        package = source / "packages" / ("fd_" + slug.replace("-", "_"))
        reference = run([compiler, "native-run", "batch_cli.blyx", "--", "2x3", "1x4", "2x3"], cwd=package)
        assert expected == reference, f"{slug} single-shape exports differ from the package"
        if not args.legacy:
            actual = run([executable, "bundle", slug, "2x3", "1x4", "2x3"])
            signature = run([executable, slug, "2", "3"]).splitlines()[1]
            inputs, outputs = (side.count(b"tensor<2x3xf32>") for side in signature.split(b" -> "))
            assert inputs and outputs
            expected_plan = f"input_bytes\toutput_bytes\ttotal_bytes\n{24*inputs}\t{24*outputs}\t{24*(inputs+outputs)}\n"
            assert run([executable, "plan", slug, "2", "3"]).decode() == expected_plan, slug
            assert run([executable, "peak-io", slug, "2x3", "3x4", "2x3"]) == f"{48*(inputs+outputs)}\n".encode(), slug
            assert actual == reference, f"{slug} bundled output differs from the package"

    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(check, slugs))

    invalid = [[], ["unknown", "2", "7"], ["logistic-loss", "0", "4"],
               ["logistic-loss", "2", "3x"], ["logistic-loss", "1048576", "1048576"]]
    if not args.legacy:
        invalid.extend([["peak-io", "unknown", "2x3"], ["peak-io", "adamw-step", "2x3", "3x0"]])
        invalid.extend([["plan", "unknown", "2", "3"], ["plan", "adamw-step", "0", "2"]])
        for bad in ("", "3", "2X3", "2x3x1", "0x3", "02x3", "1x00", "1x1048577", "65536x65536"):
            invalid.append(["bundle", "adamw-step", "2x3", bad])
        invalid.extend([["bundle", "adamw-step"], ["bundle", "unknown", "1x1"]])
    for arguments in invalid:
        result = subprocess.run([executable, *arguments], capture_output=True, timeout=15)
        assert (result.returncode, result.stdout) == (2, b"") and result.stderr, (arguments, result)
    print(f"50 workflows, 100 single-shape exports and {len(invalid)} error cases passed.")
    if not args.legacy:
        print("All 50 multi-shape exports match the corresponding Blyx packages byte for byte.")


if __name__ == "__main__":
    main()
