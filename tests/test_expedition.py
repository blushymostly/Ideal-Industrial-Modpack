import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ExpeditionTest(unittest.TestCase):
    def test_release_quests(self):
        base = ROOT / "config/betterquesting"
        for lang in ("ru_RU", "en_US"):
            text = (base / "resources/iia/lang" / (lang + ".lang")).read_text(encoding="utf8").casefold()
            for marker in ("[план]", "[plan]", "guidenh"):
                self.assertNotIn(marker, text)
        self.assertFalse((ROOT / "dev/quest-plans").exists())

    def test_runtime_matches_shared_mod_overrides(self):
        release = ROOT / "release"
        manifest = json.loads((release / "runtime-293.json").read_bytes())
        runtime = json.loads((release / "runtime.lock.json").read_bytes())
        files = {row["path"]: row for row in runtime["files"]}
        for jar in ("GalaxySpace-1.1.144.4-GTNH.jar", "matter-manipulator-0.1.79-GTNH.jar",
                    "tasknh-0.14.6.jar", "cropsnh-2.0.143.jar", "harvestcraft-1.3.15-GTNH.jar"):
            path = "mods/" + jar
            row, = [r for r in manifest["overrides"] if r["path"] == path]
            self.assertEqual(row["side"], "both")
            self.assertEqual(files[path], {k: v for k, v in row.items() if k != "previous"})

    def test_harvestcraft_crop_translations(self):
        config = ROOT / "config"
        self.assertTrue((config / "harvestcraft.cfg").is_file())
        translations = (config / "txloader/load/harvestcraft/lang/ru_RU.lang").read_text(encoding="utf8")
        for item in ("chilipepper", "coffeebean", "cucumber", "grape", "onion", "strawberry", "tealeaf", "tomato"):
            self.assertIn(f"item.{item}Item.name=", translations)

    def test_moon_route(self):
        config = (ROOT / "config/GalaxySpace/dimensions.conf").read_text()
        self.assertEqual(set(re.findall(r"B:enable(\w+)=true", config)), {"Phobos", "Deimos"})
        script = (ROOT / "scripts/Galacticraft.zs").read_text(encoding="utf-8-sig")
        cones = re.findall(r"recipes.addShaped\(<GalacticraftMars:item.heavyNoseCone>,(.*?)\);", script, re.S)
        self.assertEqual(len(cones), 1)
        self.assertNotIn("iis.marsSurvey", script)
        handlers = (ROOT / "config/NEI/hiddenhandlers.cfg").read_text().splitlines()
        for tier in range(1, 9):
            name = f"galaxyspace.core.nei.rocket.RocketT{tier}RecipeHandler"
            self.assertEqual(name in handlers, tier > 3)

    def test_gtnh_multiblock_chapters(self):
        root = ROOT / "config/betterquesting/DefaultQuests"
        manifest = json.loads((ROOT / "release/multiblocks-293.json").read_bytes())
        groups = []
        for chapter, size in (("MassProcessing", 80), ("MultiblockGoals", 70)):
            folder, = (root / "QuestLines").glob(chapter + "-*")
            entries = [json.loads(p.read_bytes()) for p in folder.glob("*.json") if p.name != "QuestLine.json"]
            ids = {str(row["questIDLow:4"]) for row in entries}
            self.assertEqual(len(entries), size)
            self.assertEqual(len(ids), size)
            self.assertEqual(len({(v["x:3"], v["y:3"]) for v in entries}), size)
            arrays = [v for v in entries if v["questIDLow:4"] in (202, 206)]
            self.assertEqual(len(arrays), 2)
            for array in arrays:
                for other in entries:
                    if array is other:
                        continue
                    self.assertTrue(any(
                        array[axis + ":3"] + array["size" + axis.upper() + ":3"] <= other[axis + ":3"]
                        or other[axis + ":3"] + other["size" + axis.upper() + ":3"] <= array[axis + ":3"]
                        for axis in ("x", "y")
                    ), (chapter, array, other))
            groups.append(ids)
        self.assertEqual(len(groups[0] & groups[1]), 6)
        self.assertEqual(groups[0] | groups[1], set(manifest) | {"1946", "1947", "202", "206"})
        self.assertTrue({"1946", "1947"} <= groups[0])
        self.assertFalse(list(root.glob("*/SteamMultiblocks-*")))
        self.assertNotIn("Steam Multiblocks", (root / "QuestLinesOrder.txt").read_text(encoding="utf8"))
        for lang in (root.parent / "resources/iia/lang").glob("*.lang"):
            text = lang.read_text(encoding="utf8")
            self.assertNotIn(r"\n", text)
            self.assertNotIn("betterquesting.questline.AAAAAAAAAAAAAAAAAAAAIw.", text)
        for file in (root / "Quests").glob("*/NH2*.json"):
            q = json.loads(file.read_bytes())
            row = manifest[str(q["questIDLow:4"])]
            if "Mass Processing" in row["locations"]:
                self.assertIn(row["status"], ("live", "guide"))
                if row["status"] == "live":
                    tasks = list(q["tasks:9"].values())
                    self.assertEqual(tasks[0]["taskID:8"], "bq_standard:retrieval")
                    self.assertFalse(any(t.get("consume:1") for t in tasks))
            if row["status"] in ("disabled", "absent", "check", "recipe"):
                self.assertEqual(q["properties:10"]["betterquesting:10"]["countAsQuest:1"], 0)
                self.assertFalse(q["rewards:9"])
                self.assertEqual(q["tasks:9"]["0:10"]["taskID:8"], "bq_standard:checkbox")

    def test_multiblock_translations_and_iis_requirements(self):
        import base64

        root = ROOT / "config/betterquesting"
        manifest = json.loads((ROOT / "release/multiblocks-293.json").read_bytes())
        localized = {}
        for lang in ("ru_RU", "en_US"):
            rows = (root / f"resources/iia/lang/{lang}.lang").read_text(encoding="utf8").splitlines()
            localized[lang] = dict(line.split("=", 1) for line in rows if "=" in line)
        self.assertEqual({i for i, row in manifest.items() if "iisRequirements" in row},
                         {"2681", "2684", "2726", "2778", "2807", "2809"})
        for number, row in manifest.items():
            token = base64.urlsafe_b64encode(int(number).to_bytes(16, "big")).decode()
            key = "betterquesting.quest." + token.rstrip("=") + "."
            planned = row["status"] not in ("live", "guide")
            for lang, values in localized.items():
                text = values[key + "desc"]
                self.assertTrue(text.strip(), number)
                self.assertEqual(text.count("[note]"), text.count("[/note]"), number)
                if planned:
                    self.assertIn(row["iisBlocker"][lang.split("_")[0]], text)
            self.assertEqual("[План]" in localized["ru_RU"][key + "name"], planned, number)
            if "iisRequirements" not in row:
                continue
            path, = [p for p in (root / "DefaultQuests/Quests").glob("*/*-" + token + ".json")
                     if p.stem.endswith(token)]
            quest = json.loads(path.read_bytes())
            self.assertEqual(quest["properties:10"]["betterquesting:10"]["countAsQuest:1"], 1)
            requirements = row["iisRequirements"]
            groups = [requirements["required"], *requirements["optional"]]
            self.assertEqual(len(quest["tasks:9"]), len(groups))
            for n, items in enumerate(groups):
                task = quest["tasks:9"][f"{n}:10"]
                self.assertEqual(task["taskID:8"], "bq_standard:optional_retrieval" if n else "bq_standard:retrieval")
                self.assertFalse(task["consume:1"] or task["autoConsume:1"])
                self.assertEqual(list(task["requiredItems:9"].values()), items)

    def test_task_ids_are_unique_within_each_quest(self):
        root = ROOT / "config/betterquesting/DefaultQuests/Quests"
        for p in root.glob("*/*.json"):
            tasks = json.loads(p.read_bytes())["tasks:9"].values()
            indices = [task["index:3"] for task in tasks]
            self.assertEqual(len(indices), len(set(indices)), p.name)

    def test_multiblock_ports_are_optional(self):
        import base64

        root = ROOT / "config/betterquesting/DefaultQuests/Quests"
        examples = {
            26: {70: 10, 51: 4, 83: 1, 145: 1, 45: 2, 90: 1},
            114: {71: 1, 81: 1, 51: 1, 61: 1, 41: 2, 90: 1, 91: 1},
            334: {50: 1, 60: 5, 80: 1, 43: 1, 90: 1},
            1653: {50: 1, 60: 1},
            1953: {31040: 1, 31046: 1, 31047: 1, 60: 1},
            2525: {15230: 1, 75: 1, 55: 1, 85: 1, 45: 1, 90: 1},
            2544: {2732: 1, 57: 1, 47: 1},
            2726: {44: 1, 54: 1, 74: 1, 84: 1, 90: 1},
            2778: {32015: 1},
            2809: {54: 2, 64: 2, 74: 1, 84: 1, 90: 1},
            2836: {42: 1, 52: 1, 72: 1, 82: 1, 90: 1},
        }
        for tier in range(1, 6):
            examples[1669 + tier] = {40 + tier: 1, 60 + tier: 1}
        for number, expected in examples.items():
            token = base64.urlsafe_b64encode(number.to_bytes(16, "big")).decode()
            path, = [p for p in root.glob("*/*-" + token + ".json") if p.stem.endswith(token)]
            quest = json.loads(path.read_bytes())
            ports = {}
            self.assertEqual(quest["properties:10"]["betterquesting:10"]["taskLogic:8"], "AND")
            self.assertEqual(quest["tasks:9"]["0:10"]["taskID:8"], "bq_standard:retrieval")
            for key, task in quest["tasks:9"].items():
                if task["taskID:8"] != "bq_standard:optional_retrieval":
                    continue
                self.assertEqual(key, str(task["index:3"]) + ":10")
                self.assertEqual((task["consume:1"], task["autoConsume:1"]), (0, 0))
                for stack in task["requiredItems:9"].values():
                    if stack["id:8"] == "gregtech:gt.blockmachines":
                        self.assertNotIn(stack["Damage:2"], ports)
                        ports[stack["Damage:2"]] = stack["Count:3"]
            self.assertEqual(ports, expected, number)

    def test_expedition_quests(self):
        quests = ROOT / "config/betterquesting/DefaultQuests/Quests"
        expected = {
            "SpaceRocketMoon": ["dreamcraft:SchematicsTier2"],
            "RocketOdpArray": ["GalaxySpace:phobosblocks", "GalaxySpace:deimosblocks",
                          "dreamcraft:SchematicsTier3", "gregtech:gt.blockores3"],
            "MassProcessing": [15539, 15552, 15540, 15566, 15514, 3004],
            "GQualityOfLife": [f"matter-manipulator:itemMatterManipulator{i}" for i in range(4)] + [2731, 2732],
        }
        for retired in ("FactoryExpansion", "MarsMoons", "MatterManipulator"):
            self.assertFalse(list(quests.parent.glob(f"*/{retired}-*")))
        parents = {2500: {633}, 2501: {633}, 2502: {1956, 13}, 2503: {9}, 2504: {634, 635}}
        for chapter, targets in expected.items():
            found = []
            for path in quests.glob(chapter + "-*/IIS25*.json"):
                quest = json.loads(path.read_bytes())
                number = quest["questIDLow:4"]
                if number in parents:
                    self.assertEqual({q["questIDLow:4"] for q in quest["preRequisites:9"].values()}, parents[number])
                task = quest["tasks:9"]["0:10"]
                self.assertEqual(task["consume:1"], 0)
                self.assertEqual(task["ignoreNBT:1"], 1)
                stack = task["requiredItems:9"]["0:10"]
                if number in (2502, 2504):
                    self.assertEqual(stack["Damage:2"], 0)
                    self.assertEqual(stack, quest["properties:10"]["betterquesting:10"]["icon:10"])
                found.append(stack["Damage:2"] if stack["id:8"] == "gregtech:gt.blockmachines" else stack["id:8"])
            self.assertCountEqual(found, targets)
