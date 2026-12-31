#!/usr/bin/env python3
"""Build IIS distributions from tracked pack sources and a pinned binary snapshot."""
import argparse
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[2]
# Only the ZIPs listed in resourcepack-overrides.json belong in the client.
SOURCE_DIRS = {"config", "scripts", "resources"}
CLIENT_ONLY = (
    "angelica-", "betterachievements-", "bettercrashes-", "betterloadingscreen_", "betterloadingscreen-",
    "chromatictooltips", "controlling-", "coretweaks-", "craftpresence-", "custommainmenu-",
    "defaultworldgenerator-", "duradisplay-", "esm-legacy-", "iis-orbit-", "ingameinfoxml-", "journeymap-",
    "mousetweaks-", "overloadedarmorbar-", "resourceloader-", "simpleskinbackport-",
    "tconinventorytabs-", "txloader-", "unilib-",
)


def safe_path(value):
    path = PurePosixPath(value)
    if not value or "\\" in value or path.is_absolute() or ".." in path.parts or ":" in value:
        raise ValueError(f"Unsafe archive path: {value!r}")
    return path


def version_name(value):
    if not re.fullmatch(r"v?\d[A-Za-z0-9._+-]{0,79}", value):
        raise ValueError("Version must start with a number (optionally v) and contain only letters, digits, . _ + -")
    return value


def digest(data, algorithm="sha256"):
    return hashlib.new(algorithm, data).hexdigest()


def fetch(url, expected, algorithm="sha256", cache=None):
    if not url.startswith("https://"):
        raise ValueError(f"HTTPS required: {url}")
    if cache and cache.is_file():
        data = cache.read_bytes()
        if digest(data, algorithm) == expected:
            return data
    request = urllib.request.Request(url, headers={"User-Agent": "IIS-Modpack-Build/1.0"})
    with urllib.request.urlopen(request, timeout=180) as response:
        data = response.read()
    if digest(data, algorithm) != expected:
        raise ValueError(f"Checksum mismatch: {url}")
    if cache:
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_bytes(data)
    return data


