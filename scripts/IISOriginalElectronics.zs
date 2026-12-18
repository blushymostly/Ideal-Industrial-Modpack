// Legacy GT5-II electronics from GT_MachineRecipeLoader and ProcessingCircuit.
// Ingredient IDs follow the current ItemList bindings.
import minetweaker.item.IIngredient;
import minetweaker.item.IItemStack;
import minetweaker.liquid.ILiquidStack;
import mods.gregtech.AlloySmelter;
import mods.gregtech.Assembler;
import mods.gregtech.BlastFurnace;
import mods.gregtech.ChemicalBath;
import mods.gregtech.ChemicalReactor;
import mods.gregtech.CircuitAssembler;
import mods.gregtech.CuttingSaw;
import mods.gregtech.FormingPress;
import mods.gregtech.RecipeRemover;

// GT5-II uses ordinary silicon. Only the plate is consumed.
var siliconPress = <appliedenergistics2:item.ItemMultiMaterial:19>;
RecipeRemover.remove("gt.recipe.press", [<gregtech:gt.metaitem.01:17856>, siliconPress], [] as IIngredient[]);
FormingPress.addRecipe(<appliedenergistics2:item.ItemMultiMaterial:20>,
    <gregtech:gt.metaitem.01:17020>, siliconPress * 0, 200, 16);

// SiliconSolarGrade (856) has automatic EBF recipes disabled in GT iis.31.
RecipeRemover.remove("gt.recipe.vacuumfreezer", [<gregtech:gt.metaitem.01:12856>], [] as IIngredient[]);
BlastFurnace.addRecipe([<gregtech:gt.metaitem.01:11856>],
    [<gregtech:gt.metaitem.01:2856>], 400, 120, 2273);

// GT5U and IIS Original Recipes both register these boule/coolant pairs.
// RecipeRemover ignores fluid amounts and removes one match at a time.
// Replace both matches to avoid depending on their registration order.
function cutBoule(boule as IItemStack, wafers as IItemStack, coolant as ILiquidStack, ticks as int, eut as int) {
    RecipeRemover.remove("gt.recipe.cuttingsaw", [boule], [coolant]);
    RecipeRemover.remove("gt.recipe.cuttingsaw", [boule], [coolant]);
    CuttingSaw.addRecipe([wafers], boule, coolant, ticks, eut);
}

// Same wafer yield as GTNH at half the time and less EU and coolant.
// Preserve the separate high-yield purified-water recipes.
function sliceSilicon(boule as IItemStack, wafers as IItemStack, water as int, distilled as int, lubricant as int, ticks as int, eut as int) {
    cutBoule(boule, wafers, <liquid:water> * water, ticks, eut);
    cutBoule(boule, wafers, <liquid:ic2distilledwater> * distilled, ticks, eut);
    cutBoule(boule, wafers, <liquid:lubricant> * lubricant, ticks / 2, eut);
}

sliceSilicon(<gregtech:gt.metaitem.03:32030>, <gregtech:gt.metaitem.03:32033> * 16, 5, 3, 1, 400, 8);
sliceSilicon(<gregtech:gt.metaitem.03:32031>, <gregtech:gt.metaitem.03:32034> * 32, 80, 60, 20, 800, 64);
sliceSilicon(<gregtech:gt.metaitem.03:32032>, <gregtech:gt.metaitem.03:32035> * 64, 960, 721, 240, 1600, 384);

// Match GTNH SubstituteFluidStack.soldering for the same amount of work.
function addCircuit(output as IItemStack, inputs as IIngredient[], amount as int, ticks as int, eut as int) {
    CircuitAssembler.addRecipe(output, inputs, <liquid:molten.solderingalloy> * amount, ticks, eut);
    CircuitAssembler.addRecipe(output, inputs, <liquid:molten.tin> * (amount * 2), ticks, eut);
    CircuitAssembler.addRecipe(output, inputs, <liquid:molten.lead> * (amount * 4), ticks, eut);
}

