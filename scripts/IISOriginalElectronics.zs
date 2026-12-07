// Legacy GT5-II electronics from GT_MachineRecipeLoader and ProcessingCircuit.
// Ingredient IDs follow the current ItemList bindings.
// The IIS config uses only good soldering materials.
import mods.gregtech.AlloySmelter;
import mods.gregtech.Assembler;
import mods.gregtech.ChemicalBath;
import mods.gregtech.ChemicalReactor;
import mods.gregtech.CircuitAssembler;

var solderingAlloy = <liquid:molten.solderingalloy>;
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
CircuitAssembler.addRecipe(Circuit_Basic,
    [Circuit_Board_Phenolic, Circuit_Chip_ILC, Circuit_Parts_Resistor * 2, <ore:wireFineCopper> * 4], solderingAlloy * 72, 200, 8);

CircuitAssembler.addRecipe(Circuit_Basic,
    [Circuit_Board_Phenolic, Circuit_Chip_ILC, Circuit_Parts_ResistorSMD * 2, <ore:wireFineCopper> * 4], solderingAlloy * 72, 200, 8);

CircuitAssembler.addRecipe(Circuit_Integrated_Good,
    [Circuit_Board_Phenolic, Circuit_Basic * 3, Circuit_Parts_Resistor * 4, <ore:wireFineGold> * 8], solderingAlloy * 72, 400, 16);

CircuitAssembler.addRecipe(Circuit_Integrated_Good,
    [Circuit_Board_Phenolic, Circuit_Basic * 3, Circuit_Parts_ResistorSMD * 4, <ore:wireFineGold> * 8], solderingAlloy * 72, 400, 16);

CircuitAssembler.addRecipe(IC2_Advanced_Circuit,
    [Circuit_Integrated_Good * 2, Circuit_Chip_ILC * 3, Circuit_Chip_Ram, Circuit_Parts_Transistor * 4, <ore:wireFineElectrum> * 16], solderingAlloy * 72, 800, 28);

CircuitAssembler.addRecipe(IC2_Advanced_Circuit,
    [Circuit_Integrated_Good * 2, Circuit_Chip_ILC * 3, Circuit_Chip_Ram, Circuit_Parts_TransistorSMD * 4, <ore:wireFineElectrum> * 16], solderingAlloy * 72, 800, 28);

CircuitAssembler.addRecipe(Circuit_Microprocessor * 4,
    [Circuit_Board_Plastic, Circuit_Chip_CPU * 4, Circuit_Parts_Resistor * 4, Circuit_Parts_Capacitor * 4, Circuit_Parts_Transistor * 4, <ore:wireFineCopper> * 2], solderingAlloy * 72, 200, 60);

CircuitAssembler.addRecipe(Circuit_Processor,
    [Circuit_Board_Plastic, Circuit_Chip_CPU, Circuit_Parts_Resistor * 2, Circuit_Parts_Capacitor * 2, Circuit_Parts_Transistor * 2, <ore:wireFineRedAlloy> * 2], solderingAlloy * 72, 200, 60);

CircuitAssembler.addRecipe(Circuit_Computer,
    [Circuit_Board_Plastic, Circuit_Processor * 2, Circuit_Parts_Coil * 4, Circuit_Parts_Capacitor * 4, Circuit_Chip_Ram * 4, <ore:wireFineRedAlloy> * 12], solderingAlloy * 144, 400, 90);

CircuitAssembler.addRecipe(Tool_DataStick,
    [Circuit_Board_Plastic, Circuit_Processor, Circuit_Chip_NAND * 32, Circuit_Chip_Ram * 4, <ore:wireFineRedAlloy> * 8, <ore:platePlastic> * 4], solderingAlloy * 144, 400, 90);

CircuitAssembler.addRecipe(Circuit_Data,
    [Circuit_Board_Plastic * 2, Circuit_Computer * 3, Circuit_Parts_Diode * 4, Circuit_Chip_Ram * 4, <ore:wireFineElectrum> * 6], solderingAlloy * 144, 400, 90);

CircuitAssembler.addRecipe(Circuit_Elite,
    [<ore:frameGtAluminium>, Circuit_Data * 4, Circuit_Parts_Coil * 4, Circuit_Parts_Capacitor * 24, Circuit_Chip_Ram * 16, <ore:wireGt01AnnealedCopper> * 12], solderingAlloy * 288, 1600, 480);

CircuitAssembler.addRecipe(Circuit_Microprocessor * 4,
    [Circuit_Board_Plastic, Circuit_Chip_CPU * 4, Circuit_Parts_ResistorSMD * 4, Circuit_Parts_CapacitorSMD * 4, Circuit_Parts_TransistorSMD * 4, <ore:wireFineCopper> * 2], solderingAlloy * 72, 200, 60);

