"""Build and test an exporter from the selected checkout, then package the tested executable."""
import argparse
import gzip
import hashlib
import io
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
import zipfile


ROOT = Path(__file__).resolve().parents[1]
COMPILERS = {
    ("Windows", "amd64"): ("windows-x64", "x86_64-pc-windows-msvc.zip",
                          "d612afc1d5f45f855becb5bd2ae262a3a51a577bfe6144ff3c5562b46af13e9c"),
    ("Linux", "x86_64"): ("linux-x64", "x86_64-unknown-linux-gnu.tar.gz",
                         "94f6f6b3ac8d048dee83d508f68e8d633e6c341eb8cc87d4eef30bcfd85eadab"),
    ("Darwin", "arm64"): ("macos-arm64", "aarch64-apple-darwin.tar.gz",
                         "50f96ca0752a780f172c2bbc4bd8f4cf61bd2810a6c985f1d51e6b0c22d4b30b"),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--legacy", action="store_true")
    parser.add_argument("--compiler-archive", type=Path)
    args = parser.parse_args()
    source, destination = args.source.resolve(), args.destination.resolve()
    target, suffix, expected = COMPILERS[(platform.system(), platform.machine().lower())]
    destination.mkdir(parents=True, exist_ok=True)
    if args.compiler_archive:
        data = args.compiler_archive.read_bytes()
    else:
        url = "https://github.com/Rahulchaube1/blyxxxx/releases/download/v0.2.3/blyx-v0.2.3-" + suffix
        with urllib.request.urlopen(url, timeout=90) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError("Downloaded compiler differs from the pinned Blyx release")
    with tempfile.TemporaryDirectory(prefix="flightdeck-release-") as temp:
        directory = Path(temp)
        if os.name == "nt":
            compiler = directory / "blyxc.exe"
            with zipfile.ZipFile(io.BytesIO(data)) as archive:
                compiler.write_bytes(archive.read("blyxc.exe"))
            executable = directory / "flightdeck.exe"
        else:
            compiler = directory / "blyxc"
            with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
                compiler.write_bytes(archive.extractfile("blyxc").read())
            compiler.chmod(0o755)
            executable = directory / "flightdeck"
        subprocess.run([compiler, "build", "main.blyx", "-o", executable], cwd=source, check=True)
        check = [sys.executable, str(ROOT / "verification/check_exporter.py"),
                 str(executable), str(compiler), str(source)]
        if args.legacy:
            check.append("--legacy")
        subprocess.run(check, check=True)
        if os.name == "nt":
            shutil.copyfile(executable, destination / "flightdeck-windows-x64.exe")
        else:
            with (destination / f"flightdeck-{target}.tar.gz").open("wb") as stream:
                with gzip.GzipFile(filename="", fileobj=stream, mode="wb", mtime=0) as gz:
                    with tarfile.open(fileobj=gz, mode="w", format=tarfile.USTAR_FORMAT) as archive:
                        member = tarfile.TarInfo("flightdeck")
                        member.size, member.mode = executable.stat().st_size, 0o755
                        with executable.open("rb") as binary:
                            archive.addfile(member, binary)


if __name__ == "__main__":
    main()