var Circuit_Basic = <gregtech:gt.metaitem.01:32701>;
var Circuit_Board_Coated = <gregtech:gt.metaitem.01:32710>;
var Circuit_Board_Epoxy = <gregtech:gt.metaitem.01:32711>;
var Circuit_Board_Fiberglass = <gregtech:gt.metaitem.01:32720>;
var Circuit_Board_Multifiberglass = <gregtech:gt.metaitem.01:32712>;
var Circuit_Board_Phenolic = <gregtech:gt.metaitem.01:32719>;
var Circuit_Board_Plastic = <gregtech:gt.metaitem.03:32007>;
var Circuit_Board_Wetware = <gregtech:gt.metaitem.03:32006>;
var Circuit_Chip_CPU = <gregtech:gt.metaitem.03:32045>;
var Circuit_Chip_CrystalCPU = <gregtech:gt.metaitem.03:32070>;
var Circuit_Chip_CrystalSoC = <gregtech:gt.metaitem.03:32071>;
var Circuit_Chip_HPIC = <gregtech:gt.metaitem.03:32053>;
var Circuit_Chip_ILC = <gregtech:gt.metaitem.03:32037>;
var Circuit_Chip_NAND = <gregtech:gt.metaitem.03:32041>;
var Circuit_Chip_NOR = <gregtech:gt.metaitem.03:32043>;
var Circuit_Chip_NanoCPU = <gregtech:gt.metaitem.03:32055>;
var Circuit_Chip_NeuroCPU = <gregtech:gt.metaitem.03:32072>;
var Circuit_Chip_PIC = <gregtech:gt.metaitem.03:32051>;
var Circuit_Chip_QuantumCPU = <gregtech:gt.metaitem.03:32057>;
var Circuit_Chip_Ram = <gregtech:gt.metaitem.03:32039>;
var Circuit_Chip_SoC = <gregtech:gt.metaitem.03:32047>;
var Circuit_Chip_SoC2 = <gregtech:gt.metaitem.03:32049>;
var Circuit_Computer = <gregtech:gt.metaitem.01:32703>;
var Circuit_Crystalcomputer = <gregtech:gt.metaitem.03:32096>;
var Circuit_Crystalmainframe = <gregtech:gt.metaitem.03:32091>;
var Circuit_Crystalprocessor = <gregtech:gt.metaitem.03:32089>;
var Circuit_Data = <gregtech:gt.metaitem.01:32704>;
var Circuit_Elite = <gregtech:gt.metaitem.01:32705>;
var Circuit_Elitenanocomputer = <gregtech:gt.metaitem.03:32084>;
var Circuit_Good = <gregtech:gt.metaitem.01:32702>;
var Circuit_Integrated_Good = <gregtech:gt.metaitem.03:32079>;
var Circuit_Master = <gregtech:gt.metaitem.01:32706>;
var Circuit_Masterquantumcomputer = <gregtech:gt.metaitem.03:32087>;
var Circuit_Microprocessor = <gregtech:gt.metaitem.03:32078>;
var Circuit_Nanocomputer = <gregtech:gt.metaitem.03:32083>;
var Circuit_Nanoprocessor = <gregtech:gt.metaitem.03:32082>;
var Circuit_Neuroprocessor = <gregtech:gt.metaitem.03:32092>;
var Circuit_Parts_Capacitor = <gregtech:gt.metaitem.01:32718>;
var Circuit_Parts_CapacitorSMD = <gregtech:gt.metaitem.03:32020>;
var Circuit_Parts_Coil = <gregtech:gt.metaitem.03:32014>;
var Circuit_Parts_Crystal_Chip_Master = <gregtech:gt.metaitem.01:32714>;
var Circuit_Parts_Diode = <gregtech:gt.metaitem.01:32715>;
var Circuit_Parts_DiodeSMD = <gregtech:gt.metaitem.03:32016>;
var Circuit_Parts_GlassFiber = <gregtech:gt.metaitem.03:32021>;
var Circuit_Parts_Glass_Tube = <gregtech:gt.metaitem.03:32012>;
var Circuit_Parts_Resistor = <gregtech:gt.metaitem.01:32716>;
var Circuit_Parts_ResistorSMD = <gregtech:gt.metaitem.03:32011>;
var Circuit_Parts_Transistor = <gregtech:gt.metaitem.01:32717>;
var Circuit_Parts_TransistorSMD = <gregtech:gt.metaitem.03:32018>;
var Circuit_Parts_Vacuum_Tube = <gregtech:gt.metaitem.01:32700>;
var Circuit_Processor = <gregtech:gt.metaitem.03:32080>;
var Circuit_Quantumcomputer = <gregtech:gt.metaitem.03:32086>;
var Circuit_Quantummainframe = <gregtech:gt.metaitem.03:32088>;
var Circuit_Quantumprocessor = <gregtech:gt.metaitem.03:32085>;
var Circuit_Silicon_Wafer = <gregtech:gt.metaitem.03:32033>;
var Circuit_Ultimatecrystalcomputer = <gregtech:gt.metaitem.03:32090>;
var Circuit_Wetwarecomputer = <gregtech:gt.metaitem.03:32093>;
var Circuit_Wetwaresupercomputer = <gregtech:gt.metaitem.03:32094>;
var Energy_LapotronicOrb = <gregtech:gt.metaitem.01:32597>;
var Energy_LapotronicOrb2 = <gregtech:gt.metaitem.01:32599>;
var IC2_Advanced_Circuit = <IC2:itemPartCircuitAdv>;
var IC2_Electronic_Circuit = <IC2:itemPartCircuit>;
var Tool_DataOrb = <gregtech:gt.metaitem.01:32707>;
var Tool_DataStick = <gregtech:gt.metaitem.01:32708>;

