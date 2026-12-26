import json
import unittest
from graphlib import TopologicalSorter

from test_build_pack import pack


class MassProductionTest(unittest.TestCase):
    def test_chapter_and_shared_controllers(self):
        root = "config/betterquesting/DefaultQuests/"
        quests, lines = {}, {}
        for path, data in pack.tracked_sources().items():
            if not path.startswith(root) or not path.endswith(".json"):
                continue
            row = json.loads(data)
            if "/Quests/" in path:
                quests[row["questIDLow:4"]] = row
            elif "/QuestLines/" in path and not path.endswith("/QuestLine.json"):
                name = path.split("/")[-2].split("-")[0]
                lines.setdefault(name, []).append(row)

        graph = {i: {p["questIDLow:4"] for p in q["preRequisites:9"].values()}
                 for i, q in quests.items()}
        new = set(range(2191, 2202))
        for i in new:
            self.assertFalse(graph[i] - quests.keys(), i)
        for i in quests.keys() - new:
            self.assertFalse(graph[i] & new, i)
        list(TopologicalSorter({i: graph[i] & new for i in new}).static_order())

        for chapter in ("MassProduction", "GMultiblocks"):
            points = [(r["x:3"], r["y:3"]) for r in lines[chapter]]
            self.assertEqual(len(points), len(set(points)))
        self.assertEqual({r["questIDLow:4"] for r in lines["MassProduction"]}, new | {2213, 2214, 2215})
        shared = {2192: 12020, 2193: 32025, 2194: 15542, 2195: 15550,
                  2197: 15553, 2199: 15511, 2200: 686, 2201: 15549}
        self.assertEqual({r["questIDLow:4"] for r in lines["GMultiblocks"]} & new, set(shared))
        for i in new - {2191}:
            task = quests[i]["tasks:9"]["0:10"]
            self.assertEqual(task["taskID:8"], "bq_standard:retrieval")
            self.assertEqual((task["consume:1"], task["autoConsume:1"]), (0, 0))
            item = task["requiredItems:9"]["0:10"]
            if i in shared:
                self.assertEqual((item["id:8"], item["Damage:2"]), ("gregtech:gt.blockmachines", shared[i]))
            else:
                expected = {2196: ("gregtech:gt.blockcasings12", 14), 2198: ("gregtech:gt.blockcasings11", 0)}
                self.assertEqual((item["id:8"], item["Damage:2"]), expected[i])
