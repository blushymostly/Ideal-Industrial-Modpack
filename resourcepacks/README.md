# Ideal Industrial resource packs

## `IIA.zip` (Faithful overlay)

Enable **GTNH FTI Faithful** (or Faithful x32) first, then **IIA**.

This overlay fills textures Faithful does not ship yet:

- IIS machines under `assets/gregtech/textures/blocks/iis/` (filter, organic replicator, well, primitive digger/miner)
- Faithful-aligned pump casings / water-pump overlays, Processing Array front, Robust HSS-G casing, extra Disassembler sides
- Primitive Bronze Blast Furnace controller faces (`MACHINE_BRONZEBLASTFURNACE*`) matched to FTI bronze plated bricks

It intentionally does **not**:

- Merge the full legacy `IIA.Official.v1.19.1` pack (would override Faithful)
- Ship legacy IIA tool `materialicons` — many pick/axe/shovel base+overlay pairs are mismatched sizes (64×64 vs 32×32), which shifts heads vs handles. Jar defaults stay aligned.

### Rebuild

Sources (Faithful zip, legacy IIA zip, IIS GregTech jar) live under `.pack-cache/iia-pack-sources/` after extraction from the runtime snapshot. Authored Faithful-aligned overrides live in `resourcepacks/iia-authored/`.

```sh
python3 .github/scripts/build_iia_resource_pack.py
```

See `IIA-overlay-summary.json` for counts.

Prism client builds remove `IIA.Official.v1.19.1.zip` from the runtime snapshot and inject this `IIA.zip` via `release/resourcepack-overrides.json`.
