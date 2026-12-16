#!/usr/bin/env python3
"""Author bronze BF controller faces + bronze-plated brick casing in brick style.

Primitive Bronze BF draws MACHINE_BRONZEPLATEDBRICKS (casing) + MACHINE_BRONZEBLASTFURNACE*
(overlay). FTI ships riveted metal plated bricks; prior IIA overlay matched that riveted
look. User wants brick-blast-furnace consistency: brick pattern on bronze-plated bricks
with a brick-BF-style door overlay (not a glossy riveted metal face).

Method:
  1. MACHINE_BRONZEPLATEDBRICKS: take FTI MACHINE_CASING_DENSEBRICKS brick layout,
     remap luminance into the FTI MACHINE_BRONZEBRICKS_SIDE bronze palette, scale to 64.
  2. MACHINE_BRONZEBLASTFURNACE*: take FTI MACHINE_CASING_BRICKEDBLASTFURNACE_* faces,
     remap brick-toned pixels into the same bronze brick palette (keep dark door void /
     metal frame structure), scale to 64; active/glow become 4-frame vertical strips
     matching prior IIA animation layout when source is single-frame.
"""
from __future__ import annotations

import argparse
import io
import json
import zipfile
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
ICONSETS = "assets/gregtech/textures/blocks/iconsets"


def load_zip_png(zf: zipfile.ZipFile, name: str) -> Image.Image:
    path = f"{ICONSETS}/{name}"
    try:
        data = zf.read(path)
    except KeyError:
        for n in zf.namelist():
            if n.replace("\\", "/").endswith("/" + name):
                data = zf.read(n)
                break
        else:
            raise KeyError(path)
    return Image.open(io.BytesIO(data)).convert("RGBA")


def nn(im: Image.Image, size: int) -> Image.Image:
    if im.size == (size, size):
        return im
    return im.resize((size, size), Image.Resampling.NEAREST)


