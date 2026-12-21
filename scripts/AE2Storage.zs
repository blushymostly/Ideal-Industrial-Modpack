// --- Importing Stuff ---

import mods.gregtech.AlloySmelter;
import mods.gregtech.Assembler;

// --- Variables ---

val StorageComponent64K = <appliedenergistics2:item.ItemMultiMaterial:38>;
val StorageComponent256K = <appliedenergistics2:item.ItemMultiMaterial:57>;
val StorageComponent1024K = <appliedenergistics2:item.ItemMultiMaterial:58>;
val StorageComponent4096K = <appliedenergistics2:item.ItemMultiMaterial:59>;
val StorageComponent16384K = <appliedenergistics2:item.ItemMultiMaterial:60>;

val FluidTank = <ae2fc:certus_quartz_tank>;
val FluidSComponent1K = <ae2fc:fluid_part:0>;
val FluidSComponent4K = <ae2fc:fluid_part:1>;
val FluidSComponent16K = <ae2fc:fluid_part:2>;
val FluidSComponent64K = <ae2fc:fluid_part:3>;
val FluidSComponent256K = <ae2fc:fluid_part:4>;
val FluidSComponent1024K = <ae2fc:fluid_part:5>;
val FluidSComponent4096K = <ae2fc:fluid_part:6>;
val FluidSComponent16384K = <ae2fc:fluid_part:7>;

val UStorageHousing = <appliedenergistics2:item.ItemMultiMaterial:39>;
val UAdvStorageHousing = <appliedenergistics2:item.ItemMultiMaterial:61>;
val UFluidStorageHousing = <ae2fc:fluid_storage_housing:0>;

val DiamondCircuit = <appliedenergistics2:item.ItemMultiMaterial:24>;
val BasicCircuit = <ore:circuitBasic>;
val GoodCircuit = <ore:circuitGood>;
val AdvCircuit = <ore:circuitAdvanced>;
val DataCircuit = <ore:circuitData>;
val DataControlCircuit = <ore:circuitElite>;
val EFlow = <ore:circuitMaster>;
val DataOrb = <ore:circuitUltimate>;
var SoCchip = <gregtech:gt.metaitem.03:32047>;
var ASoCchip = <gregtech:gt.metaitem.03:32049>;

val CertusScrew = <ore:screwCertusQuartz>;
val NQuartzScrew = <ore:screwNetherQuartz>;
val CertusPlate = <gregtech:gt.metaitem.01:17516>;
val AlPlate = <ore:plateAluminium>;
val StainlessPlate = <ore:plateStainlessSteel>;
val ChromePlate = <ore:plateChrome>;
val TSteelPlate = <ore:plateTungstenSteel>;
val GlassPane = <gregtech:gt.metaitem.01:17890>;

val Screwdriver = <ore:craftingToolScrewdriver>;
val HHammer = <ore:craftingToolHardHammer>;

var mEuropuim = <liquid:molten.europium>;

val MEChest			= <appliedenergistics2:tile.BlockChest>;
val DEnergyCell			= <appliedenergistics2:tile.BlockDenseEnergyCell>;
val gtIntCircuit06		= <gregtech:gt.integrated_circuit:6>;

// --- Removing Recipes ---

// ||||| Cells |||||

// --- Storage Cell Component - 256K
recipes.remove(StorageComponent256K);
recipes.remove(<appliedenergistics2:item.ItemAdvancedStorageCell.256k>);

// --- Storage Cell Component - 1024K
recipes.remove(StorageComponent1024K);
recipes.remove(<appliedenergistics2:item.ItemAdvancedStorageCell.1024k>);

// --- Storage Cell Component - 4096K
recipes.remove(StorageComponent4096K);
recipes.remove(<appliedenergistics2:item.ItemAdvancedStorageCell.4096k>);

// --- Storage Cell Component - 16384K
recipes.remove(StorageComponent16384K);
recipes.remove(<appliedenergistics2:item.ItemAdvancedStorageCell.16384k>);

// --- Universal Advanced Storage Housing
recipes.remove(UAdvStorageHousing);

// --- Fluid Storage Cell Component - 1K
recipes.remove(FluidSComponent1K);

// --- Fluid Storage Cell Component - 4K
recipes.remove(FluidSComponent4K);

// --- Fluid Storage Cell Component - 16K
recipes.remove(FluidSComponent16K);

// --- Fluid Storage Cell Component - 64K
recipes.remove(FluidSComponent64K);

// --- Fluid Storage Cell Component - 256K
recipes.remove(FluidSComponent256K);

// --- Fluid Storage Cell Component - 1024K
recipes.remove(FluidSComponent1024K);

