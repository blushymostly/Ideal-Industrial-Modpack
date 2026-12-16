#!/usr/bin/env python3
"""Author bronze BF controller overlays (true alpha) for bronze-plated bricks.

Primitive Bronze BF draws:
  MACHINE_BRONZEPLATEDBRICKS (casing, from FTI) + MACHINE_BRONZEBLASTFURNACE* (overlay)

Do NOT replace the plated-bricks casing with a full face. Author only the controller
overlay: brick-BF door/furnace mouth with transparency everywhere else so the plated
bricks base shows through (same layering as brick BF: casing + overlay).

Method:
  1. Upscale FTI MACHINE_CASING_BRICKEDBLASTFURNACE_* to 64.
  2. Locate the dark furnace void; keep a padded bbox.
  3. Inside the bbox, keep door void / ash / grey metal frame pixels; drop warm brick
     masonry so it does not paint over bronze plated bricks.
  4. Outside the bbox: fully transparent.
  5. Active glow keeps its native alpha (already overlay-like).
  6. Active/glow written as 4-frame vertical strips for .mcmeta animation.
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


def is_warm_brick(rgb: tuple[int, int, int]) -> bool:
    r, g, b = rgb
    # Tan/brown masonry from brick BF — must not cover plated bricks.
    if max(r, g, b) - min(r, g, b) < 18:
        return False  # grey metal
    if r >= 90 and r >= g and r >= b and (r - b) >= 25:
        return True
    if r >= 70 and g >= 50 and b >= 35 and r > b + 15 and abs(r - g) < 45:
        return True
    return False


def is_fire(rgb: tuple[int, int, int]) -> bool:
    r, g, b = rgb
    return r >= 180 and g >= 40 and b <= 100 and r >= g + 40


def is_door_content(rgb: tuple[int, int, int], a: int, *, allow_fire: bool) -> bool:
    if a < 10:
        return False
    r, g, b = rgb
    mx = max(r, g, b)
    if mx <= 55:
        return True  # void / ash
    if allow_fire and is_fire(rgb):
        return True
    if is_warm_brick(rgb):
        return False
    # Grey metal frame / hinge / ash highlights
    if max(r, g, b) - min(r, g, b) <= 35 and 40 <= mx <= 210:
        return True
    return False


def find_void_bbox(face: Image.Image, void_max: int = 40) -> tuple[int, int, int, int] | None:
    px = face.load()
    xs: list[int] = []
    ys: list[int] = []
    for y in range(face.size[1]):
        for x in range(face.size[0]):
            r, g, b, a = px[x, y]
            if a > 10 and max(r, g, b) <= void_max:
                xs.append(x)
                ys.append(y)
    if not xs:
        return None
    return min(xs), min(ys), max(xs) + 1, max(ys) + 1


def find_fire_bbox(face: Image.Image) -> tuple[int, int, int, int] | None:
    px = face.load()
    xs: list[int] = []
    ys: list[int] = []
    for y in range(face.size[1]):
        for x in range(face.size[0]):
            r, g, b, a = px[x, y]
            if a > 10 and is_fire((r, g, b)):
                xs.append(x)
                ys.append(y)
    if not xs:
        return None
    return min(xs), min(ys), max(xs) + 1, max(ys) + 1


def brick_bf_to_overlay(
    face: Image.Image,
    pad: int = 5,
    *,
    bbox: tuple[int, int, int, int] | None = None,
    allow_fire: bool = False,
) -> Image.Image:
    """Keep furnace door content; transparent elsewhere (incl. brick masonry)."""
    out = Image.new("RGBA", face.size, (0, 0, 0, 0))
    if bbox is None:
        bbox = find_void_bbox(face)
    if bbox is None and allow_fire:
        bbox = find_fire_bbox(face)
    if bbox is None:
        return out
    x0, y0, x1, y1 = bbox
    x0 = max(0, x0 - pad)
    y0 = max(0, y0 - pad)
    x1 = min(face.size[0], x1 + pad)
    y1 = min(face.size[1], y1 + pad)

    sp = face.load()
    op = out.load()
    for y in range(y0, y1):
        for x in range(x0, x1):
            r, g, b, a = sp[x, y]
            if is_door_content((r, g, b), a, allow_fire=allow_fire):
                op[x, y] = (r, g, b, a)
    return out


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
        bf_inactive = load_zip_png(fti, "MACHINE_CASING_BRICKEDBLASTFURNACE_INACTIVE.png")
        bf_active = load_zip_png(fti, "MACHINE_CASING_BRICKEDBLASTFURNACE_ACTIVE.png")
        bf_glow = load_zip_png(fti, "MACHINE_CASING_BRICKEDBLASTFURNACE_ACTIVE_GLOW.png")

    idle_src = nn(bf_inactive, args.size)
    active_src = nn(bf_active, args.size)
    # Active face is filled with fire (no dark void) — reuse idle void bbox.
    idle_bbox = find_void_bbox(idle_src)
    face = brick_bf_to_overlay(idle_src, bbox=idle_bbox, allow_fire=False)
    active = brick_bf_to_overlay(active_src, bbox=idle_bbox, allow_fire=True)
    # Glow is already mostly transparent — NN scale only, keep alpha
    glow = nn(bf_glow, args.size)

    # Ensure overlays actually have transparency
    def clear_ratio(im: Image.Image) -> float:
        px = list(im.getdata())
        return sum(1 for p in px if p[3] <= 10) / len(px)

    for label, im in (("idle", face), ("active", active)):
        ratio = clear_ratio(im)
        if ratio < 0.5:
            raise SystemExit(f"{label} overlay only {ratio:.0%} clear — expected true overlay")
        if ratio > 0.98:
            raise SystemExit(f"{label} overlay {ratio:.0%} clear — door content missing")

    active_strip = make_anim_strip(active, 4)
    glow_strip = make_anim_strip(glow, 4)

    out_icons = args.out / ICONSETS
    write_png(out_icons / "MACHINE_BRONZEBLASTFURNACE.png", face)
    write_png(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE.png", active_strip)
    write_png(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE_GLOW.png", glow_strip)
    write_mcmeta(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE.png.mcmeta")
    write_mcmeta(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE_GLOW.png.mcmeta")

    # Remove prior full-face plated-bricks override if present
    plated = out_icons / "MACHINE_BRONZEPLATEDBRICKS.png"
    removed_plated = False
    if plated.is_file():
        plated.unlink()
        removed_plated = True

    report = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "method": "brick-BF door bbox → alpha overlay on FTI bronze plated bricks (no casing replace)",
        "size": args.size,
        "idle_clear_ratio": round(clear_ratio(face), 3),
        "active_clear_ratio": round(clear_ratio(active), 3),
        "removed_MACHINE_BRONZEPLATEDBRICKS": removed_plated,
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
        f"Wrote bronze BF alpha overlays @ {args.size}px "
        f"(idle clear={report['idle_clear_ratio']:.0%}, "
        f"active clear={report['active_clear_ratio']:.0%}"
        f"{', removed plated override' if removed_plated else ''}) under {out_icons}"
    )


if __name__ == "__main__":
    main()
