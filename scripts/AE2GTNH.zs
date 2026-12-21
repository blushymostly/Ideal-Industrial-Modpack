// IIS 1.19.14 | GTNH 2.9.0, GTNewHorizonsCoreMod 2.9.99.
import mods.gregtech.Assembler;


// ScriptAppliedEnergistics2.
recipes.addShaped(<appliedenergistics2:tile.BlockWirelessConnector>, [
    [<appliedenergistics2:item.ItemMultiMaterial:12>, <ore:plateTitanium>, <appliedenergistics2:item.ItemMultiMaterial:12>],
    [<appliedenergistics2:item.ItemMultiMaterial:24>, <appliedenergistics2:item.ItemMultiMaterial:41>, <appliedenergistics2:item.ItemMultiMaterial:24>],
    [<appliedenergistics2:item.ItemMultiMaterial:12>, <ore:plateTitanium>, <appliedenergistics2:item.ItemMultiMaterial:12>]
]);
recipes.addShaped(<appliedenergistics2:item.ToolWirelessKit>, [
    [<appliedenergistics2:item.ItemMultiMaterial:41>, <ore:plateTitanium>, <appliedenergistics2:item.ItemMultiMaterial:41>],
    [<appliedenergistics2:item.ItemMultiMaterial:24>, <appliedenergistics2:item.ItemMultiPart:180>, <appliedenergistics2:item.ItemMultiMaterial:24>],
    [<appliedenergistics2:item.ItemMultiMaterial:12>, <appliedenergistics2:item.ItemMultiPart:16>, <appliedenergistics2:item.ItemMultiMaterial:12>]
]);
recipes.addShaped(<appliedenergistics2:item.ToolNetworkVisualiser>, [
    [<appliedenergistics2:item.ItemMultiMaterial:12>, <appliedenergistics2:item.ToolNetworkTool>, <appliedenergistics2:item.ItemMultiMaterial:12>],
    [<ore:screwTitanium>, <appliedenergistics2:item.ItemMultiMaterial:41>, <ore:screwTitanium>],
    [<ore:craftingToolScrewdriver>, <appliedenergistics2:item.ItemMultiMaterial:24>, <ore:craftingToolWrench>]
]);
Assembler.addRecipe(<appliedenergistics2:tile.BlockWirelessHub>, [<appliedenergistics2:tile.BlockWirelessConnector> * 8, <gregtech:gt.metaitem.01:32685>], null, 200, 7680);
Assembler.addRecipe(<appliedenergistics2:item.ItemMultiPart:281>, [<gregtech:gt.metaitem.01:32704>, <appliedenergistics2:item.ItemMultiPart:280>], null, 300, 120);
Assembler.addRecipe(<appliedenergistics2:item.ItemMultiPart:473>, [<ae2fc:part_fluid_interface>, <appliedenergistics2:item.ItemMultiPart:220>, <ae2fc:part_fluid_storage_bus>, <appliedenergistics2:tile.BlockAdvancedCraftingUnit:1>], null, 100, 491520);

// GTNH AssemblerRecipes: ME buses, hatch and crafting pattern providers.
Assembler.addRecipe(<gregtech:gt.blockmachines:2718>, [<gregtech:gt.blockmachines:74>, <appliedenergistics2:tile.BlockInterface>, <appliedenergistics2:item.ItemMultiMaterial:30> * 4, <gregtech:gt.integrated_circuit:1> * 0], null, 300, 480);
Assembler.addRecipe(<gregtech:gt.blockmachines:2710>, [<gregtech:gt.blockmachines:84>, <appliedenergistics2:tile.BlockInterface>, <appliedenergistics2:item.ItemMultiMaterial:30> * 4, <gregtech:gt.integrated_circuit:1> * 0], null, 300, 480);
Assembler.addRecipe(<gregtech:gt.blockmachines:2713>, [<gregtech:gt.blockmachines:64>, <ae2fc:fluid_interface>, <appliedenergistics2:item.ItemMultiMaterial:30> * 4, <gregtech:gt.integrated_circuit:1> * 0], null, 300, 480);
Assembler.addRecipe(<gregtech:gt.blockmachines:2719>, [<gregtech:gt.blockmachines:75>, <appliedenergistics2:tile.BlockInterface>, <appliedenergistics2:item.ItemMultiMaterial:54> * 3, <gregtech:gt.integrated_circuit:4> * 0], null, 20, 7680);
Assembler.addRecipe(<gregtech:gt.blockmachines:2720>, [<gregtech:gt.blockmachines:76>, <appliedenergistics2:tile.BlockInterface>, <appliedenergistics2:item.ItemMultiMaterial:54> * 6, <gregtech:gt.integrated_circuit:4> * 0], null, 20, 30720);
Assembler.addRecipe(<gregtech:gt.blockmachines:2721>, [<gregtech:gt.blockmachines:77>, <appliedenergistics2:tile.BlockInterface>, <appliedenergistics2:item.ItemMultiMaterial:54> * 9, <gregtech:gt.integrated_circuit:4> * 0], null, 20, 122880);
Assembler.addRecipe(<gregtech:gt.blockmachines:2722>, [<gregtech:gt.blockmachines:78>, <appliedenergistics2:tile.BlockInterface>, <appliedenergistics2:item.ItemMultiMaterial:54> * 12, <gregtech:gt.integrated_circuit:4> * 0], null, 20, 491520);
// IIS MAX provider. Keep the same energy cost over four UV cycles.
Assembler.addRecipe(<gregtech:gt.blockmachines:2723>, [<gregtech:gt.blockmachines:79>, <appliedenergistics2:tile.BlockInterface>, <appliedenergistics2:item.ItemMultiMaterial:54> * 15, <gregtech:gt.integrated_circuit:4> * 0], null, 80, 491520);

