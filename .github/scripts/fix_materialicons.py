#!/usr/bin/env python3
"""Fix Ideal Industrial materialicons for Faithful/jar tool alignment.

Legacy IIA tool heads are often 64x64 art whose opaque content sits further
right than the GregTech jar 16x16 templates (and FTI 32x32 sticks). Sword pairs
were already 32x32 with matching fractional placement and looked fine.

Method:
  1. For tool-head *bases* with a jar reference: nearest-neighbor scale to
     TARGET_SIZE, then translate so the opaque top-left matches the jar's
     fractional placement (preserves IIA shading; does not crop-fit).
  2. For tool-head bases without a jar reference: apply the median translate
     learned from same-size siblings that did have a reference, else NN scale.
  3. For every base/overlay pair: ensure identical dimensions by nearest-
     neighbor scaling the smaller image up to the larger (or to TARGET_SIZE
     for tool heads). Empty overlays stay empty at the matched size.
  4. Non-tool materialicons: only size-match base/overlay pairs; no translate.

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

TARGET_SIZE = 32  # match FTI Faithful stick / working sword resolution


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
    # Paste with clipping for negative offsets
    src_x = max(0, -dx)
    src_y = max(0, -dy)
    dst_x = max(0, dx)
    dst_y = max(0, dy)
    crop = scaled.crop((src_x, src_y, scaled.size[0], scaled.size[1]))
    # Also clip if paste would exceed canvas
    max_w = target - dst_x
    max_h = target - dst_y
    if crop.size[0] > max_w or crop.size[1] > max_h:
        crop = crop.crop((0, 0, min(crop.size[0], max_w), min(crop.size[1], max_h)))
    out.alpha_composite(crop, (dst_x, dst_y))
    return out, meta


def match_size(im: Image.Image, size: int) -> Image.Image:
    if im.size == (size, size):
        return im
    if im.size[0] == 0:
        return Image.new("RGBA", (size, size), (0, 0, 0, 0))
    return nn_scale(im, size)


def is_tool_asset(name: str) -> bool:
    base = name[:-4] if name.lower().endswith(".png") else name
    base = base[: -len("_OVERLAY")] if base.endswith("_OVERLAY") else base
    # strip path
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


def fix_materialicons(
    iia: zipfile.ZipFile,
    jar: zipfile.ZipFile,
    target_size: int = TARGET_SIZE,
) -> tuple[dict[str, bytes], dict]:
    iia_icons = collect_from_zip(iia, "assets/gregtech/textures/items/materialicons/")
    jar_icons = collect_from_zip(jar, "assets/gregtech/textures/items/materialicons/")

    # Group by set_dir + stem
    groups: dict[tuple[str, str], dict[str, bytes]] = defaultdict(dict)
    for asset, data in iia_icons.items():
        set_dir, stem, is_ov = asset_stem_key(asset)
        groups[(set_dir, stem)]["overlay" if is_ov else "base"] = data
        groups[(set_dir, stem)]["base_path" if not is_ov else "overlay_path"] = asset

    fixed: dict[str, bytes] = {}
    stats = {
        "source_iia_materialicons": len(iia_icons),
        "pairs": 0,
        "tool_bases_translated": 0,
        "tool_bases_already_aligned": 0,
        "tool_bases_nn_only": 0,
        "overlays_resized": 0,
        "non_tool_size_matched": 0,
        "unchanged": 0,
        "written": 0,
        "dx_dy_samples": [],
    }

    # First pass: tool bases with jar refs — learn median dx/dy for fallback
    learned_shifts: list[tuple[int, int]] = []
    tool_results: dict[tuple[str, str], tuple[Image.Image, dict]] = {}

    for (set_dir, stem), parts in sorted(groups.items()):
        base_data = parts.get("base")
        if base_data is None:
            continue
        base_path = parts["base_path"]
        if not is_tool_asset(base_path):
            continue
        src = load_png(base_data)
        ref_data = jar_icons.get(base_path)
        # Fall back to METALLIC / DULL same stem if this set missing in jar
        if ref_data is None:
            for alt_set in ("METALLIC", "DULL", "SHINY", "DIAMOND"):
                alt = f"assets/gregtech/textures/items/materialicons/{alt_set}/{stem}.png"
                if alt in jar_icons:
                    ref_data = jar_icons[alt]
                    break
        if ref_data is None:
            continue
        ref = load_png(ref_data)
        img, meta = translate_to_ref_frac(src, ref, target_size)
        tool_results[(set_dir, stem)] = (img, meta)
        if meta["method"] == "translate":
            learned_shifts.append((meta["dx"], meta["dy"]))
            stats["tool_bases_translated"] += 1
        elif meta["method"] == "already_aligned":
            stats["tool_bases_already_aligned"] += 1
        else:
            stats["tool_bases_nn_only"] += 1
        if len(stats["dx_dy_samples"]) < 30 and meta["method"] == "translate":
            stats["dx_dy_samples"].append(
                {"path": base_path, "dx": meta["dx"], "dy": meta["dy"], "src": list(src.size)}
            )

    median_dx = 0
    median_dy = 0
    if learned_shifts:
        xs = sorted(s[0] for s in learned_shifts)
        ys = sorted(s[1] for s in learned_shifts)
        median_dx = xs[len(xs) // 2]
        median_dy = ys[len(ys) // 2]
    stats["median_dx"] = median_dx
    stats["median_dy"] = median_dy

    def apply_median_shift(src: Image.Image) -> Image.Image:
        scaled = nn_scale(src, target_size)
        if median_dx == 0 and median_dy == 0:
            return scaled
        out = Image.new("RGBA", (target_size, target_size), (0, 0, 0, 0))
        dx, dy = median_dx, median_dy
        src_x = max(0, -dx)
        src_y = max(0, -dy)
        dst_x = max(0, dx)
        dst_y = max(0, dy)
        crop = scaled.crop((src_x, src_y, scaled.size[0], scaled.size[1]))
        max_w = target_size - dst_x
        max_h = target_size - dst_y
        if crop.size[0] > max_w or crop.size[1] > max_h:
            crop = crop.crop((0, 0, min(crop.size[0], max_w), min(crop.size[1], max_h)))
        out.alpha_composite(crop, (dst_x, dst_y))
        return out

    for (set_dir, stem), parts in sorted(groups.items()):
        stats["pairs"] += 1
        base_data = parts.get("base")
        ov_data = parts.get("overlay")
        base_path = parts.get("base_path")
        ov_path = parts.get("overlay_path")
        tool = bool(base_path and is_tool_asset(base_path)) or bool(
            ov_path and is_tool_asset(ov_path)
        )

        base_im = load_png(base_data) if base_data else None
        ov_im = load_png(ov_data) if ov_data else None

        if tool and base_im is not None:
            if (set_dir, stem) in tool_results:
                base_im, _meta = tool_results[(set_dir, stem)]
            else:
                # no jar ref — median shift from siblings
                base_im = apply_median_shift(base_im)
                stats["tool_bases_nn_only"] += 1
            target = target_size
        elif base_im is not None and ov_im is not None and base_im.size != ov_im.size:
            # non-tool size mismatch: prefer larger dimension (square assumed)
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
        elif tool and ov_im is None and ov_path is None:
            # synthesize empty overlay matching base so future packs stay paired
            pass

        changed = False
        if base_path and base_im is not None:
            out_b = png_bytes(base_im)
            if out_b != base_data:
                changed = True
            fixed[base_path] = out_b
        if ov_path and ov_im is not None:
            out_o = png_bytes(ov_im)
            if out_o != ov_data:
                changed = True
            fixed[ov_path] = out_o
        # overlay-only entries (rare)
        if base_path is None and ov_path and ov_im is not None:
            fixed[ov_path] = png_bytes(match_size(ov_im, target_size if tool else ov_im.size[0]))
            changed = True

        if changed:
            stats["written"] += 1
        else:
            stats["unchanged"] += 1

    stats["fixed_file_count"] = len(fixed)
    stats["target_size"] = target_size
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

    with zipfile.ZipFile(args.iia) as iia, zipfile.ZipFile(args.gregtech) as jar:
        fixed, stats = fix_materialicons(iia, jar, target_size=args.target_size)

    if args.tools_only:
        fixed = {k: v for k, v in fixed.items() if is_tool_asset(k)}
        stats["tools_only_filter"] = True
        stats["fixed_file_count"] = len(fixed)

    # Write into authored tree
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
            "translate opaque TL to jar fractional placement; "
            "NN scale overlays to match base; non-tools size-match only"
        ),
        "iia_source": str(args.iia),
        "jar_source": str(args.gregtech),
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
        f"overlays_resized={stats['overlays_resized']}); "
        f"wrote {written} under {args.out}; report {args.report}"
    )


if __name__ == "__main__":
    main()
