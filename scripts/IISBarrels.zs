// Et Futurum, GTNH screw and plate layout with the IIS chest progression.
// Eight ingots per metal tier also keep conversion to recyclable chests balanced.
import minetweaker.item.IIngredient;
import minetweaker.item.IItemStack;

recipes.remove(<etfuturum:barrel_upgrade:*>);

function fitBarrel(output as IItemStack, base as IIngredient, screw as IIngredient, plate as IIngredient, side as IIngredient) {
    recipes.addShaped(output, [
        [screw, plate, screw],
        [side, base, side],
        [<ore:craftingToolHardHammer>, plate, <ore:craftingToolScrewdriver>]]);
}

function barrelTier(output as IItemStack, base as IItemStack, upgrade as IItemStack, core as IIngredient,
                    screw as IIngredient, plate as IIngredient, side as IIngredient) {
    recipes.remove(output);
    fitBarrel(output, base, screw, plate, side);
    fitBarrel(upgrade, core, screw, plate, side);
}

barrelTier(<etfuturum:iron_barrel>, <etfuturum:barrel>, <etfuturum:barrel_upgrade:0>, <ore:plateWood>,
    <ore:screwIron>, <ore:plateDoubleIron>, <ore:plateDoubleIron>);
barrelTier(<etfuturum:copper_barrel>, <etfuturum:barrel>, <etfuturum:barrel_upgrade:1>, <ore:plateWood>,
    <ore:screwCopper>, <ore:plateDoubleCopper>, <ore:plateDoubleCopper>);
barrelTier(<etfuturum:gold_barrel>, <etfuturum:iron_barrel>, <etfuturum:barrel_upgrade:2>, <ore:plateIron>,
    <ore:screwGold>, <ore:plateDoubleGold>, <ore:plateDoubleGold>);
barrelTier(<etfuturum:diamond_barrel>, <etfuturum:gold_barrel>, <etfuturum:barrel_upgrade:3>, <ore:plateGold>,
    <ore:screwDiamond>, <ore:plateDiamond>, <minecraft:glass_pane>);
barrelTier(<etfuturum:obsidian_barrel>, <etfuturum:diamond_barrel>, <etfuturum:barrel_upgrade:5>, <ore:plateDiamond>,
    <ore:screwDiamond>, <ore:plateObsidian>, <ore:plateObsidian>);
barrelTier(<etfuturum:netherite_barrel>, <etfuturum:obsidian_barrel>, <etfuturum:barrel_upgrade:6>, <ore:plateObsidian>,
    <ore:screwObsidian>, <ore:plateNetherite>, <ore:plateObsidian>);
barrelTier(<etfuturum:darksteel_barrel>, <etfuturum:obsidian_barrel>, <etfuturum:barrel_upgrade:7>, <ore:plateObsidian>,
    <ore:screwDarkSteel>, <ore:plateDarkSteel>, <ore:plateDarkSteel>);
barrelTier(<etfuturum:silver_barrel>, <etfuturum:copper_barrel>, <etfuturum:barrel_upgrade:9>, <ore:plateCopper>,
    <ore:screwSilver>, <ore:plateDoubleSilver>, <ore:plateDoubleSilver>);

// There is no separate steel upgrade item in this version of Et Futurum.
recipes.remove(<etfuturum:steel_barrel>);
fitBarrel(<etfuturum:steel_barrel>, <etfuturum:copper_barrel>, <ore:screwSteel>, <ore:plateDoubleSteel>, <ore:plateDoubleSteel>);
fitBarrel(<etfuturum:iron_barrel>, <etfuturum:copper_barrel>, <ore:screwIron>, <ore:plateDoubleIron>, <ore:plateDoubleIron>);
fitBarrel(<etfuturum:barrel_upgrade:8>, <ore:plateCopper>, <ore:screwIron>, <ore:plateDoubleIron>, <ore:plateDoubleIron>);
fitBarrel(<etfuturum:gold_barrel>, <etfuturum:steel_barrel>, <ore:screwGold>, <ore:plateDoubleGold>, <ore:plateDoubleGold>);
fitBarrel(<etfuturum:barrel_upgrade:4>, <ore:plateSteel>, <ore:screwGold>, <ore:plateDoubleGold>, <ore:plateDoubleGold>);
fitBarrel(<etfuturum:gold_barrel>, <etfuturum:silver_barrel>, <ore:screwGold>, <ore:plateDoubleGold>, <ore:plateDoubleGold>);
fitBarrel(<etfuturum:barrel_upgrade:10>, <ore:plateSilver>, <ore:screwGold>, <ore:plateDoubleGold>, <ore:plateDoubleGold>);