// --- Fluid Storage Cell Component - 4096K
recipes.remove(FluidSComponent4096K);

// Fluid housings and devices
recipes.remove(UFluidStorageHousing);
recipes.remove(<ae2fc:fluid_storage_housing:1>);
recipes.remove(<ae2fc:fluid_storage_housing:2>);
recipes.remove(<ae2fc:fluid_storage_housing:3>);
recipes.remove(FluidSComponent16384K);
recipes.remove(FluidTank);
recipes.remove(<ae2fc:portable_fluid_cell>);
recipes.remove(<ae2fc:part_fluid_export>);
recipes.remove(<ae2fc:part_fluid_import>);
recipes.remove(<ae2fc:part_fluid_storage_bus>);
recipes.remove(<ae2fc:fluid_interface>);
recipes.remove(<ae2fc:part_fluid_interface>);

// --- Adding Back Recipes ---

// AE2 owns new item storage. Require the housing even for workbench assembly.
recipes.addShapeless(<appliedenergistics2:item.ItemAdvancedStorageCell.256k>, [StorageComponent256K, UAdvStorageHousing]);
recipes.addShapeless(<appliedenergistics2:item.ItemAdvancedStorageCell.1024k>, [StorageComponent1024K, UAdvStorageHousing]);
recipes.addShapeless(<appliedenergistics2:item.ItemAdvancedStorageCell.4096k>, [StorageComponent4096K, UAdvStorageHousing]);
recipes.addShapeless(<appliedenergistics2:item.ItemAdvancedStorageCell.16384k>, [StorageComponent16384K, UAdvStorageHousing]);

// --- Storage Cell Component - 256K
recipes.addShapedMirrored(StorageComponent256K, [
[DataCircuit, StorageComponent64K, DataCircuit],
[StorageComponent64K, DiamondCircuit, StorageComponent64K],
[DataCircuit, StorageComponent64K, DataCircuit]]);

Assembler.addRecipe(StorageComponent256K, [DataCircuit*3, StorageComponent64K*4, DiamondCircuit], null, 180, 1920);
Assembler.addRecipe(StorageComponent256K, [DataCircuit*3, StorageComponent64K*3, ASoCchip], mEuropuim * 36, 30, 30720);

// --- Storage Cell Component - 1024K
recipes.addShapedMirrored(StorageComponent1024K, [
[DataControlCircuit, StorageComponent256K, DataControlCircuit],
[StorageComponent256K, DiamondCircuit, StorageComponent256K],
[DataControlCircuit, StorageComponent256K, DataControlCircuit]]);

Assembler.addRecipe(StorageComponent1024K, [DataControlCircuit*3, StorageComponent256K*4, DiamondCircuit], null, 180, 1920);
Assembler.addRecipe(StorageComponent1024K, [DataControlCircuit*3, StorageComponent256K*3, ASoCchip], mEuropuim * 36, 30, 30720);

// --- Storage Cell Component - 4096K
recipes.addShapedMirrored(StorageComponent4096K, [
[EFlow, StorageComponent1024K, EFlow],
[StorageComponent1024K, DiamondCircuit, StorageComponent1024K],
[EFlow, StorageComponent1024K, EFlow]]);

Assembler.addRecipe(StorageComponent4096K, [EFlow*3, StorageComponent1024K*4, DiamondCircuit], null, 180, 1920);
Assembler.addRecipe(StorageComponent4096K, [EFlow*3, StorageComponent1024K*3, ASoCchip], mEuropuim * 36, 30, 30720);

// --- Storage Cell Component - 16384K
recipes.addShapedMirrored(StorageComponent16384K, [
[DataOrb, StorageComponent4096K, DataOrb],
[StorageComponent4096K, DiamondCircuit, StorageComponent4096K],
[DataOrb, StorageComponent4096K, DataOrb]]);

Assembler.addRecipe(StorageComponent16384K, [DataOrb*3, StorageComponent4096K*4, DiamondCircuit], null, 180, 1920);
Assembler.addRecipe(StorageComponent16384K, [DataOrb*3, StorageComponent4096K*3, ASoCchip], mEuropuim * 36, 30, 30720);

// --- Universal Advanced Storage Housing
recipes.addShapedMirrored(UAdvStorageHousing, [
[HHammer, GlassPane, CertusScrew],
[ChromePlate, UStorageHousing, ChromePlate],
[CertusScrew, TSteelPlate, Screwdriver]]);
// - Alternative Recipe
recipes.addShapedMirrored(UAdvStorageHousing, [
[Screwdriver, GlassPane, CertusScrew],
[ChromePlate, UStorageHousing, ChromePlate],
[CertusScrew, TSteelPlate, HHammer]]);

