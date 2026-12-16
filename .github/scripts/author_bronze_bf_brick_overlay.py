#!/usr/bin/env python3
"""Author bronze BF controller faces matching brick-BF overlay layering.

Brick BF (FTI) uses a *full opaque* front overlay that is dense-bricks + door
baked together. Sides use the casing alone; the front overlay completely covers
the casing but looks continuous with it.

Bronze BF must match that pattern:
  casing  = MACHINE_BRONZEPLATEDBRICKS (FTI, untouched)
  overlay = plated-bricks face with brick-BF door punched in (bronze-tinted frame)

Do NOT ship a transparent grey door cutout (looks like a baked metal plate on
bronze). Do NOT replace MACHINE_BRONZEPLATEDBRICKS in the pack.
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


def door_delta(face: Image.Image, casing: Image.Image, thresh: int = 28) -> Image.Image:
    """Pixels where brick-BF face differs from its dense-brick casing (= door)."""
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
                op[x, y] = (fr, fg, fb, fa)
    return out


def bake_plated_with_door(
    plated: Image.Image,
    door: Image.Image,
    *,
    active: bool,
) -> Image.Image:
    """Full opaque face: bronze plated bricks + door (bronze-tinted frame)."""
    base = nn(plated, 64).copy()
    door = nn(door, 64)
    bp, dp = base.load(), door.load()
    for y in range(64):
        for x in range(64):
            r, g, b, a = dp[x, y]
            if a < 10:
                continue
            mx = max(r, g, b)
            chroma = mx - min(r, g, b)
            if active and is_fire((r, g, b)):
                bp[x, y] = (r, g, b, 255)
            elif mx <= 45:
                # Furnace void / dark ash floor
                bp[x, y] = (max(6, r), max(6, g), max(6, b), 255)
            elif chroma <= 35 and mx > 45:
                # Grey metal frame from brick BF → bronze-tint using plated pixel
                pr, pg, pb, _ = bp[x, y]
                t = mx / 255.0
                # Mix plated bronze with luminance of the frame for rivet continuity
                bp[x, y] = (
                    int(pr * (0.55 + 0.25 * t) + 40 * t),
                    int(pg * (0.55 + 0.20 * t) + 18 * t),
                    int(pb * (0.55 + 0.10 * t) + 6 * t),
                    255,
                )
            else:
                # Ash / soot detail — darken plated slightly
                pr, pg, pb, _ = bp[x, y]
                bp[x, y] = (min(pr, r + 40), min(pg, g + 30), min(pb, b + 20), 255)
    return base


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
    args = parser.parse_args()
    if not args.fti.is_file():
        raise SystemExit(f"Missing FTI: {args.fti}")

    with zipfile.ZipFile(args.fti) as fti:
        plated = load_zip_png(fti, "MACHINE_BRONZEPLATEDBRICKS.png")
        dense = load_zip_png(fti, "MACHINE_CASING_DENSEBRICKS.png")
        bf_inactive = load_zip_png(fti, "MACHINE_CASING_BRICKEDBLASTFURNACE_INACTIVE.png")
        bf_active = load_zip_png(fti, "MACHINE_CASING_BRICKEDBLASTFURNACE_ACTIVE.png")
        bf_glow = load_zip_png(fti, "MACHINE_CASING_BRICKEDBLASTFURNACE_ACTIVE_GLOW.png")

    door_idle = door_delta(bf_inactive, dense)
    door_active = door_delta(bf_active, dense)
    face = bake_plated_with_door(plated, door_idle, active=False)
    active = bake_plated_with_door(plated, door_active, active=True)
    glow = nn(bf_glow, 64)  # already alpha glow

    # Must be full opaque like brick BF overlay (except glow)
    for label, im in (("idle", face), ("active", active)):
        clear = sum(1 for p in im.getdata() if p[3] <= 10)
        if clear:
            raise SystemExit(f"{label} has {clear} clear pixels — brick-BF style must be opaque")

    out_icons = args.out / ICONSETS
    write_png(out_icons / "MACHINE_BRONZEBLASTFURNACE.png", face)
    write_png(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE.png", make_anim_strip(active, 4))
    write_png(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE_GLOW.png", make_anim_strip(glow, 4))
    write_mcmeta(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE.png.mcmeta")
    write_mcmeta(out_icons / "MACHINE_BRONZEBLASTFURNACE_ACTIVE_GLOW.png.mcmeta")

    plated_path = out_icons / "MACHINE_BRONZEPLATEDBRICKS.png"
    removed = False
    if plated_path.is_file():
        plated_path.unlink()
        removed = True

    report = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "method": (
            "brick-BF style: full opaque overlay = FTI plated bricks + door delta "
            "from densebricks/bricked-BF (bronze-tinted frame); casing untouched"
        ),
        "door_idle_pixels": sum(1 for p in door_idle.getdata() if p[3] > 10),
        "door_active_pixels": sum(1 for p in door_active.getdata() if p[3] > 10),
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
        f"Wrote brick-BF-style bronze controller faces "
        f"(door pixels idle={report['door_idle_pixels']}, "
        f"active={report['door_active_pixels']}) under {out_icons}"
    )


if __name__ == "__main__":
    main()