def sample_bronze_palette(*images: Image.Image) -> list[tuple[int, int, int]]:
    """Collect warm bronze RGB sorted by luminance for remapping."""
    seen: dict[tuple[int, int, int], int] = {}
    for bronze in images:
        px = bronze.load()
        w, h = bronze.size
        for y in range(h):
            for x in range(w):
                r, g, b, a = px[x, y]
                if a < 10:
                    continue
                # Prefer warm bronze-ish pixels (r dominant, not grey)
                if r < 80:
                    continue
                if r + 10 < g or r + 10 < b:
                    continue
                if max(r, g, b) - min(r, g, b) < 12 and r < 140:
                    continue
                key = (r, g, b)
                seen[key] = seen.get(key, 0) + 1
    items = sorted(
        seen.items(),
        key=lambda kv: (0.299 * kv[0][0] + 0.587 * kv[0][1] + 0.114 * kv[0][2], -kv[1]),
    )
    if len(items) <= 64:
        return [c for c, _ in items]
    step = max(1, len(items) // 64)
    return [items[i][0] for i in range(0, len(items), step)]


def luminance(rgb: tuple[int, int, int]) -> float:
    r, g, b = rgb
    return 0.299 * r + 0.587 * g + 0.114 * b


def is_door_void(rgb: tuple[int, int, int], a: int) -> bool:
    if a < 10:
        return True
    return max(rgb) <= 28


def is_metal_frame(rgb: tuple[int, int, int]) -> bool:
    """Grey metal frame / hinge on brick BF overlay — keep structure, lightly bronze-tint."""
    r, g, b = rgb
    mx, mn = max(r, g, b), min(r, g, b)
    return mx - mn < 28 and 40 <= mx <= 200


def remap_bricks_to_bronze(
    src: Image.Image,
    palette: list[tuple[int, int, int]],
    *,
    keep_void: bool = True,
    tint_metal: bool = True,
) -> Image.Image:
    out = Image.new("RGBA", src.size, (0, 0, 0, 0))
    sp = src.load()
    op = out.load()
    pal_lums = [luminance(c) for c in palette]
    lum_min, lum_max = min(pal_lums), max(pal_lums)

    def nearest_bronze(lum: float) -> tuple[int, int, int]:
        # Map source lum into palette lum range
        if lum_max <= lum_min:
            return palette[len(palette) // 2]
        t = (lum - 40) / 180.0  # brick source typical range
        t = max(0.0, min(1.0, t))
        target = lum_min + t * (lum_max - lum_min)
        best = palette[0]
        best_d = abs(luminance(best) - target)
        for c in palette:
            d = abs(luminance(c) - target)
            if d < best_d:
                best, best_d = c, d
        return best

    for y in range(src.size[1]):
        for x in range(src.size[0]):
            r, g, b, a = sp[x, y]
            if a < 10:
                op[x, y] = (0, 0, 0, 0)
                continue
            rgb = (r, g, b)
            if keep_void and is_door_void(rgb, a):
                op[x, y] = (r, g, b, a)
                continue
            if tint_metal and is_metal_frame(rgb):
                # Soft bronze tint on grey frame so it sits on bronze bricks
                br = nearest_bronze(luminance(rgb))
                mix = 0.35
                op[x, y] = (
                    int(r * (1 - mix) + br[0] * mix),
                    int(g * (1 - mix) + br[1] * mix),
                    int(b * (1 - mix) + br[2] * mix),
                    a,
                )
                continue
            br = nearest_bronze(luminance(rgb))
            op[x, y] = (*br, a)
    return out


def make_anim_strip(frame: Image.Image, frames: int = 4) -> Image.Image:
    """Stack identical frames vertically (idle anim placeholder) or vary glow slightly."""
    w, h = frame.size
    strip = Image.new("RGBA", (w, h * frames), (0, 0, 0, 0))
    for i in range(frames):
        strip.paste(frame, (0, i * h))
    return strip


def write_png(path: Path, im: Image.Image) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    buf = io.BytesIO()
    im.convert("RGBA").save(buf, format="PNG", optimize=True)
    path.write_bytes(buf.getvalue())


def write_mcmeta(path: Path, frametime: int = 2) -> None:
    path.write_text(
        json.dumps({"animation": {"frametime": frametime}}, indent=2) + "\n",
        encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--fti",
        type=Path,
        default=ROOT / ".pack-cache/iia-pack-sources/GTNH-FTI-Faithful-2.1.0.zip",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "resourcepacks/iia-authored",
    )
    parser.add_argument("--size", type=int, default=64)
    args = parser.parse_args()
    if not args.fti.is_file():
        raise SystemExit(f"Missing FTI: {args.fti}")

    with zipfile.ZipFile(args.fti) as fti:
        bronze_side = load_zip_png(fti, "MACHINE_BRONZEBRICKS_SIDE.png")
        bronze_plated = load_zip_png(fti, "MACHINE_BRONZEPLATEDBRICKS.png")
        dense = load_zip_png(fti, "MACHINE_CASING_DENSEBRICKS.png")
        bf_inactive = load_zip_png(fti, "MACHINE_CASING_BRICKEDBLASTFURNACE_INACTIVE.png")
        bf_active = load_zip_png(fti, "MACHINE_CASING_BRICKEDBLASTFURNACE_ACTIVE.png")
        bf_glow = load_zip_png(fti, "MACHINE_CASING_BRICKEDBLASTFURNACE_ACTIVE_GLOW.png")

    palette = sample_bronze_palette(bronze_side, bronze_plated)
    if len(palette) < 8:
        raise SystemExit(f"Bronze palette too small: {len(palette)}")

    plated = remap_bricks_to_bronze(nn(dense, args.size), palette, keep_void=False, tint_metal=False)
    face = remap_bricks_to_bronze(nn(bf_inactive, args.size), palette)
    active = remap_bricks_to_bronze(nn(bf_active, args.size), palette)
    # Glow: keep alpha shape, bronze-tint non-void
    glow = remap_bricks_to_bronze(nn(bf_glow, args.size), palette, keep_void=True, tint_metal=False)

    active_strip = make_anim_strip(active, 4)
    glow_strip = make_anim_strip(glow, 4)

    out_icons = args.out / ICONSETS
    write_png(out_icons / "MACHINE_BRONZEPLATEDBRICKS.png", plated)
    write_png(out_icons / "MACHINE_BRONZEBLASTFURNACE.png", face)
    write_png(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE.png", active_strip)
    write_png(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE_GLOW.png", glow_strip)
    write_mcmeta(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE.png.mcmeta")
    write_mcmeta(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE_GLOW.png.mcmeta")

    report = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "method": "densebricks/brick-BF remap into FTI bronzebricks palette @64",
        "palette_size": len(palette),
        "size": args.size,
        "files": [
            "MACHINE_BRONZEPLATEDBRICKS.png",
            "MACHINE_BRONZEBLASTFURNACE.png",
            "MACHINE_BRONZEBLASTFURNACE_ACTIVE.png",
            "MACHINE_BRONZEBLASTFURNACE_ACTIVE_GLOW.png",
        ],
    }
    (args.out / "bronze-bf-brick-report.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"Wrote bronze BF brick overlay + plated bricks ({args.size}px, "
        f"palette={len(palette)}) under {out_icons}"
    )


if __name__ == "__main__":
    main()
