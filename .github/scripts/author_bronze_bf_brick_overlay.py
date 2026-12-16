#!/usr/bin/env python3
"""Author bronze BF controller as opaque grey metallic door insert.

Keep FTI MACHINE_BRONZEPLATEDBRICKS as the casing (walls). Controller front is
casing + overlay with extFacing (same createTextureWithCasing path as brick BF).

Overlay = grey door insert from FTI brick-BF face (door delta vs dense bricks):
  - opaque grey metal frame / void / ash / fire (alpha 255) — no soft fades
  - clear (alpha 0) only outside the door so plated bricks show through
  - strip warm brick masonry crumbs
  - binary alpha only (0 or 255); no mid-alpha
  - 64x64 to match FTI plated bricks

Do NOT bake plated bricks into the overlay (no bronze full-face bake).
Do NOT ship MACHINE_BRONZEPLATEDBRICKS in IIA.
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


def is_fire(rgb: tuple[int, int, int]) -> bool:
    r, g, b = rgb
    return r >= 180 and g >= 40 and b <= 100 and r >= g + 40


def is_warm_brick(rgb: tuple[int, int, int]) -> bool:
    r, g, b = rgb
    if max(r, g, b) - min(r, g, b) < 22:
        return False
    if r >= 85 and r >= g and r >= b and (r - b) >= 22:
        return True
    if r >= 70 and g >= 50 and b >= 30 and r > b + 12 and abs(r - g) < 50:
        return True
    return False


def door_delta(face: Image.Image, casing: Image.Image, thresh: int = 28) -> Image.Image:
    """Brick-BF pixels that differ from dense bricks (= door hardware)."""
    face = face.convert("RGBA")
    casing = nn(casing.convert("RGBA"), face.size[0])
    out = Image.new("RGBA", face.size, (0, 0, 0, 0))
    fp, cp, op = face.load(), casing.load(), out.load()
    for y in range(face.size[1]):
        for x in range(face.size[0]):
            fr, fg, fb, fa = fp[x, y]
            cr, cg, cb, _ = cp[x, y]
            if fa < 10:
                continue
            if abs(fr - cr) + abs(fg - cg) + abs(fb - cb) > thresh:
                op[x, y] = (fr, fg, fb, 255)
    return out


def clean_grey_door(door: Image.Image, *, keep_fire: bool) -> Image.Image:
    """Keep grey/void/ash/(fire); drop warm brick crumbs; binary alpha."""
    out = Image.new("RGBA", door.size, (0, 0, 0, 0))
    sp, op = door.load(), out.load()
    for y in range(door.size[1]):
        for x in range(door.size[0]):
            r, g, b, a = sp[x, y]
            if a < 10:
                continue
            rgb = (r, g, b)
            if keep_fire and is_fire(rgb):
                op[x, y] = (r, g, b, 255)
                continue
            if is_warm_brick(rgb):
                continue
            # void / ash / grey metal
            op[x, y] = (r, g, b, 255)
    return out


def fill_interior_holes(im: Image.Image) -> Image.Image:
    """Fill clear pixels inside the door opaque bbox with nearest grey neighbor.

    Stripping warm brick crumbs otherwise leaves 1–2px holes that show plated
    bronze through as a bright orange speck on the grey frame.
    """
    im = im.copy()
    w, h = im.size
    px = im.load()
    xs: list[int] = []
    ys: list[int] = []
    for y in range(h):
        for x in range(w):
            if px[x, y][3] > 0:
                xs.append(x)
                ys.append(y)
    if not xs:
        return im
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)

    def nearest_grey(sx: int, sy: int) -> tuple[int, int, int, int] | None:
        best = None
        best_d = 10**9
        for rad in range(1, 8):
            for dy in range(-rad, rad + 1):
                for dx in range(-rad, rad + 1):
                    if abs(dx) != rad and abs(dy) != rad:
                        continue
                    nx, ny = sx + dx, sy + dy
                    if not (0 <= nx < w and 0 <= ny < h):
                        continue
                    r, g, b, a = px[nx, ny]
                    if a < 10 or is_fire((r, g, b)):
                        continue
                    d = abs(dx) + abs(dy)
                    if d < best_d:
                        best_d = d
                        best = (r, g, b, 255)
            if best is not None:
                return best
        return best

    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if px[x, y][3] > 0:
                continue
            fill = nearest_grey(x, y)
            if fill is not None:
                px[x, y] = fill
    return im


def to_size_binary(im: Image.Image, size: int) -> Image.Image:
    im = nn(im, size)
    px = im.load()
    for y in range(size):
        for x in range(size):
            r, g, b, a = px[x, y]
            px[x, y] = (r, g, b, 255 if a > 10 else 0)
    return im


def make_anim_strip(frame: Image.Image, frames: int = 4) -> Image.Image:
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


def alpha_stats(im: Image.Image) -> dict:
    px = list(im.getdata())
    return {
        "clear": sum(1 for p in px if p[3] == 0),
        "opaque": sum(1 for p in px if p[3] == 255),
        "mid": sum(1 for p in px if 0 < p[3] < 255),
        "clear_ratio": round(sum(1 for p in px if p[3] == 0) / len(px), 3),
    }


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
        dense = load_zip_png(fti, "MACHINE_CASING_DENSEBRICKS.png")
        bf_inactive = load_zip_png(fti, "MACHINE_CASING_BRICKEDBLASTFURNACE_INACTIVE.png")
        bf_active = load_zip_png(fti, "MACHINE_CASING_BRICKEDBLASTFURNACE_ACTIVE.png")
        bf_glow = load_zip_png(fti, "MACHINE_CASING_BRICKEDBLASTFURNACE_ACTIVE_GLOW.png")

    idle = to_size_binary(
        fill_interior_holes(clean_grey_door(door_delta(bf_inactive, dense), keep_fire=False)),
        args.size,
    )
    active = to_size_binary(
        fill_interior_holes(clean_grey_door(door_delta(bf_active, dense), keep_fire=True)),
        args.size,
    )
    glow = to_size_binary(bf_glow, args.size)

    for label, im in (("idle", idle), ("active", active)):
        st = alpha_stats(im)
        if st["mid"]:
            raise SystemExit(f"{label} has mid alphas {st['mid']} — need binary 0/255")
        # Clear only outside the door; door itself stays fully opaque grey.
        if st["clear"] < 1:
            raise SystemExit(f"{label} has no clear pixels — would hide plated bricks")
        if st["opaque"] < 80:
            raise SystemExit(f"{label} only {st['opaque']} opaque pixels — door missing")

    out_icons = args.out / ICONSETS
    write_png(out_icons / "MACHINE_BRONZEBLASTFURNACE.png", idle)
    write_png(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE.png", make_anim_strip(active, 4))
    write_png(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE_GLOW.png", make_anim_strip(glow, 4))
    write_mcmeta(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE.png.mcmeta")
    write_mcmeta(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE_GLOW.png.mcmeta")

    plated = out_icons / "MACHINE_BRONZEPLATEDBRICKS.png"
    removed = False
    if plated.is_file():
        plated.unlink()
        removed = True

    report = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "method": (
            "opaque grey metallic door insert from brick-BF door delta; "
            "binary alpha 0/255 (clear only outside door); FTI plated bricks casing untouched"
        ),
        "idle": alpha_stats(idle),
        "active": alpha_stats(active),
        "removed_MACHINE_BRONZEPLATEDBRICKS": removed,
        "files": [
            "MACHINE_BRONZEBLASTFURNACE.png",
            "MACHINE_BRONZEBLASTFURNACE_ACTIVE.png",
            "MACHINE_BRONZEBLASTFURNACE_ACTIVE_GLOW.png",
        ],
    }
    (args.out / "bronze-bf-brick-report.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"Wrote grey door alpha overlays @ {args.size}px "
        f"(idle clear={report['idle']['clear_ratio']:.0%}, "
        f"opaque={report['idle']['opaque']}) under {out_icons}"
    )


if __name__ == "__main__":
    main()