// Circuit boards and components
recipes.addShaped(Circuit_Board_Coated * 3, [[null, <IC2:itemHarz>, null], [<ore:plateWood>, <ore:plateWood>, <ore:plateWood>], [null, <IC2:itemHarz>, null]]);
Assembler.addRecipe(Circuit_Board_Coated * 8, [<ore:plateWood> * 8, <IC2:itemHarz>], <liquid:refinedglue> * 100, 160, 8);
recipes.addShaped(Circuit_Board_Phenolic * 8, [[<ore:dustWood>, <ore:cellGlue>, <ore:dustWood>], [<ore:dustWood>, <ore:dustWood>, <ore:dustWood>], [<ore:dustWood>, <ore:dustWood>, <ore:dustWood>]]);
recipes.addShaped(Circuit_Board_Phenolic * 32, [[<ore:dustWood>, <ore:cellBisphenolA>, <ore:dustWood>], [<ore:dustWood>, <ore:dustWood>, <ore:dustWood>], [<ore:dustWood>, <ore:dustWood>, <ore:dustWood>]]);
Assembler.addRecipe(Circuit_Board_Phenolic, [<ore:dustWood>, <gregtech:gt.metaitem.01:32301> * 0], <liquid:refinedglue> * 100, 30, 8);
Assembler.addRecipe(Circuit_Board_Phenolic * 4, [<ore:dustWood>, <gregtech:gt.metaitem.01:32301> * 0], <liquid:molten.bisphenol_a> * 100, 30, 8);
ChemicalReactor.addRecipe(Circuit_Board_Plastic, null, <ore:platePlastic>, <ore:foilCopper>, <liquid:sulfuricacid> * 125, 500, 10);
ChemicalReactor.addRecipe(Circuit_Board_Plastic * 2, null, <ore:platePolyvinylChloride>, <ore:foilCopper>, <liquid:sulfuricacid> * 125, 500, 10);
ChemicalReactor.addRecipe(Circuit_Board_Plastic * 4, null, <ore:platePolytetrafluoroethylene>, <ore:foilCopper>, <liquid:sulfuricacid> * 125, 500, 10);
ChemicalReactor.addRecipe(Circuit_Board_Epoxy, null, <ore:plateEpoxid>, <ore:foilCopper>, <liquid:sulfuricacid> * 125, 500, 10);
ChemicalBath.addRecipe([<ore:plateEpoxidFiberReinforced>.firstItem], Circuit_Parts_GlassFiber, <liquid:molten.epoxid> * 144, [10000], 240, 16);
ChemicalReactor.addRecipe(Circuit_Board_Fiberglass, null, <ore:plateEpoxidFiberReinforced>, <ore:foilCopper>, <liquid:sulfuricacid> * 125, 500, 10);
ChemicalReactor.addRecipe(Circuit_Board_Multifiberglass, null, Circuit_Board_Fiberglass, <ore:foilElectrum> * 16, <liquid:sulfuricacid> * 250, 100, 480);
recipes.addShaped(Circuit_Parts_Resistor * 3, [[null, <minecraft:paper>, null], [<ore:wireFineCopper>, <ore:dustCoal>, <ore:wireFineCopper>], [null, <minecraft:paper>, null]]);
recipes.addShaped(Circuit_Parts_Resistor * 3, [[null, <minecraft:paper>, null], [<ore:wireFineCopper>, <ore:dustCharcoal>, <ore:wireFineCopper>], [null, <minecraft:paper>, null]]);
recipes.addShaped(Circuit_Parts_Resistor * 3, [[null, <minecraft:paper>, null], [<ore:wireFineCopper>, <ore:dustCarbon>, <ore:wireFineCopper>], [null, <minecraft:paper>, null]]);
Assembler.addRecipe(Circuit_Parts_Resistor * 12, [<ore:dustCoal>, <ore:wireFineCopper> * 4], null, 160, 6);
Assembler.addRecipe(Circuit_Parts_Resistor * 12, [<ore:dustCharcoal>, <ore:wireFineCopper> * 4], null, 160, 6);
Assembler.addRecipe(Circuit_Parts_Resistor * 12, [<ore:dustCarbon>, <ore:wireFineCopper> * 4], null, 160, 6);
Assembler.addRecipe(Circuit_Parts_ResistorSMD * 24, [<ore:dustCarbon>, <ore:wireFineElectrum> * 4], <liquid:molten.plastic> * 144, 80, 96);
AlloySmelter.addRecipe(Circuit_Parts_Glass_Tube, <ore:dustGlass>, <gregtech:gt.metaitem.01:32307> * 0, 160, 8);
recipes.addShaped(Circuit_Parts_Vacuum_Tube, [[<minecraft:paper>, Circuit_Parts_Glass_Tube, <minecraft:paper>], [<ore:wireFineCopper>, <ore:wireFineCopper>, <ore:wireFineCopper>]]);
recipes.addShaped(Circuit_Parts_Vacuum_Tube, [[<minecraft:paper>, Circuit_Parts_Glass_Tube, <minecraft:paper>], [<ore:wireGt01Copper>, <ore:wireGt01Copper>, <ore:wireGt01Copper>]]);
Assembler.addRecipe(Circuit_Parts_Vacuum_Tube, [Circuit_Parts_Glass_Tube, <ore:wireFineCopper> * 2, <ore:platePaper> * 2], null, 120, 8);
Assembler.addRecipe(Circuit_Parts_Vacuum_Tube, [Circuit_Parts_Glass_Tube, <ore:wireGt01Copper> * 2, <ore:platePaper> * 2], null, 120, 8);
recipes.addShaped(Circuit_Parts_Diode, [[<ore:dyeBlack>, <minecraft:glass_pane>, null], [<ore:wireGt01Tin>, Circuit_Silicon_Wafer, <ore:wireGt01Tin>], [<ore:dyeBlack>, <minecraft:glass_pane>, null]]);
recipes.addShaped(Circuit_Parts_Diode, [[<ore:dyeBlack>, <minecraft:glass_pane>, null], [<ore:wireFineTin>, Circuit_Silicon_Wafer, <ore:wireFineTin>], [<ore:dyeBlack>, <minecraft:glass_pane>, null]]);
recipes.addShaped(Circuit_Parts_Diode * 4, [[<ore:dyeBlack>, <minecraft:glass_pane>, null], [<ore:wireGt01Tin>, <ore:dustTinyGallium>, <ore:wireGt01Tin>], [<ore:dyeBlack>, <minecraft:glass_pane>, null]]);
recipes.addShaped(Circuit_Parts_Diode * 4, [[<ore:dyeBlack>, <minecraft:glass_pane>, null], [<ore:wireFineTin>, <ore:dustTinyGallium>, <ore:wireFineTin>], [<ore:dyeBlack>, <minecraft:glass_pane>, null]]);
Assembler.addRecipe(Circuit_Parts_Diode * 16, [<ore:wireFineAnnealedCopper> * 4, <ore:dustSmallGallium>], <liquid:molten.plastic> * 288, 400, 48);
Assembler.addRecipe(Circuit_Parts_DiodeSMD * 32, [<ore:wireFinePlatinum> * 4, <ore:dustSmallGallium>], <liquid:molten.plastic> * 288, 400, 120);
recipes.addShaped(Circuit_Parts_Coil * 2, [[<ore:wireFineCopper>, <ore:wireFineCopper>, <ore:wireFineCopper>], [<ore:wireFineCopper>, <ore:boltSteel>, <ore:wireFineCopper>], [<ore:wireFineCopper>, <ore:wireFineCopper>, <ore:wireFineCopper>]]);
recipes.addShaped(Circuit_Parts_Coil * 4, [[<ore:wireFineCopper>, <ore:wireFineCopper>, <ore:wireFineCopper>], [<ore:wireFineCopper>, <ore:boltNickelZincFerrite>, <ore:wireFineCopper>], [<ore:wireFineCopper>, <ore:wireFineCopper>, <ore:wireFineCopper>]]);
Assembler.addRecipe(Circuit_Parts_Coil * 2, [<ore:wireFineCopper> * 8, <ore:boltSteel>], null, 80, 8);
Assembler.addRecipe(Circuit_Parts_Coil * 4, [<ore:wireFineCopper> * 8, <ore:boltNickelZincFerrite>], null, 80, 8);
Assembler.addRecipe(Circuit_Parts_Coil * 2, [<ore:wireFineAnnealedCopper> * 8, <ore:boltSteel>], null, 80, 8);
Assembler.addRecipe(Circuit_Parts_Coil * 4, [<ore:wireFineAnnealedCopper> * 8, <ore:boltNickelZincFerrite>], null, 80, 8);
Assembler.addRecipe(Circuit_Parts_Transistor * 8, [<ore:plateSilicon>, <ore:wireFineTin> * 6], <liquid:molten.plastic> * 144, 80, 24);
Assembler.addRecipe(Circuit_Parts_TransistorSMD * 32, [<ore:plateGallium>, <ore:wireFineAnnealedCopper> * 6], <liquid:molten.plastic> * 288, 80, 96);
Assembler.addRecipe(Circuit_Parts_Capacitor * 2, [<ore:platePlastic>, <ore:foilAluminium> * 2], null, 80, 96);
Assembler.addRecipe(Circuit_Parts_CapacitorSMD * 32, [<ore:foilSilicone> * 8, <ore:foilAluminium> * 2], <liquid:molten.plastic> * 72, 120, 120);
Assembler.addRecipe(Circuit_Parts_CapacitorSMD * 32, [<ore:foilPolyvinylChloride> * 8, <ore:foilAluminium> * 2], <liquid:molten.plastic> * 72, 100, 120);
Assembler.addRecipe(Circuit_Parts_CapacitorSMD * 64, [<ore:foilSilicone> * 8, <ore:foilTantalum> * 2], <liquid:molten.plastic> * 72, 120, 120);
Assembler.addRecipe(Circuit_Parts_CapacitorSMD * 64, [<ore:foilPolyvinylChloride> * 8, <ore:foilTantalum> * 2], <liquid:molten.plastic> * 72, 100, 120);
recipes.addShaped(IC2_Electronic_Circuit, [[Circuit_Parts_Resistor, <ore:itemCasingSteel>, Circuit_Parts_Resistor], [Circuit_Parts_Vacuum_Tube, Circuit_Board_Coated, Circuit_Parts_Vacuum_Tube], [<ore:cableGt01RedAlloy>, <ore:cableGt01RedAlloy>, <ore:cableGt01RedAlloy>]]);
recipes.addShaped(Circuit_Good, [[<ore:itemCasingSteel>, IC2_Electronic_Circuit, <ore:cableGt01RedAlloy>], [IC2_Electronic_Circuit, Circuit_Parts_Diode, IC2_Electronic_Circuit], [<ore:cableGt01RedAlloy>, IC2_Electronic_Circuit, <ore:itemCasingSteel>]]);