def write_zip(path, files):
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for name, content in sorted(files.items()):
            safe_path(name)
            info = zipfile.ZipInfo(name, (2000, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            mode = 0o755 if name.endswith(".sh") else 0o644
            info.external_attr = (0o100000 | mode) << 16
            archive.writestr(info, content)


def tracked_sources(root=ROOT):
    result = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode().split("\0")
    return {name: (root / name).read_bytes() for name in result
            if name and (safe_path(name).parts[0] in SOURCE_DIRS or name == "GregTech_ru_RU.lang")
            and not name.startswith("config/CustomOreGen/")
            and ".bak" not in name and (root / name).is_file()}


def snapshot(args):
    instance = args.instance.resolve()
    game = instance / "minecraft"
    files, inventory = {}, []
    candidates = list((game / "mods").glob("*.jar"))
    for folder in ["1.7.10", "ic2"]:
        candidates += list((game / "mods" / folder).glob("*.jar"))
    candidates += list((game / "resourcepacks").glob("*.zip"))
    candidates += list((instance / "libraries").glob("*.jar"))
    for source in sorted(candidates):
        if source.is_symlink():
            raise ValueError(f"Symlink in runtime: {source}")
        relative = source.relative_to(game) if source.is_relative_to(game) else source.relative_to(instance)
        name = relative.as_posix()
        # The shared distribution supplies the core on both sides.
        if name.startswith("mods/") and source.name.lower().startswith(("idealindustrialcoremod-", "iis-orbit-")):
            continue
        if args.gregtech and source.name.startswith("gregtech-"):
            source = args.gregtech
            name = "mods/" + source.name
        data = source.read_bytes()
        side = "client" if name.startswith("resourcepacks/") or source.name.lower().startswith(CLIENT_ONLY) else "both"
        files[name] = data
        inventory.append({"path": name, "side": side, "size": len(data), "sha256": digest(data)})
    if not any(n.startswith("mods/gregtech-") for n in files):
        raise ValueError("GregTech jar missing")
    write_zip(args.output, files)
    lock = {"schema": 1, "url": args.url, "sha256": digest(args.output.read_bytes()),
            "files": sorted(inventory, key=lambda x: x["path"])}
    (ROOT / "release/runtime.lock.json").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
    print(f"Captured {len(files)} dependencies: {args.output} ({args.output.stat().st_size:,} bytes)")


def validate_lock(lock):
    if lock.get("schema") != 1 or not re.fullmatch(r"[0-9a-f]{64}", lock.get("sha256", "")):
        raise ValueError("Invalid runtime lock")
    seen = set()
    for entry in lock["files"]:
        path = safe_path(entry["path"])
        if path.parts[0] not in {"mods", "libraries", "resourcepacks"} or entry["side"] not in {"both", "client", "server"}:
            raise ValueError(f"Invalid runtime entry: {entry}")
        if path.as_posix().casefold() in seen:
            raise ValueError(f"Duplicate runtime entry: {path}")
        seen.add(path.as_posix().casefold())
        if not re.fullmatch(r"[0-9a-f]{64}", entry["sha256"]) or entry["size"] <= 0:
            raise ValueError(f"Invalid runtime checksum/size: {path}")


def shared_core(root):
    """Verify the same local build for both sides, before adding it to either ZIP."""
    manifest = root / "release/ideal-core.json"
    if not manifest.exists():
        if list((root / "raw/shared/mods").glob("IdealIndustrialCoreMod-*.jar")):
            raise ValueError("Missing shared core manifest")
        return None
    entry = json.loads(manifest.read_text(encoding="utf-8"))
    name = entry["file"]
    if not re.fullmatch(r"IdealIndustrialCoreMod-\d+\.\d+\.\d+\.jar", name):
        raise ValueError(f"Invalid core filename: {name}")
    data = (root / "raw/shared/mods" / name).read_bytes()
    if digest(data) != entry["sha256"]:
        raise ValueError(f"Core checksum mismatch: {name}")
    with zipfile.ZipFile(io.BytesIO(data)) as jar:
        info, = json.loads(jar.read("mcmod.info"))
        if info["modid"] != "idealindustrialcore" or name != f"IdealIndustrialCoreMod-{info['version']}.jar":
            raise ValueError("Core metadata mismatch")
    return "mods/" + name, data


def install_core(core, client, server):
    if not core:
        return
    name, data = core
    for path in (*client, *server):
        if PurePosixPath(path).name.lower().startswith(("iis-orbit-", "idealindustrialcoremod-")) and path.endswith(".jar"):
            raise ValueError(f"Conflicting core mod: {path}")
    client[".minecraft/" + name] = server[name] = data


def check():
    if not shared_core(ROOT):
        raise ValueError("Missing IdealIndustrialCoreMod distribution")
    if list((ROOT / "raw/prism/.minecraft/mods").glob("iis-orbit-*.jar")):
        raise ValueError("Remove IIS Orbit from the Prism template before enabling IdealIndustrialCoreMod")
    lock = json.loads((ROOT / "release/runtime.lock.json").read_text())
    validate_lock(lock)
    for entry in json.loads((ROOT / "release/extra-mods.json").read_text()):
        if safe_path(entry["path"]).parts[0] != "mods" or entry["side"] not in {"both", "client", "server"}:
            raise ValueError(f"Invalid extra mod: {entry}")
        if not entry["url"].startswith("https://") or not re.fullmatch(r"[0-9a-f]{64}", entry["sha256"]):
            raise ValueError(f"Invalid extra mod checksum: {entry}")
    overrides_path = ROOT / "release/resourcepack-overrides.json"
    if overrides_path.is_file():
        overrides = json.loads(overrides_path.read_text(encoding="utf-8"))
        for name in overrides.get("remove", []):
            safe_path(name)
            if not name.startswith("resourcepacks/"):
                raise ValueError(f"Invalid resource pack removal: {name}")
        for name in overrides.get("from_repo", []):
            path = safe_path(name)
            if path.parts[0] != "resourcepacks":
                raise ValueError(f"Invalid resource pack override: {name}")
            if not (ROOT / name).is_file():
                raise ValueError(f"Missing resource pack override file: {name}")
    for item in json.loads((ROOT / "raw/server/libraries.json").read_text()):
        safe_path(item["path"])
        if not item["url"].startswith("https://") or not re.fullmatch(r"[a-f0-9]{40}", item["sha1"]):
            raise ValueError(f"Invalid server dependency: {item}")
    components = json.loads((ROOT / "raw/prism/mmc-pack.json").read_text())["components"]
    for component in components:
        if (ROOT / "raw/prism/patches" / (component["uid"] + ".json")).is_file():
            json.loads((ROOT / "raw/prism/patches" / (component["uid"] + ".json")).read_text())
    print(f"Manifest valid: {len(lock['files'])} pinned runtime files")
    return lock


def include_backpacks(data):
    """Allow IIS storage and trading recipes during GregTech post-init."""
    required = {
        "assets/gregtech/iis/pack-mods.txt": (b"adventurebackpack", b"backpack", b"vendingmachine"),
        "assets/gregtech/iis/original-machine-names.txt": (
            b"multimachine.vendingmachine", b"hatch.vendinguplink.me"),
    }
    output = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(data)) as source:
        changes = {}
        for path, names in required.items():
            content = source.read(path)
            missing = [name for name in names if name not in content.splitlines()]
            if missing:
                changes[path] = content.rstrip(b"\r\n") + b"\n" + b"\n".join(missing) + b"\n"
        if not changes:
            return data
        with zipfile.ZipFile(output, "w") as target:
            for info in source.infolist():
                content = changes[info.filename] if info.filename in changes else source.read(info)
                target.writestr(info, content)
    return output.getvalue()


def build(args):
    version = version_name(args.version)
    lock = check()
    cache = args.cache.resolve()
    runtime = args.runtime or cache / "runtime" / (lock["sha256"] + ".zip")
    if args.runtime:
        if digest(runtime.read_bytes()) != lock["sha256"]:
            raise ValueError("Local runtime archive checksum mismatch")
    else:
        fetch(lock["url"], lock["sha256"], cache=runtime)
    client, server = {}, {}
    with zipfile.ZipFile(io.BytesIO(runtime.read_bytes())) as archive:
        if sorted(archive.namelist()) != sorted(e["path"] for e in lock["files"]):
            raise ValueError("Runtime inventory does not match lock")
        for entry in lock["files"]:
            name = entry["path"]
            data = archive.read(name)
            if len(data) != entry["size"] or digest(data) != entry["sha256"]:
                raise ValueError(f"Runtime file checksum mismatch: {name}")
            if name.startswith("mods/gregtech-"):
                data = include_backpacks(data)
            if entry["side"] in {"client", "both"}:
                target = name if name.startswith("libraries/") else ".minecraft/" + name
                client[target] = data
            if entry["side"] in {"server", "both"}:
                target = "lwjgl3ify-forgePatches.jar" if name.startswith("libraries/lwjgl3ify-") else name
                server[target] = data
    sources = tracked_sources()
    for path, data in sources.items():
        if path.startswith("config/betterquesting/") and path.endswith((".json", ".lang")):
            text = data.decode("utf-8").casefold()
            if "[план]" in text or "[plan]" in text:
                raise ValueError(f"Development quest in release sources: {path}")
    # GTNH uses this exact case on Linux. Keep legacy IIA presets in the checkout only.
    for path in list(sources):
        if path.startswith("config/BetterLoadingScreen/"):
            data = sources.pop(path)
            if path.endswith("/betterloadingscreen.cfg") or "/tips/" in path:
                sources[path.replace("BetterLoadingScreen/", "Betterloadingscreen/")] = data
    if "config/txloader/load/iis/version.txt" in sources:
        sources["config/txloader/load/iis/version.txt"] = (version + "\n").encode()
    core = shared_core(ROOT)
    sources["config/idealindustrialcore/version.txt"] = sources["config/txloader/load/iis/version.txt"]
    for entry in json.loads((ROOT / "release/extra-mods.json").read_text()):
        name = entry["path"]
        if "replaces" in entry:
            old = safe_path(entry["replaces"])
            if entry["side"] != "client" or old.parts[0] != "mods" or old.suffix != ".jar":
                raise ValueError(f"Invalid client replacement: {old}")
            client.pop(".minecraft/" + old.as_posix(), None)
        existing = client.get(".minecraft/" + name, server.get(name))
        if existing is not None:
            if digest(existing) != entry["sha256"]:
                raise ValueError(f"Extra mod conflicts with runtime snapshot: {name}")
            continue
        content = fetch(entry["url"], entry["sha256"], cache=cache / "extra" / entry["sha256"])
        if entry["side"] in {"client", "both"}:
            client[".minecraft/" + name] = content
        if entry["side"] in {"server", "both"}:
            server[name] = content
    for name, data in sources.items():
        client[".minecraft/" + name] = data
        if not name.startswith(("resources/", "resourcepacks/", "config/txloader/", "config/Betterloadingscreen/")):
            server[name] = data
    # Swap legacy full IIA texture pack for the Faithful-compatible overlay from git.
    overrides_path = ROOT / "release/resourcepack-overrides.json"
    if overrides_path.is_file():
        overrides = json.loads(overrides_path.read_text(encoding="utf-8"))
        for name in overrides.get("remove", []):
            client.pop(".minecraft/" + name, None)
        for name in overrides.get("from_repo", []):
            path = ROOT / name
            if not path.is_file():
                raise ValueError(f"Missing resource pack override: {name}")
            data = path.read_bytes()
            client[".minecraft/" + name] = data
            sources[name] = data
    for path in (ROOT / "raw/prism").rglob("*"):
        if path.is_file():
            client[path.relative_to(ROOT / "raw/prism").as_posix()] = path.read_bytes()
    install_core(core, client, server)
    client["iis-icon.png"] = (ROOT / "iis-icon.png").read_bytes()
    cfg = client["instance.cfg"].decode().replace("@VERSION@", version)
    client["instance.cfg"] = cfg.encode()
    # Forge's splash thread competes with BetterLoadingScreen for the SDL GL context on first boot.
    client[".minecraft/config/splash.properties"] = b"enabled=false\n"
    for name in ["start.sh", "start.bat", "java9args.txt", "README.txt"]:
        server[name] = (ROOT / "raw/server" / name).read_bytes()
    server["eula.txt"] = b"# Read https://aka.ms/MinecraftEULA and set eula=true to accept before starting.\neula=false\n"
    for item in json.loads((ROOT / "raw/server/libraries.json").read_text()):
        server[item["path"]] = fetch(item["url"], item["sha1"], "sha1", cache / "server" / item["sha1"])
    if "lwjgl3ify-forgePatches.jar" not in server:
        raise ValueError("Server bootstrap missing")
    with zipfile.ZipFile(io.BytesIO(server["lwjgl3ify-forgePatches.jar"])) as bootstrap:
        manifest = bootstrap.read("META-INF/MANIFEST.MF").decode().replace("\r", "").replace("\n ", "")
    classpath = next(line.removeprefix("Class-Path: ") for line in manifest.splitlines() if line.startswith("Class-Path: "))
    missing = [name for name in classpath.split() if name not in server]
    if missing:
        raise ValueError(f"Server bootstrap libraries missing: {missing}")
    # Configs overlay should not ship binary resource packs (they live in Prism/runtime).
    config_sources = {
        name: data for name, data in sources.items() if not name.startswith("resourcepacks/")
    }
    outputs = [("Prism", client), ("Server", server), ("Configs", config_sources)]
    hashes = []
    for kind, files in outputs:
        path = args.output / f"IIS-{version}-{kind}.zip"
        write_zip(path, files)
        hashes.append(f"{digest(path.read_bytes())}  {path.name}")
        print(f"Built {path}: {len(files)} files, {path.stat().st_size:,} bytes")
    (args.output / "SHA256SUMS.txt").write_text("\n".join(hashes) + "\n", encoding="utf-8")
    gregtech_version = next(entry["path"] for entry in lock["files"]
                            if entry["path"].startswith("mods/gregtech-")).removeprefix("mods/gregtech-").removesuffix(".jar")
    (args.output / "RELEASE_NOTES.md").write_text(
        f"IIS {version}: Minecraft 1.7.10, Forge 10.13.4.1614, Java 21/25.\n\n"
        "- **Prism.zip**: import into Prism Launcher or MultiMC as a new instance.\n"
        "- **Server.zip**: extract into an empty folder, read/accept the Minecraft EULA in eula.txt, then run start.bat or start.sh.\n"
        "- **Configs.zip**: configuration, scripts and resources overlay without mods.\n"
        "- **SHA256SUMS.txt**: archive checksums.\n\n"
        f"Includes GregTech {gregtech_version} and Forgelin 2.1.0-GTNH (required by BetterP2P). "
        "Client/server mod selection follows the pinned GTNH DreamAssemblerXXL reference. "
        "Personal worlds, maps, logs, disabled jars and launcher account/Java-path settings are excluded.\n\n"
        "This build targets new worlds. Full progression in survival has not been verified. "
        "Back up existing instances before updating.\n",
        encoding="utf-8")
    release_notes = ROOT / "release/notes" / f"{version}.md"
    if release_notes.is_file():
        with (args.output / "RELEASE_NOTES.md").open("a", encoding="utf-8") as notes:
            notes.write("\n" + release_notes.read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check")
    capture = sub.add_parser("snapshot", help="Capture active local jars; never includes saves or disabled mods")
    capture.add_argument("--instance", type=Path, required=True)
    capture.add_argument("--output", type=Path, required=True)
    capture.add_argument("--url", required=True)
    capture.add_argument("--gregtech", type=Path)
    distribution = sub.add_parser("build")
    distribution.add_argument("--version", required=True)
    distribution.add_argument("--runtime", type=Path)
    distribution.add_argument("--cache", type=Path, default=ROOT / ".pack-cache")
    distribution.add_argument("--output", type=Path, default=ROOT / ".pack-build")
    args = parser.parse_args()
    if args.command == "snapshot":
        snapshot(args)
    elif args.command == "build":
        build(args)
    else:
        check()


if __name__ == "__main__":
    main()