// ||||| Fluid Cells |||||

recipes.remove(<ae2fc:fluid_storage1>);
recipes.addShapeless(<ae2fc:fluid_storage1>, [FluidSComponent1K, <ae2fc:fluid_storage_housing:0>]);
recipes.remove(<ae2fc:fluid_storage4>);
recipes.addShapeless(<ae2fc:fluid_storage4>, [FluidSComponent4K, <ae2fc:fluid_storage_housing:0>]);
recipes.remove(<ae2fc:fluid_storage16>);
recipes.addShapeless(<ae2fc:fluid_storage16>, [FluidSComponent16K, <ae2fc:fluid_storage_housing:0>]);
recipes.remove(<ae2fc:fluid_storage64>);
recipes.addShapeless(<ae2fc:fluid_storage64>, [FluidSComponent64K, <ae2fc:fluid_storage_housing:0>]);
recipes.remove(<ae2fc:fluid_storage256>);
recipes.addShapeless(<ae2fc:fluid_storage256>, [FluidSComponent256K, <ae2fc:fluid_storage_housing:1>]);
recipes.remove(<ae2fc:fluid_storage1024>);
recipes.addShapeless(<ae2fc:fluid_storage1024>, [FluidSComponent1024K, <ae2fc:fluid_storage_housing:1>]);
recipes.remove(<ae2fc:fluid_storage4096>);
recipes.addShapeless(<ae2fc:fluid_storage4096>, [FluidSComponent4096K, <ae2fc:fluid_storage_housing:1>]);
recipes.remove(<ae2fc:fluid_storage16384>);
recipes.addShapeless(<ae2fc:fluid_storage16384>, [FluidSComponent16384K, <ae2fc:fluid_storage_housing:1>]);
recipes.remove(<ae2fc:multi_fluid_storage1>);
recipes.addShapeless(<ae2fc:multi_fluid_storage1>, [FluidSComponent1K, <ae2fc:fluid_storage_housing:2>]);
recipes.remove(<ae2fc:multi_fluid_storage4>);
recipes.addShapeless(<ae2fc:multi_fluid_storage4>, [FluidSComponent4K, <ae2fc:fluid_storage_housing:2>]);
recipes.remove(<ae2fc:multi_fluid_storage16>);
recipes.addShapeless(<ae2fc:multi_fluid_storage16>, [FluidSComponent16K, <ae2fc:fluid_storage_housing:2>]);
recipes.remove(<ae2fc:multi_fluid_storage64>);
recipes.addShapeless(<ae2fc:multi_fluid_storage64>, [FluidSComponent64K, <ae2fc:fluid_storage_housing:2>]);
recipes.remove(<ae2fc:multi_fluid_storage256>);
recipes.addShapeless(<ae2fc:multi_fluid_storage256>, [FluidSComponent256K, <ae2fc:fluid_storage_housing:3>]);
recipes.remove(<ae2fc:multi_fluid_storage1024>);
recipes.addShapeless(<ae2fc:multi_fluid_storage1024>, [FluidSComponent1024K, <ae2fc:fluid_storage_housing:3>]);
recipes.remove(<ae2fc:multi_fluid_storage4096>);
recipes.addShapeless(<ae2fc:multi_fluid_storage4096>, [FluidSComponent4096K, <ae2fc:fluid_storage_housing:3>]);
recipes.remove(<ae2fc:multi_fluid_storage16384>);
recipes.addShapeless(<ae2fc:multi_fluid_storage16384>, [FluidSComponent16384K, <ae2fc:fluid_storage_housing:3>]);

// --- Fluid Storage Cell Component - 1K
var RAMchip = <gregtech:gt.metaitem.03:32039>;
recipes.addShapedMirrored(FluidSComponent1K, [
[RAMchip, <ore:dyeBlue>, RAMchip],
[<ore:dyeBlue>, FluidTank, <ore:dyeBlue>],
[RAMchip, <ore:dyeBlue>, RAMchip]]);

Assembler.addRecipe(FluidSComponent1K, [RAMchip*3, <ore:dyeBlue>*4, FluidTank], null, 180, 1920);

// --- Fluid Storage Cell Component - 4K
recipes.addShapedMirrored(FluidSComponent4K, [
[BasicCircuit, FluidSComponent1K, BasicCircuit],
[FluidSComponent1K, FluidTank, FluidSComponent1K],
[BasicCircuit, FluidSComponent1K, BasicCircuit]]);

Assembler.addRecipe(FluidSComponent4K, [BasicCircuit*3, FluidSComponent1K*4, FluidTank], null, 180, 1920);

