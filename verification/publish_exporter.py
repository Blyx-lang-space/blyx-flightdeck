"""Publish the tested CLI files without replacing existing assets or moving the release tag."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener


REPO = os.environ.get("GITHUB_REPOSITORY", "")
REPOSITORY_ID = "1474286763"
BINARIES = ("flightdeck-linux-x64.tar.gz", "flightdeck-macos-arm64.tar.gz", "flightdeck-windows-x64.exe")
BEGIN = "<!-- flightdeck-exporter-downloads -->"
END = "<!-- end-flightdeck-exporter-downloads -->"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, *args):
        return None


def github(method, path, payload=None, *, upload=False, missing=False):
    host = "uploads.github.com" if upload else "api.github.com"
    if not path.startswith("/") or path.startswith("//"):
        raise ValueError("Unexpected GitHub API route")
    headers = {"Authorization": "Bearer " + os.environ["GH_TOKEN"],
               "Accept": "application/vnd.github+json", "User-Agent": "Flightdeck-release"}
    if upload:
        data = payload
        headers["Content-Type"] = "application/octet-stream"
    else:
        data = json.dumps(payload).encode() if payload is not None else None
        headers["Content-Type"] = "application/json"
    request = Request(f"https://{host}/repos/{REPO}{path}", data=data, headers=headers, method=method)
    try:
        with build_opener(NoRedirect()).open(request, timeout=120) as response:
            return json.load(response)
    except HTTPError as error:
        if missing and error.code == 404:
            return None
        raise RuntimeError(f"GitHub {method} {path} returned {error.code}") from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("dist", type=Path)
    parser.add_argument("tag")
    args = parser.parse_args()
    if os.environ.get("GITHUB_REPOSITORY_ID") != REPOSITORY_ID or REPO.casefold() not in {"rahulchaube1/blyx-flightdeck", "blyx-lang-space/blyx-flightdeck"} or not re.fullmatch(r"v\d+\.\d+\.\d+", args.tag):
        raise ValueError("Unexpected repository or version tag")
    source, dist, tag = args.source.resolve(), args.dist.resolve(), args.tag
    rev = subprocess.check_output(["git", "-C", source, "rev-parse", "HEAD"], text=True).strip()
    ref = github("GET", f"/git/ref/tags/{tag}")["object"]
    if ref["type"] == "tag":
        ref = github("GET", "/git/tags/" + ref["sha"])["object"]
    if ref["sha"] != rev or ref["type"] != "commit":
        raise ValueError("Release tag differs from the tested checkout")
    if set(p.name for p in dist.iterdir()) != set(BINARIES):
        raise ValueError("Expected one tested exporter from each platform")
    source_name = "flightdeck-sources.zip"
    subprocess.run(["git", "-C", source, "archive", "--format=zip", "-o", dist/source_name, "HEAD"], check=True)
    names = sorted((*BINARIES, source_name))
    hashes = {name: hashlib.sha256((dist/name).read_bytes()).hexdigest() for name in names}
    (dist/"SHA256SUMS").write_bytes("".join(f"{hashes[n]}  {n}\n" for n in names).encode())
    hashes["SHA256SUMS"] = hashlib.sha256((dist/"SHA256SUMS").read_bytes()).hexdigest()

    release = github("GET", "/releases/tags/" + tag, missing=True)
    if not release:
        release = next((r for r in github("GET", "/releases?per_page=30") if r["tag_name"] == tag), None)
    if not release:
        release = github("POST", "/releases", {"tag_name": tag, "target_commitish": rev, "draft": True,
                         "prerelease": False, "name": "Blyx Flightdeck exporter " + tag[1:]})
    asset_route = f"/releases/{release['id']}/assets"
    assets = {a["name"]: a for a in github("GET", asset_route)}
    for name, expected in hashes.items():
        file = dist/name
        asset = assets.get(name)
        if asset is None:
            asset = github("POST", asset_route + "?name=" + name, file.read_bytes(), upload=True)
        if asset.get("digest") != "sha256:" + expected or asset["size"] != file.stat().st_size:
            raise ValueError(f"Published asset {name} differs from the tested bytes")

    section = ["### Native exporter downloads", "",
               "Choose Windows x64, Linux x64 or macOS Arm64. Verify the file against `SHA256SUMS`. The Unix archives each contain a `flightdeck` executable.",
               "", "`flightdeck WORKFLOW ROWS WIDTH` exports a single StableHLO function named `@main`."]
    if tag == "v0.2.0":
        section.append("For multiple shapes at this tag, run the corresponding package's `batch_cli.blyx` from the source archive.")
    else:
        section.append("`flightdeck bundle WORKFLOW ROWSxWIDTH [ROWSxWIDTH ...]` exports one named function per distinct shape. Run `flightdeck list` for all 50 workflows.")
    if tag == "v0.4.0":
        section.append("Run `flightdeck peak-io WORKFLOW ROWSxWIDTH [ROWSxWIDTH ...]` to get the largest declared input-plus-output byte count across independently run shapes.")
    if tag in ("v0.3.0", "v0.4.0"):
        section.append("Use `flightdeck plan WORKFLOW ROWS WIDTH` to report the declared input and output bytes of the selected FP32 graph.")
    section.extend(["", f"The three native builds used [{rev[:12]}](https://github.com/{REPO}/tree/{rev}) and compared their output with the Blyx package APIs."])
    notes = (release.get("body") or "").strip()
    if BEGIN in notes:
        before, rest = notes.split(BEGIN, 1)
        _, after = rest.split(END, 1)
        notes = (before.strip() + "\n\n" + after.strip()).strip()
    body = (notes + "\n\n" + BEGIN + "\n" + "\n".join(section) + "\n" + END).strip()
    update = {"body": body, "draft": False}
    if release["draft"]:
        update["make_latest"] = "true"
    published = github("PATCH", f"/releases/{release['id']}", update)
    print(published["html_url"])
    for name, checksum in hashes.items():
        print(checksum, name)


if __name__ == "__main__":
    main()