// Circuit Assembler recipes
addCircuit(Circuit_Basic,
    [Circuit_Board_Phenolic, Circuit_Chip_ILC, Circuit_Parts_Resistor * 2, <ore:wireFineCopper> * 4], 72, 200, 8);

addCircuit(Circuit_Basic,
    [Circuit_Board_Phenolic, Circuit_Chip_ILC, Circuit_Parts_ResistorSMD * 2, <ore:wireFineCopper> * 4], 72, 200, 8);

addCircuit(Circuit_Integrated_Good,
    [Circuit_Board_Phenolic, Circuit_Basic * 3, Circuit_Parts_Resistor * 4, <ore:wireFineGold> * 8], 72, 400, 16);

addCircuit(Circuit_Integrated_Good,
    [Circuit_Board_Phenolic, Circuit_Basic * 3, Circuit_Parts_ResistorSMD * 4, <ore:wireFineGold> * 8], 72, 400, 16);

addCircuit(IC2_Advanced_Circuit,
    [Circuit_Integrated_Good * 2, Circuit_Chip_ILC * 3, Circuit_Chip_Ram, Circuit_Parts_Transistor * 4, <ore:wireFineElectrum> * 16], 72, 800, 28);

addCircuit(IC2_Advanced_Circuit,
    [Circuit_Integrated_Good * 2, Circuit_Chip_ILC * 3, Circuit_Chip_Ram, Circuit_Parts_TransistorSMD * 4, <ore:wireFineElectrum> * 16], 72, 800, 28);

