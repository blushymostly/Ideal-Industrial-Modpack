#!/usr/bin/env python3
"""Build the Ideal Industrial (IIA) Faithful overlay resource pack.

Combines GTNH Faithful (base, expected at runtime) with selective textures from
the legacy Ideal-Industrial texture pack and IIS GregTech jar assets:

- IIS machine overlays remapped from basicmachines/* -> blocks/iis/*
- IIS-specific iconsets / pump intakes / PA / HSSG casing overlays missing from Faithful
- Authored Faithful-aligned pump casings + bronze blast furnace faces
  (resourcepacks/iia-authored/) — do NOT reintroduce glossy IIA casings
- Primitive digger/miner + CTM filter sheets from the IIS GregTech jar

Tool materialicons are restored via fix_materialicons.py into
resourcepacks/iia-authored/ (32x32, FTI/jar-aligned per tool stem; overlays
size-matched). Bronze BF faces + plated bricks come from
author_bronze_bf_brick_overlay.py (opaque grey door insert on FTI plated casing).
Do not reintroduce raw legacy IIA 64x64/32x32 mismatched pairs.

Sources default to paths under .pack-cache/iia-pack-sources/ (or --faithful/--iia/--gregtech).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import zipfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]

MACHINE_REMAP = {
    "assets/gregtech/textures/blocks/basicmachines/filter/": (
        "assets/gregtech/textures/blocks/iis/filter/"
    ),
    "assets/gregtech/textures/blocks/basicmachines/organic_replicator/": (
        "assets/gregtech/textures/blocks/iis/organic_replicator/"
    ),
    "assets/gregtech/textures/blocks/basicmachines/well/": (
        "assets/gregtech/textures/blocks/iis/well/"
    ),
}

IIS_ICONSET_RE = re.compile(
    r"^(MACHINE_CASING_PUMP|MACHINE_CASING_ROBUST_HSSG|MACHINE_COIL_HSSG|"
    r"OVERLAY_FRONT_PROCESSING_ARRAY|OVERLAY_FRONT_ADVMINER|"
    r"OVERLAY_PRIMITIVE_PUMP|OVERLAY_ELECTRIC_PUMP|OVERLAY_ADV_PUMP|"
    r"OVERLAY_PUMP\.png|OVERLAY_BOTTOM_DISASSEMBLER|OVERLAY_SIDE_DISASSEMBLER)"
)

TOOL_NAME_RE = re.compile(
    r"(?i)(toolHead|toolWrench|toolCrowbar|toolKnife|toolJackHammer|toolPlunger|"
    r"toolBranchCutter|toolSoft|toolScoop|toolMortar|toolRolling|toolWire|"
    r"toolScrewdriver|toolFile|toolSaw|toolHammer|toolSense|toolPlow|"
    r"handleMallet|handleFile|handleSaw|handleScrew|handleSword|"
    r"screw\.png|screw_|TURBINE_BLADE|turbineBlade|pocketMultiTool)"
)

GUI_EXTRAS = {
    "assets/gregtech/textures/gui/multimachines/ProcessingArray.png",
}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def asset_paths(archive: zipfile.ZipFile) -> set[str]:
    out: set[str] = set()
    for name in archive.namelist():
        path = name.replace("\\", "/")
        if path.endswith("/"):
            continue
        if "assets/" in path:
            out.add(path[path.index("assets/") :])
    return out


def read_asset(archive: zipfile.ZipFile, asset_path: str) -> bytes:
    try:
        return archive.read(asset_path)
    except KeyError:
        for name in archive.namelist():
            norm = name.replace("\\", "/")
            if norm == asset_path or norm.endswith("/" + asset_path):
                return archive.read(name)
        raise KeyError(asset_path)


def collect_overlay(
    faithful: zipfile.ZipFile,
    iia: zipfile.ZipFile,
    gregtech: zipfile.ZipFile,
) -> tuple[dict[str, bytes], dict]:
    faithful_assets = asset_paths(faithful)
    iia_assets = asset_paths(iia)
    gt_assets = asset_paths(gregtech)
    files: dict[str, bytes] = {}
    provenance: list[dict] = []

    def add(dest: str, data: bytes, source: str, note: str) -> None:
        if dest in files:
            return
        files[dest] = data
        provenance.append(
            {
                "path": dest,
                "source": source,
                "bytes": len(data),
                "sha256": digest(data),
                "note": note,
            }
        )

    # 1) IIS machines: remap legacy basicmachines paths to modern blocks/iis/*
    for src_prefix, dest_prefix in MACHINE_REMAP.items():
        for asset in sorted(iia_assets):
            if not asset.startswith(src_prefix):
                continue
            dest = dest_prefix + asset[len(src_prefix) :]
            add(
                dest,
                read_asset(iia, asset),
                "IIA.Official.v1.19.1",
                f"remap {asset} -> {dest}",
            )

    # 2) IIS-related iconsets missing from Faithful
    # Skip MACHINE_CASING_PUMP* from legacy IIA — glossy chrome fights FTI Faithful.
    # Authored Faithful-aligned copies are merged in step 7.
    for asset in sorted(iia_assets):
        if "/textures/blocks/iconsets/" not in asset:
            continue
        name = PurePosixPath(asset).name
        if not IIS_ICONSET_RE.search(name):
            continue
        if asset in faithful_assets:
            continue
        if name.startswith("MACHINE_CASING_PUMP"):
            continue
        add(asset, read_asset(iia, asset), "IIA.Official.v1.19.1", "iis iconset gap")

    # 3) Tool materialicons: provided by resourcepacks/iia-authored/ after
    #    fix_materialicons.py (jar-aligned 32x32; overlays matched). Merged in
    #    step 7 — do not copy raw legacy IIA materialicons here.

    # 4) Small GUI extras
    for asset in sorted(GUI_EXTRAS):
        if asset in iia_assets and asset not in faithful_assets:
            add(asset, read_asset(iia, asset), "IIA.Official.v1.19.1", "gui extra")

    # 5) Primitive digger/miner from IIS GregTech jar (not in legacy IIA pack)
    for asset in sorted(gt_assets):
        if "/textures/blocks/iis/primitive_" not in asset:
            continue
        add(asset, read_asset(gregtech, asset), "gregtech-iis.jar", "iis machine from jar")

    # Prefer jar copies of remapped IIS folders when IIA lacked a file
    for asset in sorted(gt_assets):
        if "/textures/blocks/iis/" not in asset:
            continue
        if asset in files:
            continue
        add(asset, read_asset(gregtech, asset), "gregtech-iis.jar", "iis machine from jar")

    # 6) Connected-texture filter sheets from jar
    for asset in sorted(gt_assets):
        if "mcpatcher/ctm/filter/" not in asset:
            continue
        add(asset, read_asset(gregtech, asset), "gregtech-iis.jar", "ctm filter")

    # 7) Authored Faithful-aligned overrides (pump casings, bronze BF controller)
    authored_root = ROOT / "resourcepacks" / "iia-authored"
    if authored_root.is_dir():
        for path in sorted(authored_root.rglob("*")):
            if not path.is_file():
                continue
            rel = path.relative_to(authored_root).as_posix()
            if not rel.startswith("assets/"):
                continue
            data = path.read_bytes()
            # Authored always wins over legacy IIA for these paths
            files[rel] = data
            # replace provenance entry if present
            provenance[:] = [p for p in provenance if p["path"] != rel]
            provenance.append(
                {
                    "path": rel,
                    "source": "iia-authored",
                    "bytes": len(data),
                    "sha256": digest(data),
                    "note": "authored Faithful-aligned override",
                }
            )

    # Coverage gaps: jar tool materialicons missing from both Faithful and this overlay
    missing_tools = []
    for asset in sorted(gt_assets):
        if "/textures/items/materialicons/" not in asset:
            continue
        if not TOOL_NAME_RE.search(PurePosixPath(asset).name):
            continue
        if asset in faithful_assets or asset in files:
            continue
        missing_tools.append(asset)

    summary = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "counts": dict(Counter(p["note"].split()[0] for p in provenance)),
        "file_count": len(files),
        "total_bytes": sum(len(v) for v in files.values()),
        "by_source": dict(Counter(p["source"] for p in provenance)),
        "categories": {
            "iis_machines": sum(1 for p in provenance if "/blocks/iis/" in p["path"]),
            "iis_iconsets": sum(
                1 for p in provenance if "/iconsets/" in p["path"] and p["source"].startswith("IIA")
            ),
            "authored": sum(1 for p in provenance if p["source"] == "iia-authored"),
            "tool_materialicons": sum(
                1 for p in provenance if "/materialicons/" in p["path"]
            ),
            "ctm": sum(1 for p in provenance if "mcpatcher/ctm" in p["path"]),
            "gui": sum(1 for p in provenance if "/gui/" in p["path"]),
        },
        "still_missing_tool_textures_from_jar": missing_tools,
        "provenance": provenance,
    }
    return files, summary


def write_pack(files: dict[str, bytes], summary: dict, dest_zip: Path, pack_png: bytes | None) -> None:
    description = (
        "IIA overlay for GTNH FTI Faithful — IIS machines + pump/BF + aligned tools "
        f"({summary['file_count']} files)"
    )
    pack_mcmeta = {
        "pack": {
            "pack_format": 1,
            "description": description,
        }
    }
    manifest_md = _manifest_markdown(summary)
    dest_zip.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(dest_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as out:
        out.writestr("pack.mcmeta", json.dumps(pack_mcmeta, indent=2) + "\n")
        out.writestr("README.md", manifest_md)
        out.writestr("overlay-manifest.json", json.dumps(summary, indent=2) + "\n")
        if pack_png:
            out.writestr("pack.png", pack_png)
        for path, data in sorted(files.items()):
            info = zipfile.ZipInfo(path, (2000, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = (0o100000 | 0o644) << 16
            out.writestr(info, data)


def _manifest_markdown(summary: dict) -> str:
    missing = summary.get("still_missing_tool_textures_from_jar") or []
    lines = [
        "# IIA Faithful Overlay",
        "",
        "Enable **after** GTNH FTI Faithful (or Faithful x32).",
        "This pack does **not** replace Faithful; it fills IIS machines, Faithful-aligned pump/BF gaps,",
        "and jar-aligned tool materialicons (pick/axe/shovel restored at 32×32).",
        "",
        "## Sources",
        "",
        "- Base look: GTNH FTI Faithful / Ethryan Faithful x32 (runtime pack; not bundled here)",
        "- IIS / legacy textures: IdealIndustrial `IIA.Official.v1.19.1`",
        "- Authored pump casings + bronze BF + fixed tool materialicons: `resourcepacks/iia-authored/`",
        "- Primitive digger/miner + CTM filter: IIS GregTech jar",
        "",
        "## Contents",
        "",
        f"- Overlay files: **{summary['file_count']}**",
        f"- IIS machine textures (`blocks/iis/`): {summary['categories']['iis_machines']}",
        f"- IIS iconsets / pumps / PA / HSSG: {summary['categories']['iis_iconsets']}",
        f"- Authored Faithful-aligned iconsets + tools: {summary['categories'].get('authored', 0)}",
        f"- Tool materialicons: **{summary['categories']['tool_materialicons']}** "
        "(32×32, jar-aligned via `fix_materialicons.py`)",
        f"- CTM filter sheets: {summary['categories']['ctm']}",
        "",
        "## Path remaps",
        "",
        "| Legacy IIA path | Modern pack path |",
        "| --- | --- |",
        "| `.../basicmachines/filter/` | `.../blocks/iis/filter/` |",
        "| `.../basicmachines/organic_replicator/` | `.../blocks/iis/organic_replicator/` |",
        "| `.../basicmachines/well/` | `.../blocks/iis/well/` |",
        "",
        "## Still missing",
        "",
        f"- GregTech jar tool materialicons still absent from Faithful **and** IIA: "
        f"**{len(missing)}** (see `overlay-manifest.json`).",
        "- Faithful remains incomplete for many non-tool GregTech assets; those keep jar/default art.",
        "- Old full `IIA.Official` pack is intentionally **not** merged wholesale (it would override Faithful).",
        "",
    ]
    if missing[:20]:
        lines.append("Examples of still-missing tool paths:")
        lines.append("")
        for path in missing[:20]:
            lines.append(f"- `{path}`")
        if len(missing) > 20:
            lines.append(f"- … and {len(missing) - 20} more")
        lines.append("")
    return "\n".join(lines)


def write_folder(files: dict[str, bytes], summary: dict, dest_dir: Path, pack_png: bytes | None) -> None:
    if dest_dir.exists():
        for path in sorted(dest_dir.rglob("*"), reverse=True):
            if path.is_file():
                path.unlink()
            elif path.is_dir():
                path.rmdir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    (dest_dir / "pack.mcmeta").write_text(
        json.dumps(
            {
                "pack": {
                    "pack_format": 1,
                    "description": (
                        "IIA overlay for GTNH Faithful x32 — IIS machines + missing GT tools "
                        f"({summary['file_count']} files)"
                    ),
                }
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    (dest_dir / "README.md").write_text(_manifest_markdown(summary), encoding="utf-8")
    (dest_dir / "overlay-manifest.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    if pack_png:
        (dest_dir / "pack.png").write_bytes(pack_png)
    for path, data in files.items():
        target = dest_dir / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


def build_combined(faithful_zip: Path, overlay_files: dict[str, bytes], dest: Path, pack_png: bytes) -> None:
    """Optional single-zip Faithful + overlay for users who want one pack."""
    with zipfile.ZipFile(faithful_zip) as base, zipfile.ZipFile(
        dest, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6
    ) as out:
        skip = {"pack.mcmeta", "pack.png", "README.md"}
        for info in base.infolist():
            name = info.filename.replace("\\", "/")
            if name.endswith("/") or name in skip:
                continue
            out.writestr(info, base.read(info.filename))
        meta = {
            "pack": {
                "pack_format": 1,
                "description": "IIA = GTNH Faithful x32 + IIS machine/tool overlay",
            }
        }
        out.writestr("pack.mcmeta", json.dumps(meta, indent=2) + "\n")
        out.writestr("pack.png", pack_png)
        out.writestr(
            "README.md",
            "# IIA (Faithful + IIS overlay)\n\n"
            "Single pack: Ethryan GTNH Faithful x32 with Ideal Industrial machine/tool overlays.\n",
        )
        for path, data in sorted(overlay_files.items()):
            out.writestr(path, data)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--faithful",
        type=Path,
        default=ROOT / ".pack-cache/iia-pack-sources/GTNH-Faithful-x32.v2.2.0-Reupload.zip",
    )
    parser.add_argument(
        "--iia",
        type=Path,
        default=ROOT / ".pack-cache/iia-pack-sources/IIA.Official.v1.19.1.zip",
    )
    parser.add_argument(
        "--gregtech",
        type=Path,
        default=ROOT / ".pack-cache/iia-pack-sources/gregtech-iis.jar",
    )
    parser.add_argument(
        "--out-zip",
        type=Path,
        default=ROOT / "resourcepacks/IIA.zip",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=ROOT / "resourcepacks/IIA",
    )
    parser.add_argument(
        "--combined-zip",
        type=Path,
        default=None,
        help="Optional Faithful+overlay zip (large; not committed by default)",
    )
    parser.add_argument(
        "--summary-json",
        type=Path,
        default=ROOT / "resourcepacks/IIA-overlay-summary.json",
    )
    args = parser.parse_args()

    for label, path in [("Faithful", args.faithful), ("IIA", args.iia), ("GregTech", args.gregtech)]:
        if not path.is_file():
            raise SystemExit(f"Missing {label} source: {path}")

    with zipfile.ZipFile(args.faithful) as faithful, zipfile.ZipFile(args.iia) as iia, zipfile.ZipFile(
        args.gregtech
    ) as gregtech:
        files, summary = collect_overlay(faithful, iia, gregtech)
        try:
            pack_png = iia.read("pack.png")
        except KeyError:
            pack_png = None

    # Slim summary for repo (omit full provenance list of 1000+ tool files)
    slim = {k: v for k, v in summary.items() if k != "provenance"}
    slim["provenance_sample"] = summary["provenance"][:40]
    slim["overlay_zip_sha256"] = None

    write_pack(files, summary, args.out_zip, pack_png)
    write_folder(files, summary, args.out_dir, pack_png)
    slim["overlay_zip_sha256"] = digest(args.out_zip.read_bytes())
    slim["overlay_zip_size"] = args.out_zip.stat().st_size
    args.summary_json.write_text(json.dumps(slim, indent=2) + "\n", encoding="utf-8")

    if args.combined_zip:
        if pack_png is None:
            raise SystemExit("pack.png required for combined zip")
        build_combined(args.faithful, files, args.combined_zip, pack_png)
        print(f"Wrote combined pack {args.combined_zip} ({args.combined_zip.stat().st_size:,} bytes)")

    print(
        f"Wrote {args.out_zip} ({slim['overlay_zip_size']:,} bytes, "
        f"sha256={slim['overlay_zip_sha256']}) and folder {args.out_dir} "
        f"with {summary['file_count']} overlay files; "
        f"{len(summary['still_missing_tool_textures_from_jar'])} tool gaps remain"
    )


if __name__ == "__main__":
    main()