CircuitAssembler.addRecipe(Circuit_Processor,
    [Circuit_Board_Plastic, Circuit_Chip_CPU, Circuit_Parts_ResistorSMD * 2, Circuit_Parts_CapacitorSMD * 2, Circuit_Parts_TransistorSMD * 2, <ore:wireFineRedAlloy> * 2], solderingAlloy * 72, 200, 60);

CircuitAssembler.addRecipe(Circuit_Computer,
    [Circuit_Board_Plastic, Circuit_Processor * 2, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 4, Circuit_Chip_Ram * 4, <ore:wireFineRedAlloy> * 12], solderingAlloy * 144, 400, 80);

CircuitAssembler.addRecipe(Circuit_Data,
    [Circuit_Board_Plastic * 2, Circuit_Computer * 3, Circuit_Parts_DiodeSMD * 4, Circuit_Chip_Ram * 4, <ore:wireFineElectrum> * 6], solderingAlloy * 144, 400, 90);

CircuitAssembler.addRecipe(Circuit_Elite,
    [<ore:frameGtAluminium>, Circuit_Data * 4, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 24, Circuit_Chip_Ram * 16, <ore:wireGt01AnnealedCopper> * 12], solderingAlloy * 288, 1600, 480);

CircuitAssembler.addRecipe(Circuit_Nanoprocessor,
    [Circuit_Board_Epoxy, Circuit_Chip_NanoCPU, Circuit_Parts_ResistorSMD * 2, Circuit_Parts_CapacitorSMD * 2, Circuit_Parts_TransistorSMD * 2, <ore:wireFineElectrum> * 2], solderingAlloy * 72, 200, 600);

CircuitAssembler.addRecipe(Circuit_Nanocomputer,
    [Circuit_Board_Epoxy, Circuit_Nanoprocessor * 2, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 4, Circuit_Chip_Ram * 4, <ore:wireFineElectrum> * 6], solderingAlloy * 144, 400, 600);

CircuitAssembler.addRecipe(Tool_DataOrb,
    [Circuit_Board_Epoxy, Circuit_Nanoprocessor, Circuit_Chip_Ram * 4, Circuit_Chip_NOR * 32, Circuit_Chip_NAND * 64, <ore:wireFinePlatinum> * 32], solderingAlloy * 144, 400, 1200);

CircuitAssembler.addRecipe(Circuit_Elitenanocomputer,
    [Circuit_Board_Epoxy * 2, Circuit_Nanocomputer * 3, Circuit_Parts_DiodeSMD * 4, Circuit_Chip_NOR * 4, Circuit_Chip_Ram * 4, <ore:wireFineElectrum> * 6], solderingAlloy * 144, 400, 600);

CircuitAssembler.addRecipe(Circuit_Master,
    [<ore:frameGtAluminium>, Circuit_Elitenanocomputer * 4, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 24, Circuit_Chip_Ram * 16, <ore:wireGt01AnnealedCopper> * 12], solderingAlloy * 288, 1600, 1920);

CircuitAssembler.addRecipe(Circuit_Quantumprocessor,
    [Circuit_Board_Fiberglass, Circuit_Chip_QuantumCPU, Circuit_Chip_NanoCPU, Circuit_Parts_CapacitorSMD * 2, Circuit_Parts_TransistorSMD * 2, <ore:wireFinePlatinum> * 2], solderingAlloy * 72, 200, 2400);

CircuitAssembler.addRecipe(Circuit_Quantumcomputer,
    [Circuit_Board_Fiberglass, Circuit_Quantumprocessor * 2, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 4, Circuit_Chip_Ram * 4, <ore:wireFinePlatinum> * 6], solderingAlloy * 144, 400, 2400);

CircuitAssembler.addRecipe(Circuit_Masterquantumcomputer,
    [Circuit_Board_Fiberglass * 2, Circuit_Quantumcomputer * 3, Circuit_Parts_DiodeSMD * 4, Circuit_Chip_NOR * 4, Circuit_Chip_Ram * 4, <ore:wireFinePlatinum> * 6], solderingAlloy * 144, 400, 2400);

CircuitAssembler.addRecipe(Circuit_Quantummainframe,
    [<ore:frameGtAluminium>, Circuit_Masterquantumcomputer * 4, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 24, Circuit_Chip_Ram * 16, <ore:wireGt01AnnealedCopper> * 12], solderingAlloy * 288, 1600, 7680);