addCircuit(Circuit_Microprocessor * 4,
    [Circuit_Board_Plastic, Circuit_Chip_CPU * 4, Circuit_Parts_Resistor * 4, Circuit_Parts_Capacitor * 4, Circuit_Parts_Transistor * 4, <ore:wireFineCopper> * 2], 72, 200, 60);

addCircuit(Circuit_Processor,
    [Circuit_Board_Plastic, Circuit_Chip_CPU, Circuit_Parts_Resistor * 2, Circuit_Parts_Capacitor * 2, Circuit_Parts_Transistor * 2, <ore:wireFineRedAlloy> * 2], 72, 200, 60);

addCircuit(Circuit_Computer,
    [Circuit_Board_Plastic, Circuit_Processor * 2, Circuit_Parts_Coil * 4, Circuit_Parts_Capacitor * 4, Circuit_Chip_Ram * 4, <ore:wireFineRedAlloy> * 12], 144, 400, 90);

addCircuit(Tool_DataStick,
    [Circuit_Board_Plastic, Circuit_Processor, Circuit_Chip_NAND * 32, Circuit_Chip_Ram * 4, <ore:wireFineRedAlloy> * 8, <ore:platePlastic> * 4], 144, 400, 90);

addCircuit(Circuit_Data,
    [Circuit_Board_Plastic * 2, Circuit_Computer * 3, Circuit_Parts_Diode * 4, Circuit_Chip_Ram * 4, <ore:wireFineElectrum> * 6], 144, 400, 90);

