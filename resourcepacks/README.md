# Ideal Industrial resource packs

## `IIA.zip` (Faithful overlay)

Enable **GTNH FTI Faithful** (or Faithful x32) first, then **IIA**.

This overlay fills textures Faithful does not ship yet:

- IIS machines under `assets/gregtech/textures/blocks/iis/` (filter, organic replicator, well, primitive digger/miner)
- Faithful-aligned pump casings / water-pump overlays, Processing Array front, Robust HSS-G casing, extra Disassembler sides
- Primitive Bronze Blast Furnace controller faces (`MACHINE_BRONZEBLASTFURNACE*`) — opaque grey door insert over FTI plated-brick casing
- **Jar-aligned tool `materialicons`** (pick/axe/shovel/etc. at 32×32) so heads sit on Faithful/jar handles

It intentionally does **not**:

- Merge the full legacy `IIA.Official.v1.19.1` pack (would override Faithful)
- Ship raw legacy IIA tool materialicons with mismatched 64×64 bases / 32×32 overlays

### Rebuild

Sources (Faithful zip, legacy IIA zip, IIS GregTech jar) live under `.pack-cache/iia-pack-sources/` after extraction from the runtime snapshot. Authored Faithful-aligned overrides live in `resourcepacks/iia-authored/`.

```sh
# 1) Regenerate jar-aligned tool materialicons into iia-authored/
python3 .github/scripts/fix_materialicons.py --tools-only

# 2) Build overlay zip (merges iia-authored pumps/BF + fixed tools)
python3 .github/scripts/build_iia_resource_pack.py
```

See `IIA-overlay-summary.json` and `materialicons-fix-report.json` for counts.

Prism client builds remove `IIA.Official.v1.19.1.zip` from the runtime snapshot and inject this `IIA.zip` via `release/resourcepack-overrides.json`.