CircuitAssembler.addRecipe(Circuit_Crystalprocessor,
    [Circuit_Board_Multifiberglass, Circuit_Chip_CrystalCPU, Circuit_Chip_NanoCPU, Circuit_Parts_CapacitorSMD * 2, Circuit_Parts_TransistorSMD * 2, <ore:wireFineNiobiumTitanium> * 2], solderingAlloy * 72, 200, 9600);

CircuitAssembler.addRecipe(Circuit_Crystalcomputer,
    [Circuit_Board_Multifiberglass, Circuit_Crystalprocessor * 2, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 4, Circuit_Chip_Ram * 4, <ore:wireFineNiobiumTitanium> * 6], solderingAlloy * 144, 400, 9600);

CircuitAssembler.addRecipe(Circuit_Ultimatecrystalcomputer,
    [Circuit_Board_Multifiberglass * 2, Circuit_Crystalcomputer * 3, Circuit_Parts_DiodeSMD * 4, Circuit_Chip_NOR * 4, Circuit_Chip_Ram * 4, <ore:wireFineNiobiumTitanium> * 6], solderingAlloy * 144, 400, 9600);

CircuitAssembler.addRecipe(Circuit_Crystalmainframe,
    [<ore:frameGtAluminium>, Circuit_Ultimatecrystalcomputer * 4, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 24, Circuit_Chip_Ram * 16, <ore:wireGt01Superconductor> * 12], solderingAlloy * 288, 1600, 30720);

CircuitAssembler.addRecipe(Circuit_Neuroprocessor,
    [Circuit_Chip_NeuroCPU, Circuit_Chip_CrystalCPU, Circuit_Chip_NanoCPU, Circuit_Parts_CapacitorSMD * 2, Circuit_Parts_TransistorSMD * 2, <ore:wireFineYttriumBariumCuprate> * 2], solderingAlloy * 72, 200, 38400);

CircuitAssembler.addRecipe(Circuit_Wetwarecomputer,
    [Circuit_Board_Wetware, Circuit_Neuroprocessor * 2, Circuit_Parts_Coil * 4, Circuit_Parts_CapacitorSMD * 4, Circuit_Chip_Ram * 4, <ore:wireFineYttriumBariumCuprate> * 6], solderingAlloy * 144, 400, 38400);

CircuitAssembler.addRecipe(Circuit_Wetwaresupercomputer,
    [Circuit_Board_Wetware * 2, Circuit_Wetwarecomputer * 3, Circuit_Parts_DiodeSMD * 4, Circuit_Chip_NOR * 4, Circuit_Chip_Ram * 4, <ore:wireFineYttriumBariumCuprate> * 6], solderingAlloy * 144, 400, 38400);

CircuitAssembler.addRecipe(Circuit_Microprocessor * 4,
    [Circuit_Board_Plastic, Circuit_Chip_SoC * 4, <ore:wireFineCopper> * 2], solderingAlloy * 72, 50, 600);

CircuitAssembler.addRecipe(Circuit_Processor,
    [Circuit_Board_Plastic, Circuit_Chip_SoC, <ore:wireFineRedAlloy> * 2], solderingAlloy * 72, 50, 2400);

CircuitAssembler.addRecipe(Circuit_Nanoprocessor,
    [Circuit_Board_Plastic, Circuit_Chip_SoC2, <ore:wireFineElectrum> * 2], solderingAlloy * 72, 50, 9600);

CircuitAssembler.addRecipe(Circuit_Quantumprocessor,
    [Circuit_Board_Epoxy, Circuit_Chip_SoC2, <ore:wireFinePlatinum> * 2], solderingAlloy * 72, 50, 38400);

CircuitAssembler.addRecipe(Circuit_Crystalprocessor,
    [Circuit_Board_Fiberglass, Circuit_Chip_CrystalSoC, <ore:wireFineNiobiumTitanium> * 2], solderingAlloy * 72, 50, 153600);

CircuitAssembler.addRecipe(Energy_LapotronicOrb,
    [Circuit_Board_Fiberglass, Circuit_Chip_PIC * 4, Circuit_Parts_Crystal_Chip_Master * 18, Circuit_Chip_NanoCPU, <ore:wireFinePlatinum> * 16], solderingAlloy * 144, 512, 1024);

CircuitAssembler.addRecipe(Energy_LapotronicOrb2,
    [Circuit_Board_Fiberglass, Circuit_Chip_HPIC * 4, Energy_LapotronicOrb * 8, Circuit_Chip_QuantumCPU, <ore:wireFinePlatinum> * 16, <ore:plateEuropium> * 4], solderingAlloy * 144, 1024, 4096);
