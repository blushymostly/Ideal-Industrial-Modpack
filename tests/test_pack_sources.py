import base64
from graphlib import TopologicalSorter
import json
from pathlib import Path
import re
import unittest

from test_build_pack import pack


def token(row, prefix="questID"):
    raw = b"".join(row[f"{prefix}{part}:4"].to_bytes(8, "big", signed=True)
                   for part in ("High", "Low"))
    return base64.urlsafe_b64encode(raw).decode()


class PackSourcesTest(unittest.TestCase):
    def test_diagnostics(self):
        extra = json.loads((pack.ROOT / "release/extra-mods.json").read_bytes())
        for mod in ("sparkNH", "Opis", "HelpFixer"):
            matches = [entry["side"] for entry in extra if entry["path"].startswith(f"mods/{mod}-")]
            self.assertEqual(matches, ["both"], mod)
        self.assertIs(json.loads(self.sources["config/spark/config.json"])["backgroundProfiler"], False)
        opis = self.sources["config/Opis.cfg"].decode()
        for key in ("opis", "tables"):
            self.assertIn(f"S:{key}=ADMIN", opis)
        self.assertIn("B:opisrcon.active=false", opis)
        self.assertRegex(opis, r"S:privileged\s*<\s*>")
        self.assertIn(b"B:speedupChunkProviderClient=false", self.sources["config/hodgepodge.cfg"])

    def test_legacy_mod_migration(self):
        cfg = lambda path: self.sources["config/" + path].decode("utf8")
        ratios = cfg("enderio/EnderIO.cfg").split("D:darkSteelPowerDamgeAbsorptionRatios <", 1)[1].split(">", 1)[0]
        self.assertEqual(ratios.split(), ["0.5", "0.6", "0.75", "0.95", "0.95"])
        chests = cfg("IronChest.cfg")
        self.assertIn("B:enableSilverChests=true", chests)
        for metal in ("Steel", "DarkSteel", "Netherite"):
            self.assertIn(f"B:enable{metal}Chests=false", chests)
        self.assertRegex(chests, r"S:blocklistUpgrades\s*<\s*IRON:SILVER\s*>")
        carpenter = cfg("CarpentersBlocks.cfg")
        self.assertIn("I:Smoothness=2", carpenter)
        self.assertIn('I:"MultiBlock Size Limit"=500', carpenter)
        self.assertIn('B:"Enable Freestanding Ladders"=false', carpenter)
        for setting in ('I:"scale(new)"=10', 'S:topleft=2 2', 'B:showInChat=true', 'B:showOnPlayerList=true'):
            self.assertIn(setting, cfg("InGameInfoXML.cfg"))
        self.assertIn("B:stackExperience=true", cfg("Stackie.cfg"))
        self.assertIn("B:stackItems=false", cfg("Stackie.cfg"))
        menu = json.loads(cfg("CustomMainMenu/mainmenu.json"))
        self.assertEqual(menu["images"]["title"]["image"], "iis:orbit/title.png")
        self.assertEqual(set(menu["buttons"]), {"singleplayer", "multiplayer", "mods", "options",
                                                  "quit", "github", "releases", "issues"})
        self.assertTrue(self.sources["config/txloader/load/iis/orbit/title.png"].startswith(b"\x89PNG"))
        lock = json.loads((pack.ROOT / "release/runtime.lock.json").read_bytes())
        for prefix in ("gtnhlib-", "modularui-", "modularui2-", "bdlib-", "ironchest-",
                       "carpentersblocks-", "lunatriuscore-", "ingameinfoxml-", "custommainmenu-"):
            mod, = [e for e in lock["files"] if e["path"].lower().startswith("mods/" + prefix)]
            client = prefix in ("ingameinfoxml-", "custommainmenu-")
            self.assertEqual(mod["side"], "client" if client else "both")

    def test_bed_accepts_all_wool_colours(self):
        bed, = [
            json.loads(data) for name, data in self.sources.items()
            if "/DefaultQuests/Quests/FirstSteps-" in name and "/Bed-" in name
        ]
        script = self.sources["scripts/Beds.zs"].decode("utf8")
        self.assertLess(script.index("recipes.removeShaped(<minecraft:bed>"),
                        script.index("recipes.addShaped(<minecraft:bed>"))
        self.assertEqual(1201, bed["questIDLow:4"])
        task = bed["tasks:9"]["0:10"]
        self.assertEqual("bq_standard:retrieval", task["taskID:8"])
        self.assertEqual(0, task["consume:1"])
        item, = task["requiredItems:9"].values()
        self.assertEqual(("minecraft:bed", "bedWood", 1),
                         (item["id:8"], item["OreDict:8"], item["Count:3"]))

    @classmethod
    def setUpClass(cls):
        cls.sources = pack.tracked_sources()

    def test_menu_and_loading_assets_are_tracked(self):
        menu = json.loads(self.sources["config/CustomMainMenu/mainmenu.json"])
        self.assertNotIn("refresh", menu["buttons"])
        self.assertEqual(menu["other"]["splash-text"]["alignment"], "emblem")
        self.assertTrue(self.sources["config/txloader/load/iis/splashes.txt"])
        self.assertTrue(self.sources["config/BetterLoadingScreen/tips/iis.txt"])
        slides = menu["other"]["background"]["slideshow"]["images"]
        self.assertEqual(len(set(slides)), 7)
        cfg = self.sources["config/BetterLoadingScreen/betterloadingscreen.cfg"].decode()
        loading = set(re.findall(r"iis:orbit/loading/\w+\.png", cfg))
        self.assertEqual(len(loading), 6)
        for path in loading.union(re.findall(r"iis:orbit/[\w/]+\.png", json.dumps(menu))):
            self.assertIn(path.replace("iis:", "config/txloader/load/iis/"), self.sources)

    def test_menu_reads_stable_release_and_bundled_version(self):
        texts = json.loads(self.sources["config/CustomMainMenu/mainmenu.json"])["texts"]
        self.assertEqual(texts["current-version"]["text"], "file:iis:version.txt")
        self.assertEqual(texts["latest-version"]["text"],
                         "web:https://github.com/blushymostly/Ideal-Industrial-Modpack/releases/latest/download/version.txt")
        workflow = (pack.ROOT / ".github/workflows/release-tags.yml").read_text(encoding="utf-8")
        self.assertIn('"$PACK_VERSION" > release/version.txt', workflow)
        self.assertIn('release/SHA256SUMS.txt release/version.txt', workflow)

    def test_smooth_stone_tag_is_limited_to_actual_smelting_inputs(self):
        script = self.sources["scripts/UB.zs"].decode("utf-8")
        self.assertIn("var meta = [0, 1, 2, 3, 4, 5, 6, 7] as int[];", script)
        rocks = script.split("var ubSmoothInputs = [", 1)[1].split("] as IItemStack[]", 1)[0]
        self.assertCountEqual(re.findall(r"<UndergroundBiomes:(\w+)>", rocks),
                              ["igneousStone", "metamorphicStone", "sedimentaryStone"])
        tag = "<ore:iisSmoothStoneInput>"
        self.assertEqual(script.count(tag + ".add("), 2)
        self.assertIn(tag + ".add(ubStone.definition.makeStack(i));", script)
        self.assertIn("for stone in " + tag + ".items", script)
        # Et Futurum registers the vanilla smelt. Include it in the NEI group only.
        smelt = "furnace.addRecipe(<etfuturum:smooth_stone>, stone);"
        self.assertLess(script.index(smelt), script.index(tag + ".add(<minecraft:stone>);"))

    def test_oxygen_mask_uses_quest_glass(self):
        script = self.sources["scripts/Galacticraft.zs"].decode("utf-8")
        self.assertIn("var ReinforcedGlass = <IC2:blockAlloyGlass>;", script)
        mask = script.split("recipes.addShaped(<GalacticraftCore:item.oxygenMask>", 1)[1].split(";", 1)[0]
        self.assertEqual(mask.count("ReinforcedGlass"), 8)
        self.assertIn("<IC2:itemArmorHazmatHelmet>", mask)

    def test_expedition_mod_and_music(self):
        extra = json.loads((pack.ROOT / "release/extra-mods.json").read_bytes())
        sleeping_bags = [entry for entry in extra if entry["path"].startswith("mods/sleepingbag-")]
        self.assertEqual(len(sleeping_bags), 1)
        self.assertEqual(sleeping_bags[0]["side"], "both")
        tx = [entry["side"] for entry in extra if entry["path"].startswith("mods/txloader-")]
        self.assertEqual(tx, ["client"])
        lock = json.loads((pack.ROOT / "release/runtime.lock.json").read_bytes())
        self.assertFalse(any("resourceloader-" in e["path"].lower() for e in lock["files"]))
        self.assertFalse(any(path.startswith("resources/") for path in self.sources))
        self.assertIn("config/txloader/load/iis/version.txt", self.sources)
        self.assertIn("config/txloader/load/iis/button154.png", self.sources)
        self.assertIn("config/txloader/load/minecraft/sounds/random/click.ogg", self.sources)
        events = json.loads(self.sources["config/txloader/load/minecraft/sounds.json"])
        for event, replace, names in [
            ("music.menu", True, ["two_stars", "through_the_stars", "people", "to_the_edge_and_beyond", "song", "absolute_zero"]),
            ("music.game", False, ["flora", "quasar"]),
        ]:
            entry = events[event]
            self.assertEqual(entry["category"], "music")
            self.assertIs(entry["replace"], replace)
            self.assertEqual([s["name"] for s in entry["sounds"]], ["music/iis/" + name for name in names])
            for sound in entry["sounds"]:
                self.assertIs(sound["stream"], True)
                data = self.sources["config/txloader/load/minecraft/sounds/" + sound["name"] + ".ogg"]
                self.assertEqual(data[:4], b"OggS")
                self.assertIn(b"vorbis", data[:64])
        self.assertIn(b"Sol IX", self.sources["config/txloader/load/iis/music-credits.txt"])

    def test_txloader_russian_translations(self):
        names = [name for name in self.sources
                 if name.startswith("config/txloader/load/") and name.endswith("/lang/ru_RU.lang")]
        self.assertIn("config/txloader/load/galacticraftcore/lang/ru_RU.lang", names)
        self.assertIn("config/txloader/load/forestry/lang/ru_RU.lang", names)
        seen = set()
        for name in names:
            for line in self.sources[name].decode("utf-8").splitlines():
                if not line or line.startswith("#"):
                    continue
                key, value = line.split("=", 1)
                self.assertNotIn(key, seen)
                self.assertTrue(value.strip())
                seen.add(key)

    def test_release_settings(self):
        for path, values in {
            "forestry/common.cfg": ["B:copper=false", "B:tin=false", "B:apatite=false"],
            "GregTech/GregTech.cfg": ["B:craftingUnification=true", "B:inventoryUnification=true"],
            "GregTech/WorldGeneration.cfg": ["B:disableVanillaOres=true"],
            "hodgepodge.cfg": ["B:fixInstantMineGhostBlocks=true", "B:disableExtremeHillsEmeraldOre=true"],
            "FloodLights.cfg": ["B:IGWNotifierEnabled=false"],
            "etfuturum/blocksitems.cfg": ["B:enableMutton=true"],
            "etfuturum/world.cfg": ["I:copperClusterSize=0", "B:enableExtraMesaGold=false"],
            "NEI/hiddenitems.cfg": ["Forestry:ingotCopper", "Forestry:ingotTin", "Forestry:resources 0-2",
                                    "Forestry:woodPulp", "GalacticraftCore:item.meteoricIronIngot 0"],
            "railcraft/railcraft.cfg": ["I:coalcoke.torches=8"],
        }.items():
            lines = {s.strip() for s in self.sources["config/" + path].decode().splitlines()}
            for value in values:
                self.assertIn(value, lines, path)
        self.assertIn("GregTech_ru_RU.lang", self.sources)
        self.assertFalse(any(".bak" in path for path in self.sources))

    def test_storage_progression(self):
        config = self.sources["config/JABBA.cfg"].decode().splitlines()
        tiers = [line.strip().split(".", 1)[1] for line in config if line.strip().startswith("Ore.")]
        self.assertEqual(len(tiers), 11)
        self.assertEqual(tiers[2], "plateCastIron")
        self.assertNotIn("IC2:blockFenceIron", "\n".join(config))
        script = self.sources["scripts/Jabba.zs"].decode()
        for index, plate in enumerate(tiers):
            material = plate.removeprefix("plate") if index else "Wood"
            self.assertIn(f"barrelFrame(<JABBA:upgradeStructural:{index}>, "
                          f"<ore:stick{material}>, <ore:plate{material}>);", script.splitlines())
        chests = self.sources["scripts/IronChests.zs"].decode().splitlines()
        for upgrade in ("upgCopperIron", "upgSilverGold"):
            self.assertIn(f"recipes.addShaped({upgrade}, [", chests)
        for chest in ("chestIron", "chestGold"):
            self.assertEqual(chests.count(f"recipes.addShaped({chest}, ["), 2)

        barrels = self.sources["scripts/IISBarrels.zs"].decode()
        for meta in range(11):
            self.assertEqual(barrels.count(f"<etfuturum:barrel_upgrade:{meta}>"), 1)
        for material in ("copper", "iron", "silver", "steel", "gold", "diamond",
                         "obsidian", "darksteel", "netherite"):
            self.assertIn(f"<etfuturum:{material}_barrel>", barrels)

    def test_assembler_routes(self):
        steam = self.sources["scripts/IISSteamAssembly.zs"].decode()
        for meta in (100, 101, 103, 104, 106, 107, 109, 110, 112, 113, 115, 116, 118, 119,
                     31040, 31041, 31046, 31047, 31078, 31080, 31082, 31083, 31084, 31086, 31087):
            self.assertIn(f"Assembler.addRecipe(<gregtech:gt.blockmachines:{meta}>,", steam)
        self.assertIn("hpHull, [steel * 8, <gregtech:gt.integrated_circuit:9> * 0]", steam)
        components = self.sources["scripts/IISBatchComponents.zs"].decode()
        for part, count in (("coil", 8), ("lamp", 16), ("diode", 16), ("capacitor", 12),
                            ("smdResistor", 32), ("smdDiode", 64), ("smdTransistor", 32), ("smdCapacitor", 32)):
            self.assertIn(f"Assembler.addRecipe({part} * {count},", components)
        for line in (steam + components).splitlines():
            if line.startswith("Assembler.addRecipe("):
                inputs = line.split("[", 1)[1].split("]", 1)[0].split(",")
                self.assertLessEqual(len(inputs), 6, line)

    def test_ae2_printed_silicon_uses_ordinary_plate(self):
        source = self.sources["scripts/IISOriginalElectronics.zs"].decode()
        source = "".join(re.sub(r"//[^\n]*", "", source).split())
        self.assertIn("varsiliconPress=<appliedenergistics2:item.ItemMultiMaterial:19>;", source)
        self.assertIn('RecipeRemover.remove("gt.recipe.press",'
                      '[<gregtech:gt.metaitem.01:17856>,siliconPress],[]asIIngredient[]);', source)
        self.assertIn("FormingPress.addRecipe(<appliedenergistics2:item.ItemMultiMaterial:20>,"
                      "<gregtech:gt.metaitem.01:17020>,siliconPress*0,200,16);", source)

    def test_solar_grade_silicon_smelting(self):
        electronics = self.sources["scripts/IISOriginalElectronics.zs"].decode()
        self.assertIn('RecipeRemover.remove("gt.recipe.vacuumfreezer", '
                      '[<gregtech:gt.metaitem.01:12856>], [] as IIngredient[]);', electronics)
        recipes = []
        for path, data in self.sources.items():
            if path.startswith("scripts/") and path.endswith(".zs"):
                source = re.sub(r"//[^\n]*", "", data.decode("utf-8"))
                recipes.extend(re.findall(r"BlastFurnace\.addRecipe\(([^;]*11856>[^;]*)\);", source))
        self.assertEqual(["".join(recipe.split()) for recipe in recipes], [
            "[<gregtech:gt.metaitem.01:11856>],[<gregtech:gt.metaitem.01:2856>],400,120,2273"
        ])

    def test_silicon_boule_cutting(self):
        source = self.sources["scripts/IISOriginalElectronics.zs"].decode()
        # Both registered matches must be removed before adding one IIS cut.
        remove = 'RecipeRemover.remove("gt.recipe.cuttingsaw", [boule], [coolant]);'
        self.assertEqual(source.count(remove), 2)
        self.assertLess(source.rindex(remove), source.index("CuttingSaw.addRecipe("))
        self.assertEqual(source.count("CuttingSaw.addRecipe("), 1)
        self.assertIn("CuttingSaw.addRecipe([wafers], boule, coolant, ticks, eut);", source)
        self.assertCountEqual(
            [line.strip() for line in source.splitlines() if line.strip().startswith("cutBoule(")],
            ["cutBoule(boule, wafers, <liquid:water> * water, ticks, eut);",
             "cutBoule(boule, wafers, <liquid:ic2distilledwater> * distilled, ticks, eut);",
             "cutBoule(boule, wafers, <liquid:lubricant> * lubricant, ticks / 2, eut);"])
        self.assertCountEqual(
            [line.strip() for line in source.splitlines() if line.strip().startswith("sliceSilicon(")],
            [f"sliceSilicon(<gregtech:gt.metaitem.03:{boule}>, <gregtech:gt.metaitem.03:{boule + 3}>"
             f" * {count}, {water}, {distilled}, {lubricant}, {ticks}, {eut});"
             for boule, count, water, distilled, lubricant, ticks, eut in (
                 (32030, 16, 5, 3, 1, 400, 8),
                 (32031, 32, 80, 60, 20, 800, 64),
                 (32032, 64, 960, 721, 240, 1600, 384))])

    def test_batch_component_feedstocks(self):
        source = self.sources["scripts/IISBatchComponents.zs"].decode()
        # Follow the script's aliases so a part cannot silently switch to another
        # material or consume a programmed circuit.
        aliases = dict(re.findall(r"^var (\w+) = (.+);$", source, re.MULTILINE))
        recipes = []
        for machine, args in re.findall(r"^(\w+)\.addRecipe\(([^;]+)\);", source, re.MULTILINE):
            args = re.sub(r"\b\w+\b", lambda m: aliases.get(m[0], m[0]), args)
            recipes.append((machine, " ".join(args.replace("gregtech:gt.metaitem.01:", "").split())))
        for args in (
            "[<2616>, <2615>], <liquid:sulfurdioxide> * 1000, [<2827>], <liquid:oxygen> * 3000, 120, 120, 1200",
            "[<11980> * 2], [<11037>, <11039>], 600, 120, 1200",
            "[<11613>], null, [<2612>], <liquid:oxygen> * 2000, 600, 120, 1500",
            "[<11381>], null, [<2381>, <gregtech:gt.integrated_circuit:11> * 0], "
            "<liquid:oxygen> * 1000, 800, 120, 1000",
            "[<12080>], [<2080>, <gregtech:gt.integrated_circuit:1> * 0], 2400, 480, 2400",
        ):
            self.assertIn(("BlastFurnace", args), recipes)
        self.assertIn(("VacuumFreezer", "<11080>, <12080>, 540"), recipes)
        self.assertIn(("Mixer", "<2381> * 3, [<minecraft:redstone>, <2020>, <2535>, "
                       "<gregtech:gt.integrated_circuit:3> * 0], 300, 8"), recipes)
        diodes = [args for machine, args in recipes if machine == "Assembler" and args.startswith("<32715>")]
        self.assertEqual(len(diodes), 8)
        self.assertEqual(sum("<1980>" in args for args in diodes), 4)
        for args in diodes:
            self.assertIn("<gregtech:gt.integrated_circuit:4> * 0", args)

    def test_rocket_progression(self):
        quests = {}
        for path, data in self.sources.items():
            if path.startswith("config/betterquesting/DefaultQuests/Quests/") and path.endswith(".json"):
                row = json.loads(data)
                quests[row["questIDLow:4"]] = row
        for i, mod, meta, tier in [(634, "GalacticraftCore", 1, 2), (1956, "GalacticraftMars", 0, 3)]:
            row = quests[i]
            self.assertEqual(row["properties:10"]["betterquesting:10"]["taskLogic:8"], "OR")
            item, learned = (row["tasks:9"][k] for k in ("0:10", "1:10"))
            self.assertEqual(item["consume:1"], 0)
            self.assertEqual(item["autoConsume:1"], 0)
            stack = item["requiredItems:9"]["0:10"]
            self.assertEqual((stack["id:8"], stack["Damage:2"]), (mod + ":item.schematic", meta))
            self.assertEqual(learned["taskID:8"], "bq_standard:scoreboard")
            self.assertEqual(learned["scoreName:8"], f"iisRocketT{tier}")
            self.assertEqual(learned["target:3"], 1)
        for i, expected in [(775, {777, 778, 797}), (640, {649, 646}), (20, {633, 635}),
                            (633, {2504, 636}), (1956, {633}), (9, {10, 11, 12, 2502})]:
            self.assertEqual({q["questIDLow:4"] for q in quests[i]["preRequisites:9"].values()}, expected)
        gc = self.sources["scripts/Galacticraft.zs"].decode()
        self.assertEqual(gc.count("gt.metaitem.01:32661>"), 2)
        self.assertEqual(gc.count("gt.metaitem.01:32664>"), 1)
        self.assertNotRegex(gc, r"gt\.metaitem\.01:32(616|619|359|354|352)>")

    def test_rc1_wells_and_ore_generator(self):
        config = self.sources["config/GregTech/UndergroundFluids.cfg"].decode().replace("\r\n", "\n")
        self.assertNotIn("-1", config.split("I:DimBlackList <", 1)[1].split(">", 1)[0])
        for dimension, required in [
            ("-1", {"oxygen", "lava", "liquid_hydricsulfur", "mercury", "molten.redstone", "molten.gold"}),
            ("Moon", {"hydrogen", "helium-3", "saltwater"}),
        ]:
            wells = config.split("S:Dimension=" + dimension + "\n", 1)[1].split("\n    }", 1)[0]
            self.assertTrue(required <= set(re.findall(r"S:Registry=(\S+)", wells)))
            self.assertTrue(all(int(m) > 0 for m in re.findall(r"I:MaxAmount=(\d+)", wells)))
        self.assertFalse(any(path.startswith("config/CustomOreGen/") for path in self.sources))
        lock = json.loads((pack.ROOT / "release/runtime.lock.json").read_bytes())
        self.assertFalse(any("customoregen" in row["path"].lower() for row in lock["files"]))

    def test_electronics_progression(self):
        quests = {}
        for path, data in self.sources.items():
            if path.startswith("config/betterquesting/DefaultQuests/Quests/") and path.endswith(".json"):
                row = json.loads(data)
                quests[row["questIDLow:4"]] = row
        graph = {i: {p["questIDLow:4"] for p in row["preRequisites:9"].values()}
                 for i, row in quests.items()}
        ancestors = {}
        for i in TopologicalSorter(graph).static_order():
            ancestors[i] = graph[i].union(*(ancestors[parent] for parent in graph[i]))
        # A steam-only path must reach the first cables before the LV turbine.
        for i in (289, 416, 1034):
            self.assertTrue({1711, 327, 479, 186} <= ancestors[i])
            self.assertFalse({296, 477, 480, 284} & ancestors[i])
        self.assertEqual(graph[284], {400, 406, 409, 412, 416})
        self.assertTrue({284, 245, 495, 733, 732, 222, 225, 227, 232} <= ancestors[236])
        for i, item, task_type in [(284, "IC2:itemPartCircuit", "crafting"),
                                   (236, "IC2:itemPartCircuitAdv", "retrieval")]:
            props = quests[i]["properties:10"]["betterquesting:10"]
            task = quests[i]["tasks:9"]["0:10"]
            stack = {"id:8": item, "Damage:2": 0, "Count:3": 1, "OreDict:8": ""}
            self.assertEqual(props["icon:10"], stack)
            self.assertEqual(task["requiredItems:9"], {"0:10": stack})
            self.assertEqual(task["taskID:8"], "bq_standard:" + task_type)
            self.assertEqual(task.get("consume:1", 0), 0)
        first = quests[284]["tasks:9"]["0:10"]
        self.assertEqual(first["allowCraft:1"], 1)
        self.assertEqual(first["allowSmelt:1"], 0)
        self.assertEqual(quests[284]["properties:10"]["betterquesting:10"]["lockedProgress:1"], 1)
        for i in (284, 245, 296, 483, 495, 1197, 733, 225, 227, 236):
            parts = quests[i]["tasks:9"]["1:10"]
            self.assertEqual(parts["taskID:8"], "bq_standard:optional_retrieval")
            self.assertEqual(parts["consume:1"], 0)

    def check_quest_materials(self, value, path, allowed_circuit=None):
        if isinstance(value, list):
            for entry in value:
                self.check_quest_materials(entry, path, allowed_circuit)
        if not isinstance(value, dict):
            return
        if "Count:3" in value and "id:8" in value:
            item = value["id:8"]
            self.assertNotIn(item, {
                "Railcraft:firestone.raw", "Forestry:woodPulp", "Forestry:ingotCopper", "Forestry:ingotTin",
                "IC2:itemCasing",
                "minecraft:diamond_ore", "minecraft:iron_ore",
            }, path)
            if item in ("IC2:itemPartCircuit", "IC2:itemPartCircuitAdv"):
                self.assertEqual(item, allowed_circuit, path)
                self.assertEqual(value["OreDict:8"], "", path)
                self.assertEqual(value["Damage:2"], 0, path)
            self.assertNotIn((item, value.get("Damage:2", 0)), {
                ("IC2:itemDust2", 3), ("IC2:itemIngot", 0), ("IC2:itemIngot", 1),
                ("GalacticraftCore:item.meteoricIronIngot", 0),
            }, path)
            if item.startswith("gregtech:"):
                self.assertNotRegex(value.get("OreDict:8", ""),
                                    r"^(dust|ingot|plate|pulp|ore[A-Z]|nugget|stick|rotor|gearGt|bolt|crushed|foil|screw)", path)
        for entry in value.values():
            self.check_quest_materials(entry, path, allowed_circuit)

    def test_quest_cells_and_crafting(self):
        quests = {}
        for path, data in self.sources.items():
            if path.startswith("config/betterquesting/DefaultQuests/Quests/") and path.endswith(".json"):
                quest = json.loads(data)
                quests[quest["questIDLow:4"]] = quest["tasks:9"]

        for uid, fluid in {769: "rocket_fuel", 845: "potion.poison.strong"}.items():
            task = quests[uid]["0:10"]
            self.assertEqual(task["taskID:8"], "bq_standard:retrieval")
            self.assertEqual(task["consume:1"], 0)
            self.assertEqual(task["ignoreNBT:1"], 0)
            self.assertEqual(task["partialMatch:1"], 0)
            cell = task["requiredItems:9"]["0:10"]
            self.assertEqual(cell["id:8"], "IC2:itemFluidCell")
            self.assertEqual(cell["tag:10"]["Fluid:10"], {"Amount:3": 1000, "FluidName:8": fluid})

        for uid, group, damage in [
            (378, "01", 30720), (653, "01", 30495),
            (188, "98", 25), (719, "98", 23), (720, "98", 22),
        ]:
            self.assertEqual(len(quests[uid]), 1)
            task = quests[uid]["0:10"]
            self.assertEqual(task["taskID:8"], "bq_standard:retrieval")
            self.assertEqual(task["consume:1"], 0)
            self.assertEqual(task["requiredItems:9"]["0:10"], {
                "id:8": f"gregtech:gt.metaitem.{group}", "Damage:2": damage, "Count:3": 1, "OreDict:8": "",
            })

        for uid, count in [(435, 1), (422, 4), (403, 10), (453, 26), (296, 1), (1025, 1)]:
            task = quests[uid]["0:10"]
            self.assertEqual(task["taskID:8"], "bq_standard:crafting")
            self.assertEqual(task["allowCraft:1"], 1)
            self.assertEqual(task["requiredItems:9"]["0:10"]["Count:3"], count)
        self.assertEqual(quests[296]["1:10"]["taskID:8"], "bq_standard:optional_retrieval")
        # RailCraft.zs removes the wooden track workbench recipe.
        self.assertEqual(quests[1099]["0:10"]["taskID:8"], "bq_standard:retrieval")
        self.assertEqual(quests[74]["0:10"]["taskID:8"], "bq_standard:crafting")
        self.assertEqual(quests[74]["2:10"]["taskID:8"], "bq_standard:retrieval")

    def test_coke_oven_and_torch_scripts(self):
        railcraft = self.sources["scripts/RailCraft.zs"].decode("utf8")
        self.assertIn("recipes.remove(cokeOven);", railcraft)
        self.assertIn("recipes.remove(<Railcraft:brick.sandy:2>);", railcraft)
        self.assertNotIn("NEI.hide(cokeOven);", railcraft)
        hidden_items = self.sources["config/NEI/hiddenitems.cfg"].decode("utf8")
        self.assertNotIn("Railcraft:machine.alpha 7", hidden_items)
        hidden_handlers = self.sources["config/NEI/hiddenhandlers.cfg"].decode("utf8")
        self.assertNotIn("railcraft.cokeoven", hidden_handlers)
        self.assertNotIn("RecipeHandlerCokeOven", hidden_handlers)
        vanilla = self.sources["scripts/Vanilla.zs"].decode("utf8")
        self.assertIn("recipes.removeShaped(<minecraft:torch>, [[<minecraft:coal>], [<minecraft:stick>]]);", vanilla)
        self.assertIn("recipes.addShaped(<minecraft:torch> * 3, [[<ore:gemCoal>], [<ore:stickWood>]]);", vanilla)
        self.assertIn("recipes.addShaped(<minecraft:torch> * 2, [[<ore:gemCharcoal>], [<ore:stickWood>]]);", vanilla)
        self.assertIn("recipes.addShaped(<minecraft:torch> * 1, [[<ore:gemLignite>], [<ore:stickWood>]]);", vanilla)
        self.assertIn("recipes.addShaped(<minecraft:torch> * 5, [[<ore:fuelCoke>], [<ore:stickWood>]]);", vanilla)
        self.assertNotIn("recipes.remove(<minecraft:torch>);", vanilla)

    def test_default_quest_files_and_translations(self):
        root = "config/betterquesting/DefaultQuests/"
        self.assertNotIn(root[:-1] + ".json", self.sources)
        self.assertEqual(json.loads(self.sources[root + "QuestSettings.json"])["format:8"], "3.1.0")
        ru = self.sources["config/betterquesting/resources/iia/lang/ru_RU.lang"].decode().splitlines()
        translations = {}
        for line in ru:
            if line.startswith("betterquesting."):
                key, value = line.split("=", 1)
                self.assertNotIn(key, translations)
                self.assertNotRegex(value.replace("%%", "").replace("%n", ""), "%")
                translations[key] = value

        order = [line.split(": ", 1)[0] for line in
                 self.sources[root + "QuestLinesOrder.txt"].decode().splitlines()]
        names = [line.split(": ", 1)[1] for line in
                 self.sources[root + "QuestLinesOrder.txt"].decode().splitlines()]
        self.assertNotIn("Steam Multiblocks", names)
        self.assertEqual(len(order), len(set(order)))
        quests, chapters, references = set(), set(), set()
        for filename, data in self.sources.items():
            if not filename.startswith((root + "Quests/", root + "QuestLines/")) or not filename.endswith(".json"):
                continue
            path = Path(filename)
            row = json.loads(data)
            if path.name == "QuestLine.json":
                kind = "questline"
                uid = token(row, "questLineID")
                self.assertTrue(path.parent.name.endswith("-" + uid))
                self.assertNotIn(uid, chapters)
                chapters.add(uid)
            else:
                uid = token(row)
                self.assertTrue(path.stem.endswith("-" + uid), path)
                if "/QuestLines/" in filename:
                    self.assertIn(path.parent.name[-24:], order)
                    references.add(uid)
                    continue
                kind = "quest"
                self.assertNotIn(uid, quests)
                quests.add(uid)
                references.update(token(item) for item in row["preRequisites:9"].values())
            props = row["properties:10"]["betterquesting:10"]
            # Exact IIS circuit outputs and their early recipe checklists only.
            allowed = None
            if kind == "questline" and row["questLineIDLow:4"] == 8:
                allowed = "IC2:itemPartCircuit"
            elif kind == "quest":
                if row["questIDLow:4"] in (284, 245, 296, 483, 1197):
                    allowed = "IC2:itemPartCircuit"
                elif row["questIDLow:4"] == 236:
                    allowed = "IC2:itemPartCircuitAdv"
            self.check_quest_materials(row, path, allowed)
            expected = {"Soularium Dust": 2379, "Soularium Ingot": 11379,
                        "Redstone Alloy Dust": 2381, "Redstone Alloy Plate": 17381}
            if props["name:8"] in expected:
                stack = row["tasks:9"]["0:10"]["requiredItems:9"]["0:10"]
                self.assertEqual(stack["id:8"], "gregtech:gt.metaitem.01", path)
                self.assertEqual(stack["Damage:2"], expected[props["name:8"]], path)
            for field in ("name", "desc"):
                key = f"betterquesting.{kind}.{uid.rstrip('=')}.{field}"
                self.assertTrue(translations.get(key, "").strip(), key)
                self.assertTrue(props[field + ":8"].strip(), path)
                self.assertFalse(props[field + ":8"].startswith("bq.quest"), path)
                if kind == "quest" and field == "desc":
                    for text in (props["desc:8"], translations[key]):
                        for redundant in (
                            "Take the result from the crafting grid yourself",
                            "Keep one full cell of the type shown in the task",
                            "Заберите результат крафта с верстака сами",
                            "Положите в инвентарь одну полную капсулу, как на значке задания",
                        ):
                            self.assertNotIn(redundant, text, path)

        self.assertEqual(set(order), chapters)
        self.assertGreaterEqual(len(chapters), 34)
        self.assertEqual(names.count("Applied Energistics 2"), 1)
        self.assertGreaterEqual(len(quests), 2067)
        self.assertFalse(references - quests, references - quests)

    def test_ae2fc_storage_progression(self):
        script = self.sources["scripts/AE2Storage.zs"].decode("utf-8-sig")
        lines = set(script.splitlines())
        for i in range(8):
            k = 4**i
            part = f"FluidSComponent{k}K"
            self.assertIn(f"val {part} = <ae2fc:fluid_part:{i}>;", lines)
            self.assertIn(f"recipes.remove({part});", lines)
            self.assertIn(f"recipes.addShapedMirrored({part}, [", lines)
            routes = [s for s in lines if s.startswith(f"Assembler.addRecipe({part},")]
            self.assertEqual(sum(s.endswith("null, 180, 1920);") for s in routes), 1)
            fast = [s for s in routes if s.endswith("mEuropuim * 36, 30, 30720);")]
            self.assertEqual(len(fast), int(i >= 2))
            if i == 2:
                self.assertIn("[RAMchip*32, <ore:dyeBlue>*32, SoCchip]", fast[0])
            elif i > 2:
                chip = "SoCchip" if i == 3 else "ASoCchip"
                self.assertIn(f"FluidSComponent{k//4}K*3, {chip}]", fast[0])
            for prefix, offset in (("", 0), ("multi_", 2)):
                cell = f"<ae2fc:{prefix}fluid_storage{k}>"
                housing = f"<ae2fc:fluid_storage_housing:{offset + int(k >= 256)}>"
                self.assertIn(f"recipes.remove({cell});", lines)
                self.assertIn(f"recipes.addShapeless({cell}, [{part}, {housing}]);", lines)
        self.assertNotRegex(script, r"Assembler\.addRecipe\([^\n]*extracells:")
        self.assertIn("val FluidTank = <ae2fc:certus_quartz_tank>;", lines)
        forestry = self.sources["scripts/Forestry.zs"].decode("utf-8-sig")
        self.assertIn("var bcTank = <ae2fc:certus_quartz_tank>;", forestry)
        self.assertNotIn("<extracells:certustank>", forestry)

    def test_ae2fc_quest_targets(self):
        expected = {100: "ae2fc:fluid_interface", 2117: "ae2fc:part_fluid_interface",
                    190: "ae2fc:certus_quartz_tank"}
        for path, data in self.sources.items():
            if not path.startswith("config/betterquesting/DefaultQuests/Quests/") or not path.endswith(".json"):
                continue
            q = json.loads(data)
            number = q["questIDLow:4"]
            if number in expected:
                item = expected.pop(number)
                self.assertEqual(q["properties:10"]["betterquesting:10"]["icon:10"]["id:8"], item)
                self.assertEqual(q["tasks:9"]["0:10"]["requiredItems:9"]["0:10"]["id:8"], item)
        self.assertFalse(expected)

    def test_ae2_terminal_tools(self):
        script = self.sources["scripts/AE2.zs"].decode("utf-8-sig")
        self.assertIn("var SHammer = <ore:craftingToolSoftMallet>;", script)
        self.assertNotIn("<ore:craftingToolSoftHammer>", script)
        for terminal in ("CraftingTerminal", "InterfaceTerminal", "PatternTerminal"):
            recipe = script.split(f"recipes.addShaped({terminal}, [", 1)[1].split("]);", 1)[0]
            self.assertIn("[Screwdriver, Terminal, SHammer]", recipe)

    def test_ae2_advanced_storage_routes(self):
        script = self.sources["scripts/AE2Storage.zs"].decode("utf-8-sig")
        lines = {line.strip() for line in script.splitlines()}
        self.assertIn("val UAdvStorageHousing = <appliedenergistics2:item.ItemMultiMaterial:61>;", lines)
        self.assertEqual(script.count("recipes.addShapedMirrored(UAdvStorageHousing,"), 2)
        previous = "StorageComponent64K"
        for i, circuit in enumerate(("DataCircuit", "DataControlCircuit", "EFlow", "DataOrb")):
            k = 256 * 4**i
            component = f"StorageComponent{k}K"
            cell = f"<appliedenergistics2:item.ItemAdvancedStorageCell.{k}k>"
            for line in (
                f"val {component} = <appliedenergistics2:item.ItemMultiMaterial:{57+i}>;",
                f"recipes.remove({component});",
                f"recipes.remove({cell});",
                f"recipes.addShapeless({cell}, [{component}, UAdvStorageHousing]);",
                f"recipes.addShapedMirrored({component}, [",
                f"Assembler.addRecipe({component}, [{circuit}*3, {previous}*4, DiamondCircuit], null, 180, 1920);",
                f"Assembler.addRecipe({component}, [{circuit}*3, {previous}*3, ASoCchip], mEuropuim * 36, 30, 30720);",
            ):
                self.assertIn(line, lines)
            previous = component

    def test_ae2_chapter(self):
        root = "config/betterquesting/DefaultQuests/"
        quests, nodes = {}, {}
        for path, data in self.sources.items():
            if not path.endswith(".json") or path.endswith("/QuestLine.json"):
                continue
            if path.startswith(root + "Quests/"):
                row = json.loads(data)
                quests[row["questIDLow:4"]] = row
            elif path.startswith(root + "QuestLines/AdvancedMeNetwork-"):
                row = json.loads(data)
                nodes[row["questIDLow:4"]] = row
        self.assertTrue({81, 822, 988, 1128, 1137, 1796, 2161, 2162, 2163} <= nodes.keys())
        occupied = set()
        titles = set()
        for number, node in nodes.items():
            titles.add(quests[number]["properties:10"]["betterquesting:10"]["name:8"])
            x, y = node["x:3"], node["y:3"]
            for dx in range(node["sizeX:3"]):
                for dy in range(node["sizeY:3"]):
                    point = (x + dx, y + dy)
                    self.assertNotIn(point, occupied, number)
                    occupied.add(point)
        for k in (1, 4, 16, 64, 256, 1024, 4096, 16384):
            for kind in ("Fluid Component", "Fluid Storage Cell", "Crafting Storage"):
                self.assertIn(f"{k}k {kind}", titles)
        for multiplier in (4, 16, 64, 256, 1024, 4096):
            self.assertIn(f"Co-Processing x{multiplier}", titles)
