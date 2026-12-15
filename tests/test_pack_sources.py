import base64
import json
from pathlib import Path
import unittest

from test_build_pack import pack


def token(row, prefix="questID"):
    raw = b"".join(row[f"{prefix}{part}:4"].to_bytes(8, "big", signed=True)
                   for part in ("High", "Low"))
    return base64.urlsafe_b64encode(raw).decode()


class PackSourcesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = pack.tracked_sources()

    def test_release_settings(self):
        for path, values in {
            "forestry/common.cfg": ["B:copper=false", "B:tin=false", "B:apatite=false"],
            "GregTech/GregTech.cfg": ["B:craftingUnification=true", "B:inventoryUnification=true"],
            "GregTech/WorldGeneration.cfg": ["B:disableVanillaOres=true"],
            "hodgepodge.cfg": ["B:fixInstantMineGhostBlocks=true", "B:disableExtremeHillsEmeraldOre=true"],
            "etfuturum/world.cfg": ["I:copperClusterSize=0", "B:enableExtraMesaGold=false"],
            "NEI/hiddenitems.cfg": ["Forestry:ingotCopper", "Forestry:ingotTin", "Forestry:resources 0-2",
                                    "Forestry:woodPulp", "GalacticraftCore:item.meteoricIronIngot 0"],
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

    def check_quest_materials(self, value, path):
        if isinstance(value, list):
            for entry in value:
                self.check_quest_materials(entry, path)
        if not isinstance(value, dict):
            return
        if "Count:3" in value and "id:8" in value:
            item = value["id:8"]
            self.assertNotIn(item, {
                "Railcraft:firestone.raw", "Forestry:woodPulp", "Forestry:ingotCopper", "Forestry:ingotTin",
                "IC2:itemCasing", "IC2:itemPartCircuit", "IC2:itemPartCircuitAdv",
                "minecraft:diamond_ore", "minecraft:iron_ore",
            }, path)
            self.assertNotIn((item, value.get("Damage:2", 0)), {
                ("IC2:itemDust2", 3), ("IC2:itemIngot", 0), ("IC2:itemIngot", 1),
                ("GalacticraftCore:item.meteoricIronIngot", 0),
            }, path)
            if item.startswith("gregtech:"):
                self.assertNotRegex(value.get("OreDict:8", ""),
                                    r"^(dust|ingot|plate|pulp|ore[A-Z]|nugget|stick|rotor|gearGt|bolt|crushed|foil|screw)", path)
        for entry in value.values():
            self.check_quest_materials(entry, path)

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
        self.assertEqual(names.index("Steam Multiblocks"), names.index("Steam & Steel") + 1)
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
            self.check_quest_materials(row, path)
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

        self.assertEqual(set(order), chapters)
        self.assertGreaterEqual(len(chapters), 36)
        self.assertGreaterEqual(len(quests), 1953)
        self.assertFalse(references - quests, references - quests)
