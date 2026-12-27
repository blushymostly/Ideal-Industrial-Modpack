import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = (ROOT / "scripts/Backpacks.zs").read_text(encoding="utf-8")


class BackpackRecipes(unittest.TestCase):
    def test_sizes_and_colors(self):
        config = (ROOT / "config/Backpack.cfg").read_text(encoding="utf-8")
        # Custom upgrades replace both the native crafting shortcuts and the
        # native eight-leather upgrade, which skips the machine requirements.
        for flag in ("disableBackpacks=false", "disableBigBackpacks=true", "bigByUpgradeOnly=true"):
            self.assertIn("B:" + flag, config)
        colors = ["null"] + [
            "<ore:dye" + color + ">" for color in
            "Black Red Green Brown Blue Purple Cyan LightGray Gray Pink Lime Yellow LightBlue Magenta Orange White".split()
        ]
        rows = re.findall(r"^sizes\(<Backpack:backpack:(\d+)>, <Backpack:backpack:(\d+)>, <Backpack:backpack:(\d+)>, (.*?)\);", SCRIPT, re.M)
        self.assertEqual(rows, [(str(i), str(i+100), str(i+200), color) for i, color in enumerate(colors)])
        self.assertIn('small.marked("bag")', SCRIPT)
        self.assertIn('medium.marked("bag")', SCRIPT)
        self.assertIn("result.withTag(inputs.bag.tag)", SCRIPT)
        self.assertNotRegex(SCRIPT, r"recipes\.addShaped\(<Backpack:backpack:[12]\d\d>")
        for line in SCRIPT.splitlines():
            if line.startswith("Assembler.addRecipe"):
                self.assertNotIn(".marked", line)
                self.assertNotIn("<Backpack:backpack:", line)

    def test_adventure_types(self):
        rows = re.findall(r"^variant\(<adventurebackpack:adventureBackpack:(\d+)>, (.*?), (.*?)\); // (\w+)", SCRIPT, re.M)
        self.assertCountEqual([int(row[0]) for row in rows], range(1, 77))
        self.assertEqual(len({(tier, ingredient) for _, tier, ingredient, _ in rows}), 76)
        self.assertEqual(len({name for *_, name in rows}), 76)
        self.assertIn('adventureBackpack:0>.marked("bag")', SCRIPT)
        self.assertIn('old.wearableData.update({type: result.damage as byte})', SCRIPT)
        self.assertIn('result.tag.update(inputs.bag.tag)', SCRIPT)
        self.assertLess(SCRIPT.index("recipes.removeShaped(<adventurebackpack:adventureBackpack:*>"),
                        SCRIPT.index("recipes.addShaped(standard.withTag"))
