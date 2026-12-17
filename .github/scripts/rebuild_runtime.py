"""Update GregTech and Hodgepodge in a verified runtime snapshot, preserving all other locked files."""

import argparse
import io
import json
from pathlib import Path
import subprocess
import zipfile

from build_pack import ROOT, digest, fetch, validate_lock, write_zip


def rebuild(args):
    source = json.loads((ROOT / "release/runtime-source.json").read_bytes())
    base_tag = source["base_pack_tag"]
    tag_ref = f"refs/tags/{base_tag}"
    subprocess.run(["git", "check-ref-format", tag_ref], cwd=ROOT, check=True)
    base_lock = json.loads(
        subprocess.check_output(
            ["git", "show", f"{tag_ref}:release/runtime.lock.json"], cwd=ROOT
        )
    )
    validate_lock(base_lock)
    if args.base_prism:
        base_archive = args.base_prism
    else:
        archive_bytes = (
            args.base_runtime.read_bytes()
            if args.base_runtime
            else fetch(base_lock["url"], base_lock["sha256"])
        )
        if digest(archive_bytes) != base_lock["sha256"]:
            raise ValueError("Base snapshot checksum mismatch")
        base_archive = io.BytesIO(archive_bytes)
    with zipfile.ZipFile(base_archive) as archive:
        if not args.base_prism and sorted(archive.namelist()) != sorted(e["path"] for e in base_lock["files"]):
            raise ValueError("Base snapshot inventory does not match the lock")
        files = {}
        for entry in base_lock["files"]:
            name = entry["path"]
            member = ".minecraft/" + name if args.base_prism and not name.startswith("libraries/") else name
            data = archive.read(member)
            if len(data) != entry["size"] or digest(data) != entry["sha256"]:
                raise ValueError(f"Base snapshot checksum mismatch: {name}")
            files[name] = data
    # The IIS fork owns the high-altitude deposits, including the NEI profiles.
    for name in source.get("remove", []):
        if not name.startswith("mods/") or name not in files:
            raise ValueError(f"Unknown runtime mod removal: {name}")
        del files[name]
        base_lock["files"] = [entry for entry in base_lock["files"] if entry["path"] != name]
    gregtech_name = f"gregtech-{source['gregtech_tag']}.jar"
    if args.gregtech.name != gregtech_name or not zipfile.is_zipfile(args.gregtech):
        raise ValueError(f"Expected a valid {gregtech_name}")
    old = [e for e in base_lock["files"] if e["path"].startswith("mods/gregtech-")]
    if len(old) != 1:
        raise ValueError("Expected precisely one GregTech entry")
    previous = old[0]
    del files[previous["path"]]
    name = f"mods/{gregtech_name}"
    data = args.gregtech.read_bytes()
    files[name] = data
    previous.update(path=name, size=len(data), sha256=digest(data))
    hp = source["hodgepodge"]
    version = hp["version"]
    name = f"mods/hodgepodge-{version}.jar"
    old_hp, = (e for e in base_lock["files"] if e["path"].startswith("mods/hodgepodge-"))
    data = fetch(
        f"https://github.com/GTNewHorizons/Hodgepodge/releases/download/{version}/hodgepodge-{version}.jar",
        hp["sha256"], cache=ROOT / ".pack-cache/extra" / hp["sha256"],
    )
    del files[old_hp["path"]]
    files[name] = data
    old_hp.update(path=name, size=len(data), sha256=hp["sha256"])
    archive_path = args.output / f"{args.runtime_tag}.zip"
    write_zip(archive_path, files)
    base_lock["files"].sort(key=lambda entry: entry["path"])
    base_lock["url"] = (
        f"https://github.com/{args.repository}/releases/download/"
        f"{args.runtime_tag}/{archive_path.name}"
    )
    base_lock["sha256"] = digest(archive_path.read_bytes())
    validate_lock(base_lock)
    (args.output / "runtime.lock.json").write_text(
        json.dumps(base_lock, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Built {archive_path} with {len(files)} verified runtime entries")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime-tag", required=True)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--gregtech", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    base = parser.add_mutually_exclusive_group()
    base.add_argument("--base-runtime", type=Path)
    base.add_argument("--base-prism", type=Path)
    rebuild(parser.parse_args())