// --- Fluid Storage Cell Component - 16K
recipes.addShapedMirrored(FluidSComponent16K, [
[GoodCircuit, FluidSComponent4K, GoodCircuit],
[FluidSComponent4K, FluidTank, FluidSComponent4K],
[GoodCircuit, FluidSComponent4K, GoodCircuit]]);

Assembler.addRecipe(FluidSComponent16K, [GoodCircuit*3, FluidSComponent4K*4, FluidTank], null, 180, 1920);
Assembler.addRecipe(FluidSComponent16K, [RAMchip*32, <ore:dyeBlue>*32, SoCchip], mEuropuim * 36, 30, 30720);

// --- Fluid Storage Cell Component - 64K
recipes.addShapedMirrored(FluidSComponent64K, [
[AdvCircuit, FluidSComponent16K, AdvCircuit],
[FluidSComponent16K, FluidTank, FluidSComponent16K],
[AdvCircuit, FluidSComponent16K, AdvCircuit]]);

Assembler.addRecipe(FluidSComponent64K, [AdvCircuit*3, FluidSComponent16K*4, FluidTank], null, 180, 1920);
Assembler.addRecipe(FluidSComponent64K, [AdvCircuit*3, FluidSComponent16K*3, SoCchip], mEuropuim * 36, 30, 30720);

// --- Fluid Storage Cell Component - 256K
recipes.addShapedMirrored(FluidSComponent256K, [
[DataCircuit, FluidSComponent64K, DataCircuit],
[FluidSComponent64K, FluidTank, FluidSComponent64K],
[DataCircuit, FluidSComponent64K, DataCircuit]]);

Assembler.addRecipe(FluidSComponent256K, [DataCircuit*3, FluidSComponent64K*4, FluidTank], null, 180, 1920);
Assembler.addRecipe(FluidSComponent256K, [DataCircuit*3, FluidSComponent64K*3, ASoCchip], mEuropuim * 36, 30, 30720);

// --- Fluid Storage Cell Component - 1024K
recipes.addShapedMirrored(FluidSComponent1024K, [
[DataControlCircuit, FluidSComponent256K, DataControlCircuit],
[FluidSComponent256K, FluidTank, FluidSComponent256K],
[DataControlCircuit, FluidSComponent256K, DataControlCircuit]]);

Assembler.addRecipe(FluidSComponent1024K, [DataControlCircuit*3, FluidSComponent256K*4, FluidTank], null, 180, 1920);
Assembler.addRecipe(FluidSComponent1024K, [DataControlCircuit*3, FluidSComponent256K*3, ASoCchip], mEuropuim * 36, 30, 30720);

// --- Fluid Storage Cell Component - 4096K
recipes.addShapedMirrored(FluidSComponent4096K, [
[EFlow, FluidSComponent1024K, EFlow],
[FluidSComponent1024K, FluidTank, FluidSComponent1024K],
[EFlow, FluidSComponent1024K, EFlow]]);

Assembler.addRecipe(FluidSComponent4096K, [EFlow*3, FluidSComponent1024K*4, FluidTank], null, 180, 1920);
Assembler.addRecipe(FluidSComponent4096K, [EFlow*3, FluidSComponent1024K*3, ASoCchip], mEuropuim * 36, 30, 30720);

// AE2FC extends the IIS progression by one tier.
recipes.addShapedMirrored(FluidSComponent16384K, [
[DataOrb, FluidSComponent4096K, DataOrb],
[FluidSComponent4096K, FluidTank, FluidSComponent4096K],
[DataOrb, FluidSComponent4096K, DataOrb]]);
Assembler.addRecipe(FluidSComponent16384K, [DataOrb*3, FluidSComponent4096K*4, FluidTank], null, 180, 1920);
Assembler.addRecipe(FluidSComponent16384K, [DataOrb*3, FluidSComponent4096K*3, ASoCchip], mEuropuim * 36, 30, 30720);

// --- Universal Fluid Storage Housing
recipes.addShapedMirrored(UFluidStorageHousing, [
[HHammer, CertusPlate, NQuartzScrew],
[AlPlate, GlassPane, AlPlate],
[NQuartzScrew, StainlessPlate, Screwdriver]]);

recipes.addShapedMirrored(UFluidStorageHousing, [
[Screwdriver, CertusPlate, NQuartzScrew],
[AlPlate, GlassPane, AlPlate],
[NQuartzScrew, StainlessPlate, HHammer]]);

