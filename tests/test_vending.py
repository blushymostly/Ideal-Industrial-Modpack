import base64
import collections
import json
from pathlib import Path
import struct
import unittest

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "config/betterquesting/DefaultQuests"
CREDIT = "gregtech:gt.metaitem.01"


def key(obj, prefix="questID"):
    return obj[prefix+"High:4"], obj[prefix+"Low:4"]


class VendingTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.quests = {}
        for file in (BOOK / "Quests").rglob("*.json"):
            obj = json.loads(file.read_bytes())
            if key(obj) in cls.quests:
                raise ValueError(f"Duplicate quest in {file}")
            cls.quests[key(obj)] = obj
        db = json.loads((ROOT / "config/vendingmachine/tradeDatabase.json").read_bytes())
        cls.groups = db["tradeGroups:9"]

    def test_purchase_gates(self):
        self.assertEqual(len(self.groups), 74)
        self.assertEqual(len({key(g["id:10"], "tradeGroupID") for g in self.groups}), len(self.groups))
        types = {"Smith", "Technician", "Survivor", "Bees", "Space", "Forestry", "Farmer", "Chemist"}
        coins = {"dreamcraft:Coin" + name + suffix: (name.lower(), 10**tier)
                 for name in types for tier, suffix in enumerate(("", "I", "II", "III", "IV"))}
        paid = collections.defaultdict(collections.Counter)
        for quest_id, quest in self.quests.items():
            for reward in quest["rewards:9"].values():
                for v in reward.get("rewards:9", {}).values():
                    self.assertFalse(v["id:8"] == CREDIT and 32000 <= v["Damage:2"] <= 32007)
                    if v["id:8"].startswith("dreamcraft:Coin"):
                        currency, value = coins[v["id:8"]]
                        self.assertEqual(v["Damage:2"], 0)
                        self.assertTrue(1 <= v["Count:3"] <= 64)
                        paid[quest_id][currency] += value * v["Count:3"]
        imported = {key(json.loads(file.read_bytes()))
                    for file in (BOOK / "Quests").glob("*/NH2*.json")}
        self.assertEqual(len(set(paid) - imported), 1699)
        self.assertEqual(len(set(paid) & imported), 36)
        for quest_id in set(paid) & imported:
            self.assertEqual(set(paid[quest_id]), {"technician"})
        prices = set()
        for g in self.groups:
            self.assertTrue(g["requirements:9"])
            for req in g["requirements:9"]:
                self.assertEqual(req["name:8"], "betterquesting")
                self.assertIn(key(req["quest:10"]), self.quests)
            self.assertGreater(g["cooldown:3"], 0)
            self.assertEqual(g["maxTrades:3"], -1)
            trade, = g["trades:9"]
            cost, = trade["fromCurrency:9"]
            self.assertNotIn("fromItems:9", trade)
            currency = cost["type:8"]
            prices.add(currency)
            self.assertGreater(cost["value:3"], 0)
            gates = [key(r["quest:10"]) for r in g["requirements:9"]]
            self.assertGreaterEqual(max(paid[q][currency] for q in gates), cost["value:3"], gates)
            self.assertTrue(trade["toItems:9"])
            for out in trade["toItems:9"]:
                self.assertGreater(out["Count:3"], 0)
                self.assertFalse(out["id:8"] == CREDIT and 32000 <= out["Damage:2"] <= 32007)
                self.assertNotIn(out["id:8"], coins)
        self.assertEqual(prices, {name.lower() for name in types})

    def test_no_duplicate_credit_shop(self):
        for q in self.quests.values():
            if q["properties:10"]["betterquesting:10"]["repeatTime:3"] < 0:
                continue
            for task in q["tasks:9"].values():
                for v in task.get("requiredItems:9", {}).values():
                    self.assertFalse(v["id:8"] == CREDIT and 32000 <= v["Damage:2"] <= 32007)

    def test_rewards_chapter(self):
        ru = (BOOK.parent / "resources/iia/lang/ru_RU.lang").read_text(encoding="utf-8-sig")
        nodes = collections.Counter()
        for f in (BOOK / "QuestLines").glob("RewardsList-*/*.json"):
            if f.name == "QuestLine.json":
                continue
            node = json.loads(f.read_bytes())
            self.assertIn(key(node), self.quests)
            nodes[key(node)] += 1
        for i in range(2410, 2417):
            self.assertEqual(nodes[0, i], 1)
            q = self.quests[0, i]
            self.assertEqual(q["properties:10"]["betterquesting:10"]["repeatTime:3"], -1)
            self.assertTrue(q["preRequisites:9"])
            for cond in q["preRequisites:9"].values():
                self.assertIn(key(cond), self.quests)
            token = base64.urlsafe_b64encode(struct.pack(">qq", 0, i)).decode().rstrip("=")
            for field in ("name", "desc"):
                self.assertEqual(ru.count(f"betterquesting.quest.{token}.{field}="), 1)

    def test_stone_button_crafting(self):
        script = (ROOT / "scripts/Vanilla.zs").read_text(encoding="utf-8")
        recipes = [line.strip() for line in script.splitlines() if "<minecraft:stone_button>" in line]
        self.assertEqual(recipes, [
            "recipes.remove(<minecraft:stone_button> * 2);",
            "recipes.remove(<minecraft:stone_button>);",
            "recipes.addShapeless(<minecraft:stone_button>, [<minecraft:stone>]);",
        ])

    def test_controller_is_available_in_steam_age(self):
        quest = self.quests[0, 2414]
        self.assertEqual([key(p) for p in quest["preRequisites:9"].values()], [(0, 1093)])
        script = (ROOT / "scripts/IISVending.zs").read_text(encoding="utf-8")
        self.assertIn("val button = <ore:iisVendingButton>;", script)
        self.assertNotIn("<UndergroundBiomes:button:*>", script)
        expected = {"minecraft:stone_button"}
        expected.update(f"UndergroundBiomes:button:{i}" for i in range(56))
        families = ("igneousStone", "igneousCobblestone", "igneousStoneBrick",
                    "metamorphicStone", "metamorphicCobblestone", "metamorphicStoneBrick",
                    "sedimentaryStone")
        for family in families:
            for i in range(8):
                prefix = f"UndergroundBiomes:button.tile.{family}"
                expected.update((f"{prefix}{i}:{i}", f"{prefix}{i}:0", f"{prefix}0:{i}"))
        self.assertCountEqual(
            [line for line in script.splitlines() if line.startswith("button.add(")],
            [f"button.add(<{item}>);" for item in expected],
        )
        self.assertIn("val iron = <ore:plateIron>;", script)
        self.assertIn("val bronze = <ore:plateBronze>;", script)
        grid = script.split("recipes.addShaped(casing, [", 1)[1].split("recipes.addShaped(uplink,", 1)[0]
        self.assertEqual(grid.count("[iron, bronze, iron]"), 2)
        self.assertIn("[bronze, glass, bronze]", grid)
        self.assertIn("[button, <ore:craftingToolWrench>, button]", grid)
        self.assertIn("[iron, casing, iron]", grid)
        self.assertIn("[null, <minecraft:hopper>, null]", grid)
        self.assertNotRegex(grid, r"gregtech:|circuit|conveyor|driver|screw")

    def test_release_runtime(self):
        lock = json.loads((ROOT / "release/runtime.lock.json").read_bytes())
        source = json.loads((ROOT / "release/runtime-source.json").read_bytes())
        gt, = [v for v in lock["files"] if v["path"].startswith("mods/gregtech-")]
        self.assertEqual(gt["path"], "mods/gregtech-" + source["gregtech_tag"] + ".jar")
        self.assertGreaterEqual(int(source["gregtech_tag"].split("iis.")[-1]), 42)
        extras = json.loads((ROOT / "release/extra-mods.json").read_bytes())
        for name in ("vendingmachine", "backpack", "adventurebackpack"):
            mod, = [m for m in extras if m["path"].startswith("mods/" + name + "-")]
            self.assertEqual(mod["side"], "both")