// GTNH stocking and crafting inputs. IIS uses powered assembly with solder in place of GTNH research and space-only fluids.
Assembler.addRecipe(<gregtech:gt.blockmachines:2711>, [<gregtech:gt.blockmachines:76>, <appliedenergistics2:tile.BlockInterface>, <gregtech:gt.metaitem.01:32634>, <appliedenergistics2:item.ItemMultiMaterial:30> * 4, <gregtech:gt.blockmachines:2718>], <liquid:molten.solderingalloy> * 288, 300, 30720);
Assembler.addRecipe(<gregtech:gt.blockmachines:2715>, [<gregtech:gt.blockmachines:2718>, <appliedenergistics2:item.ItemMultiMaterial:59>, <appliedenergistics2:tile.BlockController>, <appliedenergistics2:item.ItemMultiPart:440>, <appliedenergistics2:item.ItemMultiMaterial:54> * 3], <liquid:molten.solderingalloy> * 1152, 600, 30720);
Assembler.addRecipe(<gregtech:gt.blockmachines:2717>, [<gregtech:gt.blockmachines:58> * 4, <ae2fc:fluid_interface>, <gregtech:gt.metaitem.03:32072>, <gregtech:gt.metaitem.01:32617>, <ae2fc:fluid_part:6> * 4, <appliedenergistics2:item.ItemMultiMaterial:56>], null, 300, 491520);
Assembler.addRecipe(<gregtech:gt.blockmachines:2712>, [<gregtech:gt.blockmachines:2717> * 4, <ae2fc:fluid_interface>, <gregtech:gt.metaitem.03:32072> * 4, <gregtech:gt.metaitem.01:32617> * 4, <ae2fc:fluid_part:7> * 4, <appliedenergistics2:item.ItemMultiMaterial:56> * 4], <liquid:molten.solderingalloy> * 2304, 600, 491520);
Assembler.addRecipe(<gregtech:gt.blockmachines:2714>, [<gregtech:gt.blockmachines:2715>, <gregtech:gt.blockmachines:2717>, <appliedenergistics2:item.ItemMultiMaterial:60> * 8, <ae2fc:fluid_part:7> * 8, <appliedenergistics2:tile.BlockController>, <ae2fc:part_fluid_interface>], <liquid:molten.solderingalloy> * 2304, 600, 491520);
Assembler.addRecipe(<gregtech:gt.blockmachines:2716>, [<gregtech:gt.blockmachines:2714>, <appliedenergistics2:tile.BlockAdvancedCraftingUnit>, <appliedenergistics2:item.ItemMultiMaterial:60> * 8, <ae2fc:fluid_part:7> * 8, <appliedenergistics2:tile.BlockWirelessConnector> * 2, <gregtech:gt.metaitem.01:32697>], <liquid:molten.solderingalloy> * 2304, 600, 491520);
Assembler.addRecipe(<ae2fc:super_stock_replenisher>, [<gregtech:gt.blockmachines:2718>, <gregtech:gt.blockmachines:2717>, <appliedenergistics2:tile.BlockController>, <appliedenergistics2:tile.BlockChest>, <appliedenergistics2:item.ItemMultiMaterial:27> * 4, <appliedenergistics2:item.ItemMultiMaterial:56> * 4], <liquid:molten.solderingalloy> * 1152, 600, 491520);

// GTNH ScriptAE2FC: fluid planes, MV assembler program 2.
val quartzGlass = <appliedenergistics2:tile.BlockQuartzGlass>;
val lapisScrew = <ore:screwLapis>;

recipes.addShaped(<ae2fc:part_fluid_formation_plane>, [
    [<ore:craftingToolScrewdriver>, <ae2fc:part_fluid_export>, <ore:craftingToolHardHammer>],
    [lapisScrew, <appliedenergistics2:item.ItemMultiMaterial:43>, lapisScrew],
    [quartzGlass, quartzGlass, quartzGlass]
]);
Assembler.addRecipe(<ae2fc:part_fluid_formation_plane>, [
    quartzGlass * 3, lapisScrew * 2, <appliedenergistics2:item.ItemMultiMaterial:43>,
    <ae2fc:part_fluid_export>, <gregtech:gt.integrated_circuit:2> * 0
], null, 200, 120);

recipes.addShaped(<ae2fc:part_fluid_annihilation_plane>, [
    [<ore:craftingToolScrewdriver>, <ae2fc:part_fluid_import>, <ore:craftingToolHardHammer>],
    [lapisScrew, <appliedenergistics2:item.ItemMultiMaterial:44>, lapisScrew],
    [quartzGlass, quartzGlass, quartzGlass]
]);
Assembler.addRecipe(<ae2fc:part_fluid_annihilation_plane>, [
    quartzGlass * 3, lapisScrew * 2, <appliedenergistics2:item.ItemMultiMaterial:44>,
    <ae2fc:part_fluid_import>, <gregtech:gt.integrated_circuit:2> * 0
], null, 200, 120);
