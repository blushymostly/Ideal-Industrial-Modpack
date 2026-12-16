# Ideal Industrial resource packs

## `IIA.zip` (Faithful overlay)

Enable **GTNH Faithful x32** first, then **IIA**.

This overlay fills textures Faithful does not ship yet:

- IIS machines under `assets/gregtech/textures/blocks/iis/` (filter, organic replicator, well, primitive digger/miner)
- IIS pump intakes / water-pump overlays, Processing Array front, Robust HSS-G casing, extra Disassembler sides
- GregTech `materialicons` tool textures present in the old IdealIndustrial pack but missing from Faithful

It intentionally does **not** merge the full legacy `IIA.Official.v1.19.1` pack, which would override Faithful’s modern art.

### Rebuild

Sources (Faithful zip, legacy IIA zip, IIS GregTech jar) live under `.pack-cache/iia-pack-sources/` after extraction from the runtime snapshot:

```sh
python3 .github/scripts/build_iia_resource_pack.py
```

See `IIA-overlay-summary.json` for counts and remaining jar-only tool gaps.

Prism client builds remove `IIA.Official.v1.19.1.zip` from the runtime snapshot and inject this `IIA.zip` via `release/resourcepack-overrides.json`.
