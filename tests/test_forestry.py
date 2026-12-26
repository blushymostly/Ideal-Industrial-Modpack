import json
import unittest
from graphlib import TopologicalSorter
from test_build_pack import pack


class ForestryTest(unittest.TestCase):
    def test_selection_and_shared_goals(self):
        quests, chapters = {}, {}
        for path, content in pack.tracked_sources().items():
            if "/DefaultQuests/" not in path or not path.endswith(".json"):
                continue
            row = json.loads(content)
            if "/Quests/" in path:
                quests[row["questIDLow:4"]] = row
            elif "/QuestLines/" in path and not path.endswith("QuestLine.json"):
                chapters.setdefault(path.split("/")[-2].split("-")[0], []).append(row)
        new = {i for i in quests if 2202 <= i < 2403}
        graph = {i: {v["questIDLow:4"] for v in quests[i]["preRequisites:9"].values()} for i in new}
        for parents in graph.values():
            self.assertFalse(parents - quests.keys())
        list(TopologicalSorter(graph).static_order())
        for name in ("ForestryandMulti", "HowtoBee", "BeeBreeding", "GMultiblocks", "MassProduction"):
            points = [(v["x:3"], v["y:3"]) for v in chapters[name]]
            for index, (x, y) in enumerate(points):
                self.assertFalse(any(abs(x-u)<24 and abs(y-v)<24 for u,v in points[:index]), name)
        for name in ("GMultiblocks", "MassProduction", "ForestryandMulti"):
            self.assertTrue({2213,2214,2215} <= {v["questIDLow:4"] for v in chapters[name]})
        species = set()
        for i in new:
            task = quests[i]["tasks:9"]["0:10"]
            if "requiredItems:9" not in task:
                continue
            self.assertEqual((task["consume:1"], task["autoConsume:1"]), (0,0))
            if i < 2300:
                continue
            self.assertEqual((task["ignoreNBT:1"], task["partialMatch:1"]), (0,1))
            item = task["requiredItems:9"]["0:10"]
            self.assertEqual(item["id:8"], "Forestry:beePrincessGE")
            gene = item["tag:10"]["Genome:10"]["Chromosomes:9"]["0:10"]
            self.assertEqual(gene["UID0:8"], gene["UID1:8"])
            species.add(gene["UID0:8"])
        self.assertEqual(len(species), 93)

    def test_breeding_descriptions(self):
        files = pack.tracked_sources()
        lang = files["config/betterquesting/resources/iia/lang/ru_RU.lang"].decode("utf8")
        translations = dict(row.split("=", 1) for row in lang.splitlines() if "=" in row)
        count = 0
        for path, content in files.items():
            if "/Quests/BeeBreeding-" not in path or not path.endswith(".json"):
                continue
            token = path.rsplit("-", 1)[1].split(".")[0].rstrip("=")
            ru = translations[f"betterquesting.quest.{token}.desc"]
            en = json.loads(content)["properties:10"]["betterquesting:10"]["desc:8"]
            self.assertIn("%n", ru)
            self.assertNotIn("%", ru.replace("%%", "").replace("%n", ""))
            self.assertIn("\n", en)
            for text in (ru, en):
                self.assertNotIn(r"\n", text)
                self.assertNotRegex(text, r"@\d+|(?:Forestry|GT) [№#]|[—–] [—–]")
            if "IIS2328-" in path:
                self.assertIn("маточное молочко 15%%", ru)
                self.assertIn("royal jelly 15%", en)
            count += 1
        self.assertEqual(count, 97)
