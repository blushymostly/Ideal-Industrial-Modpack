# Ideal Industrial Modpack

Minecraft 1.7.10, Forge 10.13.4.1614, modern Java through LWJGL3ify 3.1.0.
Use 64-bit Java 21 or 25. Client releases import into Prism Launcher or MultiMC;
server releases include the Forge libraries and Windows/Linux launch scripts.

## Repository layout

The repository root is the **Minecraft game directory**, as in
[GT New Horizons](https://github.com/GTNewHorizons/GT-New-Horizons-Modpack).
In the development instance this is `D:\Prism\instances\IIS New Horizons\minecraft`.
The `.git` directory lives there; the parent directory remains Prism's local instance.

- `config/`, `scripts/`, `config/txloader/load/`: pack configuration, recipes and bundled resources.
- `raw/prism/`: portable launcher metadata and component patches, without personal Java paths or account data.
- `raw/server/`: server bootstrap metadata, arguments and launch scripts.
- `release/runtime.lock.json`: exact binary dependencies, side assignments, sizes and SHA-256 checksums.
- `release/extra-mods.json`: additional pinned dependencies; Forgelin supplies BetterP2P's required Kotlin adapter.
- `.github/scripts/build_pack.py`: reproducible ZIP builder; uses only Python's standard library.

Worlds, JourneyMap world data, logs, generated caches, disabled mods and personal launcher settings
are excluded from Git and releases. Files removed from Git tracking remain on the developer's disk.
The original history and pre-migration working changes are backed up outside the game directory,
in `../patch-build/git-layout-backup-20261207/`.

## Downloads and installation

Download archives from [GitHub Releases](https://github.com/blushymostly/Ideal-Industrial-Modpack/releases).

- `IIS-<version>-Prism.zip`: import with **Add Instance → Import**. Select Java 21 or 25 if required.
- `IIS-<version>-Server.zip`: extract into an empty directory, read the Minecraft EULA,
  accept it in `eula.txt` if you agree, then run `start.bat` or `start.sh`.
- `IIS-<version>-Configs.zip`: configuration/scripts/resources overlay, without mods.
- `SHA256SUMS.txt`: archive checksums.

The `runtime-*` prerelease contains a dependency snapshot for the builder, not an installable modpack.
It preserves the exact IIS-specific and locally patched jars; the release builder never substitutes
unrelated upstream versions. The initial snapshot includes GregTech `5.09.55.38-iis.2`.

## Build and publish

Requirements: Git and Python 3.12 or newer. No third-party Python packages or additional secrets are needed.

```sh
python -m unittest discover -s tests -v
python .github/scripts/build_pack.py check
python .github/scripts/build_pack.py build --version v1.0.0-rc.1
```

The builder downloads the pinned dependency snapshot and official server libraries,
checks their hashes, and writes the three archives plus checksums to `.pack-build/`.
Dependencies are cached in `.pack-cache/`.

Commit pack changes and push them to `main`. To release:

```sh
git tag -a 1.19.12-alpha-2026-12-07 -m "IIS 1.19.12 alpha"
git push origin 1.19.12-alpha-2026-12-07
```

The **Release modpack** workflow builds client, server and configuration archives, retains Actions artifacts,
and publishes them to this repository's GitHub Releases with `GITHUB_TOKEN`.
Tags containing `-rc`, `-pre`, `-beta` or `-alpha` produce prereleases.
Stable tags such as `v1.0.0` produce normal releases.
The workflow can also rebuild an existing tag manually; leave **Publish** off for a build-only verification.

## Updating dependencies

Update the development instance's active mods first. Capture its exact runtime to a new filename/tag:

```sh
python .github/scripts/build_pack.py snapshot --instance .. --output .pack-build/runtime-YYYYMMDD.1.zip --url https://github.com/blushymostly/Ideal-Industrial-Modpack/releases/download/runtime-YYYYMMDD.1/runtime-YYYYMMDD.1.zip
```

Review the changed `release/runtime.lock.json`, including each mod's `side` (`both`, `client` or `server`).
New mods default to `both` unless recognized as client-only; verify a new mod on a dedicated server before releasing.
Publish that ZIP as an asset of the corresponding `runtime-*` prerelease and commit the lock file.
Use a new snapshot tag when changing bytes; checksums make accidental replacement fail the build.
Resource packs are client-only. Backups, generated mod caches and `.disabled` jars are never captured.

### IIA Faithful overlay

`resourcepacks/IIA.zip` is the Ideal Industrial overlay for **GTNH Faithful x32**: IIS machine textures
(remapped to `assets/gregtech/textures/blocks/iis/`) plus GregTech tool `materialicons` that Faithful still
lacks. Enable Faithful, then IIA. Prism builds drop the legacy full `IIA.Official.v1.19.1.zip` from the
runtime snapshot and inject this overlay (`release/resourcepack-overrides.json`). Rebuild with
`python3 .github/scripts/build_iia_resource_pack.py` after placing Faithful / old IIA / GregTech jars under
`.pack-cache/iia-pack-sources/`.

For an explicit GregTech update without changing the installed instance, `snapshot` also accepts
`--gregtech /path/to/gregtech-release.jar`.

## Reference implementation

### TX Loader and music (1.19.13)

TX Loader 1.9.1 reads client assets from `config/txloader/load/`. Prism and Configs include these files.
For an existing instance, remove ResourceLoader and install TX Loader before applying the overlay.
The older `resources/` directory is no longer needed. Use the complete release to update GregTech and Sleeping Bag.
The menu replaces vanilla music. Flora joins vanilla in-game music. Credits are in `iis/music-credits.txt` under the load directory.

The bundled ru_RU files are a subset of the GT New Horizons 2.9.0 TX Loader translations.
Only keys present in client English language files were selected. Existing Cyrillic translations and
GregTech_ru_RU.lang keys take precedence. IIS quests, branding and main menu strings stay separate.

The current version is bundled with the client. The menu reads the latest stable version from
the version.txt asset at GitHub Releases /latest. Runtime snapshots and prereleases do not replace it.
See the [1.19.13 release notes](release/notes/1.19.13.md) and [roadmap](release/ROADMAP.md).

### Client-only mod comparison (before 1.19.13)

The initial server selection was checked against DreamAssemblerXXL's `gtnh-assets.json`.
Exact filename matches and the source checksum are recorded in `release/gtnh-sides.json`.
GTNH's `BOTH_JAVA9` classification is treated as `both` for this Java 21/25 pack.

| Classification | Mods present in IIS |
| --- | --- |
| GTNH CLIENT: removed from the server selection after comparison | DefaultWorldGenerator, Extreme Sound Muffler, UniLib |
| GTNH BOTH: retained on the server after comparison | BlockRenderer6343, FindIt, ModernMarkings, Navigator, WailaHarvestability |
| IIS-specific client entries without an exact filename match | BetterLoadingScreen IIS, CustomMainMenu legacy, InGameInfoXML, ResourceLoader, TConInventoryTabs-Stub |

Shared client entries include Angelica, BetterAchievements, BetterCrashes, ChromaticTooltips,
ChromaticTooltipsCompat, Controlling, CraftPresence, DuraDisplay, JourneyMap, MouseTweaks,
OverloadedArmorBar and SimpleSkinBackport. Differences in version/fork are retained, not upgraded automatically.

GTNH client mods not installed in this IIS instance: BeeBetterAtBees-GTNH, Dashboard,
Default-Configs, DefaultServerList, GTNH-Credits, oauth, PlanNH, Schematica,
TCNodeTracker, TiC-Tooltips, ToroHealth and TX-Loader. They were not added as part of this comparison.

The client-only IIS list has 20 mods, plus two client resource packs. InGameInfoXML,
ResourceLoader and TConInventoryTabs-Stub have no corresponding project in this GTNH client list;
BetterLoadingScreen IIS and the legacy CustomMainMenu have counterparts with different versions/forks.

The source layout and tag-triggered configuration release follow
[GTNH's repository](https://github.com/GTNewHorizons/GT-New-Horizons-Modpack) and
[release workflow](https://github.com/GTNewHorizons/GT-New-Horizons-Modpack/blob/master/.github/workflows/release-tags.yml).
Modern server launch arguments follow the [LWJGL3ify server instructions](https://github.com/GTNewHorizons/lwjgl3ify#server).

## Editing the quest book

BetterQuesting 3.8.92-GTNH reads the split database in `config/betterquesting/DefaultQuests/`.
`QuestSettings.json` holds the pack settings and `QuestLinesOrder.txt` controls chapter order.
Each chapter has a `QuestLines/<chapter>/QuestLine.json` and one coordinate file per visible quest.
Edit the task, reward, prerequisites and English text in `Quests/<chapter>/<quest>.json`.
Shared definitions live in `Quests/MultipleQuestLine`. Unplaced quests live in `Quests/NoQuestLine`.
A shared quest has one definition and one position per chapter.

Keep the UUID suffix of the file name and the high and low ID fields intact.
Russian strings live in `config/betterquesting/resources/iia/lang/ru_RU.lang`.
Find the filename's Base64 suffix without the trailing `==` in the language file.
Use `%n%n` between paragraphs, `%%` for a literal percent sign and `[note]` or `[warn]` for short hints.
Run `python -m unittest discover -s tests -v` after editing. Stage new files so the builder sees them.

## Reference data

The [GTNH 2.9.0 modpack](https://github.com/GTNewHorizons/GT-New-Horizons-Modpack) supplied the reference quest layout, Forestry settings, NEI filters and Russian language data.
The GT fork uses the matching strings from the GTNH GregTech language resources and reads dynamic translations from `GregTech_ru_RU.lang` in the game root. The release builder includes that file and the same tracked `config/` files on both sides, excluding backup files.

The storage and production recipes use the IIS 1.7.10 registry. The [GTNH core mod](https://github.com/GTNewHorizons/NewHorizonsCoreMod) supplied the reference patterns in `ScriptEFR`, `ScriptJABBA` and `AssemblerRecipes`. The two packs use different chest tiers and material IDs.

- `scripts/IISSteamAssembly.zs` uses the steam workbench parts in IIS and separates input and output buses by circuit setting. Steel hulls use mode 9 because mode 8 makes LV machine casings.
- `scripts/IISBatchComponents.zs` adds batch routes alongside the existing IIS electronics recipes. Programmed circuits have stack size zero so the assembler keeps them.
- `scripts/IISBarrels.zs` handles Et Futurum. Keep the 11 structural recipes in `scripts/Jabba.zs` in the same order as the tiers in `config/JABBA.cfg`.
- The IIS GregTech fork populates the Cutter's grouped NEI view after recipe filtering and refreshes it when MineTweaker reloads. Check both `gt.recipe.cuttingsaw` and `gt.recipe.fakecuttingsaw` when testing a runtime update.

The runtime workflow rebuilds the runtime from the published base Prism ZIP and the GregTech jar specified by `release/runtime-source.json`. It also verifies the pinned Hodgepodge download. The generated snapshot and its lock must be published together before a clean CI build can fetch the new runtime. To build directly from a local verified snapshot, use `python .github/scripts/build_pack.py build --version 1.19.13 --runtime path/to/runtime-20261217.3.zip`.