addCircuit(Circuit_Elite,
    [<ore:frameGtAluminium>, Circuit_Data * 4, Circuit_Parts_Coil * 4, Circuit_Parts_Capacitor * 24, Circuit_Chip_Ram * 16, <ore:wireGt01AnnealedCopper> * 12], 288, 1600, 480);

addCircuit(Circuit_Microprocessor * 4,
    [Circuit_Board_Plastic, Circuit_Chip_CPU * 4, Circuit_Parts_ResistorSMD * 4, Circuit_Parts_CapacitorSMD * 4, Circuit_Parts_TransistorSMD * 4, <ore:wireFineCopper> * 2], 72, 200, 60);

addCircuit(Circuit_Processor,
    [Circuit_Board_Plastic, Circuit_Chip_CPU, Circuit_Parts_ResistorSMD * 2, Circuit_Parts_CapacitorSMD * 2, Circuit_Parts_TransistorSMD * 2, <ore:wireFineRedAlloy> * 2], 72, 200, 60);

addCircuit(Circuit_Computer,
    [Circuit_Board_Plastic, Circuit_Processor * 2, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 4, Circuit_Chip_Ram * 4, <ore:wireFineRedAlloy> * 12], 144, 400, 80);

addCircuit(Circuit_Data,
    [Circuit_Board_Plastic * 2, Circuit_Computer * 3, Circuit_Parts_DiodeSMD * 4, Circuit_Chip_Ram * 4, <ore:wireFineElectrum> * 6], 144, 400, 90);

addCircuit(Circuit_Elite,
    [<ore:frameGtAluminium>, Circuit_Data * 4, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 24, Circuit_Chip_Ram * 16, <ore:wireGt01AnnealedCopper> * 12], 288, 1600, 480);

addCircuit(Circuit_Nanoprocessor,
    [Circuit_Board_Epoxy, Circuit_Chip_NanoCPU, Circuit_Parts_ResistorSMD * 2, Circuit_Parts_CapacitorSMD * 2, Circuit_Parts_TransistorSMD * 2, <ore:wireFineElectrum> * 2], 72, 200, 600);

addCircuit(Circuit_Nanocomputer,
    [Circuit_Board_Epoxy, Circuit_Nanoprocessor * 2, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 4, Circuit_Chip_Ram * 4, <ore:wireFineElectrum> * 6], 144, 400, 600);

addCircuit(Tool_DataOrb,
    [Circuit_Board_Epoxy, Circuit_Nanoprocessor, Circuit_Chip_Ram * 4, Circuit_Chip_NOR * 32, Circuit_Chip_NAND * 64, <ore:wireFinePlatinum> * 32], 144, 400, 1200);

addCircuit(Circuit_Elitenanocomputer,
    [Circuit_Board_Epoxy * 2, Circuit_Nanocomputer * 3, Circuit_Parts_DiodeSMD * 4, Circuit_Chip_NOR * 4, Circuit_Chip_Ram * 4, <ore:wireFineElectrum> * 6], 144, 400, 600);

addCircuit(Circuit_Master,
    [<ore:frameGtAluminium>, Circuit_Elitenanocomputer * 4, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 24, Circuit_Chip_Ram * 16, <ore:wireGt01AnnealedCopper> * 12], 288, 1600, 1920);

addCircuit(Circuit_Quantumprocessor,
    [Circuit_Board_Fiberglass, Circuit_Chip_QuantumCPU, Circuit_Chip_NanoCPU, Circuit_Parts_CapacitorSMD * 2, Circuit_Parts_TransistorSMD * 2, <ore:wireFinePlatinum> * 2], 72, 200, 2400);

addCircuit(Circuit_Quantumcomputer,
    [Circuit_Board_Fiberglass, Circuit_Quantumprocessor * 2, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 4, Circuit_Chip_Ram * 4, <ore:wireFinePlatinum> * 6], 144, 400, 2400);

