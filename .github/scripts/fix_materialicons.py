#!/usr/bin/env python3
"""Fix Ideal Industrial materialicons for Faithful/jar tool alignment.

Legacy IIA tool heads are often 64x64 (or already 32x32) art whose opaque
content does not sit on the same fractional origin as FTI Faithful handles
(stick / handleSaw / handleFile / handleScrewdriver) or the GregTech jar
templates.

Prior pick/axe/shovel-only jar alignment applied a *global* median shift
(typically dx=-2 from pickaxes) to every tool lacking a METALLIC/DULL jar
ref. That pulled saw/file/screwdriver heads off FTI handles and produced
flat/mislayered icons.

Method (per tool stem):
  1. Prefer an FTI Faithful reference of the same stem (matching set, else
     FIERY / NONE / DULL / SHINY / METALLIC).
  2. Else use the GregTech jar, including the NONE fallback set.
  3. Nearest-neighbor scale the IIA base to TARGET_SIZE, then translate so
     opaque top-left matches the reference fractional placement.
  4. Tools still without a reference: apply the *per-stem* median (dx, dy)
     learned from other material sets of the same stem — never a global
     cross-tool median.
  5. Size-match overlays to the base; empty overlays stay empty.

Writes fixed PNGs under resourcepacks/iia-authored/ (or --out) and a JSON
report of how many icons were fixed.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import zipfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]

TOOL_BASE_RE = re.compile(
    r"(?i)^(toolHead|toolWrench|toolCrowbar|toolKnife|toolJackHammer|toolPlunger|"
    r"toolBranchCutter|toolSoft|toolScoop|toolMortar|toolRolling|toolWire|"
    r"toolScrewdriver|toolFile|toolSaw|toolHammer|toolSense|toolPlow|"
    r"handleMallet|handleFile|handleSaw|handleScrew|handleSword|"
    r"TURBINE_BLADE|turbineBlade|pocketMultiTool)"
)

TARGET_SIZE = 32  # match FTI Faithful stick / handle resolution

# Prefer FTI sets that actually ship Faithful tool heads, then common metals.
FTI_SET_FALLBACK = (
    "FIERY",
    "NONE",
    "DULL",
    "SHINY",
    "METALLIC",
    "DIAMOND",
    "MAGNETIC",
    "FINE",
    "ROUGH",
)
JAR_SET_FALLBACK = ("METALLIC", "DULL", "SHINY", "DIAMOND", "NONE", "FIERY", "MAGNETIC")

# Secondary-layer (handle) texture used with each tool head — for connection checks.
HEAD_TO_HANDLE = {
    "toolHeadSaw": "handleSaw",
    "toolHeadFile": "handleFile",
    "toolHeadScrewdriver": "handleScrewdriver",
    "toolHeadPickaxe": "stick",
    "toolHeadAxe": "stick",
    "toolHeadShovel": "stick",
    "toolHeadHoe": "stick",
    "toolHeadSword": "stick",
    "toolHeadHammer": "stick",
    "toolHeadWrench": "stick",
    "toolHeadSense": "stick",
    "toolHeadPlow": "stick",
    "toolHeadUniversalSpade": "stick",
    "toolHeadBuzzSaw": "stick",
    "toolHeadChainsaw": "stick",
    "toolHeadDrill": "stick",
    "toolHeadSoldering": "stick",
}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def opaque_bounds(im: Image.Image, a_thresh: int = 10):
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    minx, miny, maxx, maxy = w, h, -1, -1
    count = 0
    for y in range(h):
        for x in range(w):
            if px[x, y][3] > a_thresh:
                count += 1
                if x < minx:
                    minx = x
                if y < miny:
                    miny = y
                if x > maxx:
                    maxx = x
                if y > maxy:
                    maxy = y
    if count == 0:
        return None
    return (minx, miny, maxx + 1, maxy + 1, count)


def png_bytes(im: Image.Image) -> bytes:
    buf = io.BytesIO()
    im.convert("RGBA").save(buf, format="PNG", optimize=True)
    return buf.getvalue()


def load_png(data: bytes) -> Image.Image:
    return Image.open(io.BytesIO(data)).convert("RGBA")


def nn_scale(im: Image.Image, size: int) -> Image.Image:
    if im.size == (size, size):
        return im
    return im.resize((size, size), Image.Resampling.NEAREST)


def translate_to_ref_frac(src: Image.Image, ref: Image.Image, target: int) -> tuple[Image.Image, dict]:
    """NN-scale src to target, then translate opaque content to ref fractional TL."""
    scaled = nn_scale(src, target)
    sb = opaque_bounds(scaled)
    rb = opaque_bounds(ref)
    meta = {"method": "translate", "dx": 0, "dy": 0, "target": target}
    if sb is None:
        meta["method"] = "empty"
        return Image.new("RGBA", (target, target), (0, 0, 0, 0)), meta
    if rb is None:
        meta["method"] = "nn_only"
        return scaled, meta

    want_x = rb[0] / ref.size[0] * target
    want_y = rb[1] / ref.size[1] * target
    dx = int(round(want_x - sb[0]))
    dy = int(round(want_y - sb[1]))
    meta["dx"] = dx
    meta["dy"] = dy
    if dx == 0 and dy == 0:
        meta["method"] = "already_aligned"
        return scaled, meta

    out = Image.new("RGBA", (target, target), (0, 0, 0, 0))
    src_x = max(0, -dx)
    src_y = max(0, -dy)
    dst_x = max(0, dx)
    dst_y = max(0, dy)
    crop = scaled.crop((src_x, src_y, scaled.size[0], scaled.size[1]))
    max_w = target - dst_x
    max_h = target - dst_y
    if crop.size[0] > max_w or crop.size[1] > max_h:
        crop = crop.crop((0, 0, min(crop.size[0], max_w), min(crop.size[1], max_h)))
    out.alpha_composite(crop, (dst_x, dst_y))
    return out, meta


def apply_shift(src: Image.Image, target: int, dx: int, dy: int) -> Image.Image:
    scaled = nn_scale(src, target)
    if dx == 0 and dy == 0:
        return scaled
    out = Image.new("RGBA", (target, target), (0, 0, 0, 0))
    src_x = max(0, -dx)
    src_y = max(0, -dy)
    dst_x = max(0, dx)
    dst_y = max(0, dy)
    crop = scaled.crop((src_x, src_y, scaled.size[0], scaled.size[1]))
    max_w = target - dst_x
    max_h = target - dst_y
    if crop.size[0] > max_w or crop.size[1] > max_h:
        crop = crop.crop((0, 0, min(crop.size[0], max_w), min(crop.size[1], max_h)))
    out.alpha_composite(crop, (dst_x, dst_y))
    return out


def match_size(im: Image.Image, size: int) -> Image.Image:
    if im.size == (size, size):
        return im
    if im.size[0] == 0:
        return Image.new("RGBA", (size, size), (0, 0, 0, 0))
    return nn_scale(im, size)


def is_tool_asset(name: str) -> bool:
    base = name[:-4] if name.lower().endswith(".png") else name
    base = base[: -len("_OVERLAY")] if base.endswith("_OVERLAY") else base
    base = Path(base).name
    return bool(TOOL_BASE_RE.search(base))


def asset_stem_key(asset_path: str) -> tuple[str, str, bool]:
    """Return (set_dir, stem_without_overlay, is_overlay)."""
    p = Path(asset_path.replace("\\", "/"))
    name = p.name
    is_ov = name.endswith("_OVERLAY.png")
    stem = name[: -len("_OVERLAY.png")] if is_ov else name[: -len(".png")]
    set_dir = p.parent.as_posix()
    return set_dir, stem, is_ov


def set_name_from_dir(set_dir: str) -> str:
    # assets/gregtech/textures/items/materialicons/METALLIC
    # assets/gregtech/textures/items/materialicons/CUSTOM/foo
    parts = set_dir.replace("\\", "/").split("/")
    try:
        idx = parts.index("materialicons")
        return "/".join(parts[idx + 1 :])
    except ValueError:
        return parts[-1]


def collect_from_zip(zf: zipfile.ZipFile, prefix: str) -> dict[str, bytes]:
    out: dict[str, bytes] = {}
    for name in zf.namelist():
        norm = name.replace("\\", "/")
        if norm.endswith("/") or "assets/" not in norm:
            continue
        asset = norm[norm.index("assets/") :]
        if not asset.startswith(prefix):
            continue
        if not asset.lower().endswith(".png"):
            continue
        out[asset] = zf.read(name)
    return out


def find_ref(
    stem: str,
    set_name: str,
    pool: dict[str, bytes],
    fallback_sets: tuple[str, ...],
) -> tuple[bytes | None, str | None]:
    """Find a reference PNG for stem: exact set first, then fallbacks."""
    exact = f"assets/gregtech/textures/items/materialicons/{set_name}/{stem}.png"
    if exact in pool:
        return pool[exact], set_name
    for alt_set in fallback_sets:
        if alt_set == set_name:
            continue
        alt = f"assets/gregtech/textures/items/materialicons/{alt_set}/{stem}.png"
        if alt in pool:
            return pool[alt], alt_set
    return None, None


def opaque_mask(im: Image.Image, a_thresh: int = 10) -> set[tuple[int, int]]:
    px = im.load()
    out: set[tuple[int, int]] = set()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            if px[x, y][3] > a_thresh:
                out.add((x, y))
    return out


def min_manhattan(a: set[tuple[int, int]], b: set[tuple[int, int]]) -> int:
    if not a or not b:
        return 999
    best = 999
    for x, y in a:
        for u, v in b:
            d = abs(x - u) + abs(y - v)
            if d < best:
                best = d
            if best == 0:
                return 0
    return best


def load_handle_ref(
    handle_stem: str,
    fti_icons: dict[str, bytes],
    jar_icons: dict[str, bytes],
    target: int,
) -> Image.Image | None:
    data, _ = find_ref(handle_stem, "DULL", fti_icons, ("DULL", "NONE", "WOOD", "ROUGH", "FINE"))
    if data is None:
        data, _ = find_ref(handle_stem, "DULL", jar_icons, ("DULL", "NONE", "WOOD"))
    if data is None:
        return None
    return nn_scale(load_png(data), target)


def fix_materialicons(
    iia: zipfile.ZipFile,
    jar: zipfile.ZipFile,
    fti: zipfile.ZipFile | None = None,
    target_size: int = TARGET_SIZE,
) -> tuple[dict[str, bytes], dict]:
    iia_icons = collect_from_zip(iia, "assets/gregtech/textures/items/materialicons/")
    jar_icons = collect_from_zip(jar, "assets/gregtech/textures/items/materialicons/")
    fti_icons = (
        collect_from_zip(fti, "assets/gregtech/textures/items/materialicons/") if fti is not None else {}
    )

    groups: dict[tuple[str, str], dict[str, bytes | str]] = defaultdict(dict)
    for asset, data in iia_icons.items():
        set_dir, stem, is_ov = asset_stem_key(asset)
        groups[(set_dir, stem)]["overlay" if is_ov else "base"] = data
        groups[(set_dir, stem)]["base_path" if not is_ov else "overlay_path"] = asset

    fixed: dict[str, bytes] = {}
    stats: dict = {
        "source_iia_materialicons": len(iia_icons),
        "source_fti_materialicons": len(fti_icons),
        "pairs": 0,
        "tool_bases_translated": 0,
        "tool_bases_already_aligned": 0,
        "tool_bases_nn_only": 0,
        "tool_bases_stem_median": 0,
        "tool_bases_ref_substituted": 0,
        "overlays_resized": 0,
        "non_tool_size_matched": 0,
        "unchanged": 0,
        "written": 0,
        "ref_source_counts": defaultdict(int),
        "dx_dy_samples": [],
        "stem_medians": {},
    }

    # Pass 1: align tool bases that have an FTI or jar reference; learn per-stem shifts
    stem_shifts: dict[str, list[tuple[int, int]]] = defaultdict(list)
    tool_results: dict[tuple[str, str], tuple[Image.Image, dict]] = {}

    for (set_dir, stem), parts in sorted(groups.items()):
        base_data = parts.get("base")
        if base_data is None:
            continue
        base_path = parts["base_path"]
        assert isinstance(base_path, str) and isinstance(base_data, bytes)
        if not is_tool_asset(base_path):
            continue

        set_name = set_name_from_dir(set_dir)
        src = load_png(base_data)

        ref_data, ref_set = find_ref(stem, set_name, fti_icons, FTI_SET_FALLBACK)
        ref_kind = "fti"
        if ref_data is None:
            ref_data, ref_set = find_ref(stem, set_name, jar_icons, JAR_SET_FALLBACK)
            ref_kind = "jar"
        if ref_data is None:
            continue

        ref = load_png(ref_data)
        img, meta = translate_to_ref_frac(src, ref, target_size)
        meta["ref_kind"] = ref_kind
        meta["ref_set"] = ref_set

        # If IIA art cannot meet the Faithful handle the way the reference does
        # (e.g. screwdriver tip too short → floating bit), substitute the
        # reference head so layering matches FTI/jar handles.
        handle_stem = HEAD_TO_HANDLE.get(stem)
        if handle_stem and meta["method"] in ("translate", "already_aligned", "nn_only"):
            handle_im = load_handle_ref(handle_stem, fti_icons, jar_icons, target_size)
            if handle_im is not None:
                ref_scaled = nn_scale(ref, target_size)
                iia_mask = opaque_mask(img)
                ref_mask = opaque_mask(ref_scaled)
                hand_mask = opaque_mask(handle_im)
                iia_dist = min_manhattan(iia_mask, hand_mask)
                ref_dist = min_manhattan(ref_mask, hand_mask)
                iia_overlap = len(iia_mask & hand_mask)
                ref_overlap = len(ref_mask & hand_mask)
                # Substitute when IIA leaves a gap but the reference connects,
                # or IIA overlap is dramatically worse than the reference.
                needs_sub = (ref_dist == 0 and iia_dist > 1) or (
                    ref_overlap >= 20 and iia_overlap * 3 < ref_overlap
                )
                if needs_sub:
                    img = ref_scaled
                    meta = {
                        "method": "ref_substituted",
                        "dx": 0,
                        "dy": 0,
                        "target": target_size,
                        "ref_kind": ref_kind,
                        "ref_set": ref_set,
                        "iia_handle_dist": iia_dist,
                        "ref_handle_dist": ref_dist,
                        "iia_overlap": iia_overlap,
                        "ref_overlap": ref_overlap,
                    }
                    stats["tool_bases_ref_substituted"] += 1

        tool_results[(set_dir, stem)] = (img, meta)
        stats["ref_source_counts"][ref_kind] += 1

        if meta["method"] == "translate":
            stem_shifts[stem].append((meta["dx"], meta["dy"]))
            stats["tool_bases_translated"] += 1
        elif meta["method"] == "already_aligned":
            stem_shifts[stem].append((0, 0))
            stats["tool_bases_already_aligned"] += 1
        elif meta["method"] == "ref_substituted":
            stem_shifts[stem].append((0, 0))
        else:
            stats["tool_bases_nn_only"] += 1

        if len(stats["dx_dy_samples"]) < 40 and meta["method"] in (
            "translate",
            "already_aligned",
            "ref_substituted",
        ):
            stats["dx_dy_samples"].append(
                {
                    "path": base_path,
                    "dx": meta.get("dx", 0),
                    "dy": meta.get("dy", 0),
                    "src": list(src.size),
                    "ref_kind": ref_kind,
                    "ref_set": ref_set,
                    "method": meta["method"],
                }
            )

    stem_median: dict[str, tuple[int, int]] = {}
    for stem, samples in stem_shifts.items():
        xs = sorted(s[0] for s in samples)
        ys = sorted(s[1] for s in samples)
        stem_median[stem] = (xs[len(xs) // 2], ys[len(ys) // 2])
    stats["stem_medians"] = {k: {"dx": v[0], "dy": v[1]} for k, v in sorted(stem_median.items())}

    # Pass 2: write all pairs
    for (set_dir, stem), parts in sorted(groups.items()):
        stats["pairs"] += 1
        base_data = parts.get("base")
        ov_data = parts.get("overlay")
        base_path = parts.get("base_path")
        ov_path = parts.get("overlay_path")
        tool = bool(base_path and is_tool_asset(str(base_path))) or bool(
            ov_path and is_tool_asset(str(ov_path))
        )

        base_im = load_png(base_data) if isinstance(base_data, bytes) else None
        ov_im = load_png(ov_data) if isinstance(ov_data, bytes) else None

        if tool and base_im is not None:
            if (set_dir, stem) in tool_results:
                base_im, _meta = tool_results[(set_dir, stem)]
            elif stem in stem_median:
                dx, dy = stem_median[stem]
                base_im = apply_shift(base_im, target_size, dx, dy)
                stats["tool_bases_stem_median"] += 1
            else:
                # No ref and no sibling median — NN scale only (do not invent a pickaxe shift)
                base_im = nn_scale(base_im, target_size)
                stats["tool_bases_nn_only"] += 1
            target = target_size
        elif base_im is not None and ov_im is not None and base_im.size != ov_im.size:
            target = max(base_im.size[0], ov_im.size[0], base_im.size[1], ov_im.size[1])
            base_im = match_size(base_im, target)
            ov_im = match_size(ov_im, target)
            stats["non_tool_size_matched"] += 1
        elif base_im is not None:
            target = base_im.size[0]
        elif ov_im is not None:
            target = ov_im.size[0]
        else:
            continue

        if tool and ov_im is not None:
            before = ov_im.size
            ov_im = match_size(ov_im, target)
            if ov_im.size != before:
                stats["overlays_resized"] += 1

        changed = False
        if base_path and base_im is not None:
            out_b = png_bytes(base_im)
            if not isinstance(base_data, bytes) or out_b != base_data:
                changed = True
            fixed[str(base_path)] = out_b
        if ov_path and ov_im is not None:
            out_o = png_bytes(ov_im)
            if not isinstance(ov_data, bytes) or out_o != ov_data:
                changed = True
            fixed[str(ov_path)] = out_o
        if base_path is None and ov_path and ov_im is not None:
            fixed[str(ov_path)] = png_bytes(match_size(ov_im, target_size if tool else ov_im.size[0]))
            changed = True

        if changed:
            stats["written"] += 1
        else:
            stats["unchanged"] += 1

    stats["fixed_file_count"] = len(fixed)
    stats["target_size"] = target_size
    stats["ref_source_counts"] = dict(stats["ref_source_counts"])
    return fixed, stats


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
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
        "--fti",
        type=Path,
        default=ROOT / ".pack-cache/iia-pack-sources/GTNH-FTI-Faithful-2.1.0.zip",
        help="FTI Faithful pack used as preferred alignment reference for handles",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "resourcepacks/iia-authored",
        help="Authored root; materialicons written under assets/...",
    )
    parser.add_argument(
        "--report",
        type=Path,
        default=ROOT / "resourcepacks/materialicons-fix-report.json",
    )
    parser.add_argument("--target-size", type=int, default=TARGET_SIZE)
    parser.add_argument(
        "--tools-only",
        action="store_true",
        help="Only write tool-related materialicons (recommended for IIA overlay)",
    )
    args = parser.parse_args()

    if not args.iia.is_file():
        raise SystemExit(f"Missing IIA source: {args.iia}")
    if not args.gregtech.is_file():
        raise SystemExit(f"Missing GregTech jar: {args.gregtech}")

    fti_path = args.fti if args.fti.is_file() else None
    if fti_path is None:
        print(f"WARNING: FTI pack not found at {args.fti}; aligning to jar only")

    with zipfile.ZipFile(args.iia) as iia, zipfile.ZipFile(args.gregtech) as jar:
        if fti_path is not None:
            with zipfile.ZipFile(fti_path) as fti:
                fixed, stats = fix_materialicons(iia, jar, fti, target_size=args.target_size)
        else:
            fixed, stats = fix_materialicons(iia, jar, None, target_size=args.target_size)

    if args.tools_only:
        fixed = {k: v for k, v in fixed.items() if is_tool_asset(k)}
        stats["tools_only_filter"] = True
        stats["fixed_file_count"] = len(fixed)

    written = 0
    for asset, data in sorted(fixed.items()):
        dest = args.out / asset
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.is_file() and dest.read_bytes() == data:
            continue
        dest.write_bytes(data)
        written += 1

    report = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "method": (
            f"NN scale tool heads to {args.target_size}x{args.target_size}, "
            "translate opaque TL to FTI (preferred) or jar (incl. NONE) fractional "
            "placement; per-stem median fallback only; NN scale overlays to match base"
        ),
        "iia_source": str(args.iia),
        "jar_source": str(args.gregtech),
        "fti_source": str(fti_path) if fti_path else None,
        "out": str(args.out),
        "files_written_this_run": written,
        **stats,
    }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(
        f"Fixed materialicons: {stats['fixed_file_count']} files "
        f"(translated={stats['tool_bases_translated']}, "
        f"aligned={stats['tool_bases_already_aligned']}, "
        f"stem_median={stats['tool_bases_stem_median']}, "
        f"overlays_resized={stats['overlays_resized']}); "
        f"refs={stats['ref_source_counts']}; "
        f"wrote {written} under {args.out}; report {args.report}"
    )


if __name__ == "__main__":
    main()