Assembler.addRecipe(UFluidStorageHousing, [CertusPlate, GlassPane, AlPlate * 2, <gregtech:gt.metaitem.01:27522> * 2, StainlessPlate, gtIntCircuit06 * 0], null, 90, 20);
Assembler.addRecipe(<ae2fc:fluid_storage_housing:1>, [CertusPlate, GlassPane, AlPlate * 2, <gregtech:gt.metaitem.01:27522> * 2, StainlessPlate, <gregtech:gt.integrated_circuit:7> * 0], null, 90, 20);
Assembler.addRecipe(<ae2fc:fluid_storage_housing:2>, [CertusPlate, GlassPane, AlPlate * 2, <gregtech:gt.metaitem.01:27522> * 2, StainlessPlate, <gregtech:gt.integrated_circuit:8> * 0], null, 90, 20);
Assembler.addRecipe(<ae2fc:fluid_storage_housing:3>, [CertusPlate, GlassPane, AlPlate * 2, <gregtech:gt.metaitem.01:27522> * 2, StainlessPlate, <gregtech:gt.integrated_circuit:9> * 0], null, 90, 20);

// Screwdriver toggles capacity tier, hammer toggles single/multi-fluid.
recipes.addShapeless(<ae2fc:fluid_storage_housing:1>, [<ae2fc:fluid_storage_housing:0>, Screwdriver]);
recipes.addShapeless(<ae2fc:fluid_storage_housing:0>, [<ae2fc:fluid_storage_housing:1>, Screwdriver]);
recipes.addShapeless(<ae2fc:fluid_storage_housing:3>, [<ae2fc:fluid_storage_housing:2>, Screwdriver]);
recipes.addShapeless(<ae2fc:fluid_storage_housing:2>, [<ae2fc:fluid_storage_housing:3>, Screwdriver]);
recipes.addShapeless(<ae2fc:fluid_storage_housing:2>, [<ae2fc:fluid_storage_housing:0>, HHammer]);
recipes.addShapeless(<ae2fc:fluid_storage_housing:3>, [<ae2fc:fluid_storage_housing:1>, HHammer]);
recipes.addShapeless(<ae2fc:fluid_storage_housing:0>, [<ae2fc:fluid_storage_housing:2>, HHammer]);
recipes.addShapeless(<ae2fc:fluid_storage_housing:1>, [<ae2fc:fluid_storage_housing:3>, HHammer]);

// --- Quartz Tank
AlloySmelter.addRecipe(FluidTank, <appliedenergistics2:tile.BlockQuartzGlass> * 8, <gregtech:gt.metaitem.01:32308> * 0, 800, 32);

// --- ME Fluid Export Bus
recipes.addShapeless(<ae2fc:part_fluid_export>, [<appliedenergistics2:item.ItemMultiPart:260>, <ore:plateLapis>, <ore:plateLapis>, <ore:plateLapis>]);

// --- ME Fluid Import Bus
recipes.addShapeless(<ae2fc:part_fluid_import>, [<appliedenergistics2:item.ItemMultiPart:240>, <ore:plateLapis>, <ore:plateLapis>, <ore:plateLapis>]);

// --- ME Fluid Storage Bus
recipes.addShaped(<ae2fc:part_fluid_storage_bus>, [
[<appliedenergistics2:item.ItemMultiPart:440>, <minecraft:piston>, <minecraft:sticky_piston>],
[<appliedenergistics2:item.ItemMultiMaterial:22>, <ore:plateLapis>, <ore:plateLapis>],
[null, null, null]]);

recipes.addShaped(<ae2fc:part_fluid_storage_bus>, [
[<appliedenergistics2:tile.BlockInterface>, <minecraft:piston>, <minecraft:sticky_piston>],
[<appliedenergistics2:item.ItemMultiMaterial:22>, <ore:plateLapis>, <ore:plateLapis>],
[null, null, null]]);

// Reset a configured storage bus.
recipes.addShapeless(<ae2fc:part_fluid_storage_bus>, [<ae2fc:part_fluid_storage_bus>]);

var Int = <appliedenergistics2:tile.BlockInterface>;
recipes.addShapeless(<ae2fc:fluid_interface>, [Int, <ore:dyeBlue>]);
recipes.addShapeless(<ae2fc:part_fluid_interface>, [<ae2fc:fluid_interface>]);
recipes.addShapeless(<ae2fc:fluid_interface>, [<ae2fc:part_fluid_interface>]);
// Portable Fluid Storage
// Use the constituent parts so a filled cell cannot be consumed.
recipes.addShapeless(<ae2fc:portable_fluid_cell>, [MEChest, FluidSComponent1K, <ae2fc:fluid_storage_housing:2>, DEnergyCell]);