addCircuit(Circuit_Masterquantumcomputer,
    [Circuit_Board_Fiberglass * 2, Circuit_Quantumcomputer * 3, Circuit_Parts_DiodeSMD * 4, Circuit_Chip_NOR * 4, Circuit_Chip_Ram * 4, <ore:wireFinePlatinum> * 6], 144, 400, 2400);

addCircuit(Circuit_Quantummainframe,
    [<ore:frameGtAluminium>, Circuit_Masterquantumcomputer * 4, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 24, Circuit_Chip_Ram * 16, <ore:wireGt01AnnealedCopper> * 12], 288, 1600, 7680);

addCircuit(Circuit_Crystalprocessor,
    [Circuit_Board_Multifiberglass, Circuit_Chip_CrystalCPU, Circuit_Chip_NanoCPU, Circuit_Parts_CapacitorSMD * 2, Circuit_Parts_TransistorSMD * 2, <ore:wireFineNiobiumTitanium> * 2], 72, 200, 9600);

addCircuit(Circuit_Crystalcomputer,
    [Circuit_Board_Multifiberglass, Circuit_Crystalprocessor * 2, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 4, Circuit_Chip_Ram * 4, <ore:wireFineNiobiumTitanium> * 6], 144, 400, 9600);

addCircuit(Circuit_Ultimatecrystalcomputer,
    [Circuit_Board_Multifiberglass * 2, Circuit_Crystalcomputer * 3, Circuit_Parts_DiodeSMD * 4, Circuit_Chip_NOR * 4, Circuit_Chip_Ram * 4, <ore:wireFineNiobiumTitanium> * 6], 144, 400, 9600);

addCircuit(Circuit_Crystalmainframe,
    [<ore:frameGtAluminium>, Circuit_Ultimatecrystalcomputer * 4, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 24, Circuit_Chip_Ram * 16, <ore:wireGt01Superconductor> * 12], 288, 1600, 30720);

addCircuit(Circuit_Neuroprocessor,
    [Circuit_Chip_NeuroCPU, Circuit_Chip_CrystalCPU, Circuit_Chip_NanoCPU, Circuit_Parts_CapacitorSMD * 2, Circuit_Parts_TransistorSMD * 2, <ore:wireFineYttriumBariumCuprate> * 2], 72, 200, 38400);

addCircuit(Circuit_Wetwarecomputer,
    [Circuit_Board_Wetware, Circuit_Neuroprocessor * 2, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 4, Circuit_Chip_Ram * 4, <ore:wireFineYttriumBariumCuprate> * 6], 144, 400, 38400);

addCircuit(Circuit_Wetwaresupercomputer,
    [Circuit_Board_Wetware * 2, Circuit_Wetwarecomputer * 3, Circuit_Parts_DiodeSMD * 4, Circuit_Chip_NOR * 4, Circuit_Chip_Ram * 4, <ore:wireFineYttriumBariumCuprate> * 6], 144, 400, 38400);

addCircuit(Circuit_Microprocessor * 4,
    [Circuit_Board_Plastic, Circuit_Chip_SoC * 4, <ore:wireFineCopper> * 2], 72, 50, 600);

addCircuit(Circuit_Processor,
    [Circuit_Board_Plastic, Circuit_Chip_SoC, <ore:wireFineRedAlloy> * 2], 72, 50, 2400);

addCircuit(Circuit_Nanoprocessor,
    [Circuit_Board_Plastic, Circuit_Chip_SoC2, <ore:wireFineElectrum> * 2], 72, 50, 9600);

addCircuit(Circuit_Quantumprocessor,
    [Circuit_Board_Epoxy, Circuit_Chip_SoC2, <ore:wireFinePlatinum> * 2], 72, 50, 38400);

addCircuit(Circuit_Crystalprocessor,
    [Circuit_Board_Fiberglass, Circuit_Chip_CrystalSoC, <ore:wireFineNiobiumTitanium> * 2], 72, 50, 153600);

addCircuit(Energy_LapotronicOrb,
    [Circuit_Board_Fiberglass, Circuit_Chip_PIC * 4, Circuit_Parts_Crystal_Chip_Master * 18, Circuit_Chip_NanoCPU, <ore:wireFinePlatinum> * 16], 144, 512, 1024);

addCircuit(Energy_LapotronicOrb2,
    [Circuit_Board_Fiberglass, Circuit_Chip_HPIC * 4, Energy_LapotronicOrb * 8, Circuit_Chip_QuantumCPU, <ore:wireFinePlatinum> * 16, <ore:plateEuropium> * 4], 144, 1024, 4096);

// Keep stocked inputs distinct from legacy routes: one single wire replaces four fine wires.
// GTNH 2.9.0 production alternatives using the IIS circuit boards.
addCircuit(IC2_Electronic_Circuit,
    [Circuit_Board_Coated, Circuit_Parts_Resistor * 2, <ore:wireGt01RedAlloy>.firstItem * 2, Circuit_Parts_Vacuum_Tube * 2], 72, 200, 15);

addCircuit(Circuit_Good,
    [Circuit_Board_Phenolic, IC2_Electronic_Circuit * 2, Circuit_Parts_Diode * 2, <ore:wireGt01Copper>.firstItem * 2], 72, 300, 30);

addCircuit(Circuit_Integrated_Good,
    [Circuit_Board_Phenolic, Circuit_Basic * 2, Circuit_Parts_Resistor * 4, Circuit_Parts_Diode * 4, <ore:wireGt01Gold>.firstItem, <ore:boltSilver>.firstItem * 4], 72, 400, 24);

addCircuit(IC2_Advanced_Circuit,
    [Circuit_Integrated_Good, Circuit_Chip_ILC * 2, Circuit_Chip_Ram * 2, Circuit_Parts_Transistor * 4, <ore:wireGt01Electrum>.firstItem * 2, <ore:boltAnnealedCopper>.firstItem * 8], 72, 800, 30);

addCircuit(Circuit_Microprocessor * 2,
    [Circuit_Board_Plastic, Circuit_Chip_SoC, <ore:wireFineAnnealedCopper>.firstItem * 2, <ore:boltCopper>.firstItem * 2], 72, 50, 600);

// IIS batch variants follow GTNH's board upgrades, with SMD parts and annealed copper.
addCircuit(IC2_Electronic_Circuit * 2,
    [Circuit_Board_Phenolic, Circuit_Parts_ResistorSMD * 2, Circuit_Parts_Vacuum_Tube * 4, <ore:wireGt01RedAlloy>.firstItem * 3, <ore:boltTin>.firstItem * 2], 72, 200, 120);

addCircuit(IC2_Electronic_Circuit * 4,
    [Circuit_Board_Plastic, Circuit_Parts_ResistorSMD * 4, Circuit_Parts_Vacuum_Tube * 8, <ore:wireGt01RedAlloy>.firstItem * 6, <ore:boltTin>.firstItem * 4, <ore:wireFineAnnealedCopper>.firstItem * 4], 144, 200, 480);

addCircuit(Circuit_Basic * 2,
    [Circuit_Board_Plastic, Circuit_Chip_ILC * 2, Circuit_Parts_ResistorSMD * 2, Circuit_Parts_DiodeSMD * 2, <ore:wireFineAnnealedCopper>.firstItem * 4, <ore:boltTin>.firstItem * 2], 72, 200, 120);

addCircuit(Circuit_Basic * 4,
    [Circuit_Board_Epoxy, Circuit_Chip_ILC * 4, Circuit_Parts_ResistorSMD * 4, Circuit_Parts_DiodeSMD * 4, <ore:wireFineAnnealedCopper>.firstItem * 8, <ore:boltSilver>.firstItem * 4], 144, 200, 480);

addCircuit(Circuit_Good * 2,
    [Circuit_Board_Plastic, IC2_Electronic_Circuit * 3, Circuit_Parts_DiodeSMD * 4, <ore:wireGt01AnnealedCopper>.firstItem * 4, <ore:boltSilver>.firstItem * 4], 144, 300, 120);

addCircuit(Circuit_Integrated_Good * 2,
    [Circuit_Board_Epoxy, Circuit_Basic * 3, Circuit_Parts_ResistorSMD * 4, Circuit_Parts_DiodeSMD * 4, <ore:wireFineGold>.firstItem * 8, <ore:boltSilver>.firstItem * 4], 144, 400, 480);

addCircuit(Circuit_Processor * 2,
    [Circuit_Board_Epoxy, Circuit_Chip_CPU * 2, Circuit_Parts_ResistorSMD * 3, Circuit_Parts_CapacitorSMD * 3, Circuit_Parts_TransistorSMD * 3, <ore:wireFineRedAlloy>.firstItem * 4], 144, 200, 480);

addCircuit(IC2_Advanced_Circuit * 2,
    [Circuit_Integrated_Good * 2, Circuit_Chip_ILC * 4, Circuit_Chip_Ram * 3, Circuit_Parts_TransistorSMD * 4, <ore:wireGt01Electrum>.firstItem * 3, <ore:boltAnnealedCopper>.firstItem * 8], 144, 600, 480);
