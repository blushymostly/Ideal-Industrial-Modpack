// GTNH bronze hulls and plated bricks. The IIS machines below use their workbench
// parts, so the assembler replaces tools without skipping the steam progression.
import mods.gregtech.Assembler;

var bronze = <gregtech:gt.metaitem.01:17300>;
var steel = <gregtech:gt.metaitem.01:17305>;
var castIron = <gregtech:gt.metaitem.01:17304>;
var tin = <gregtech:gt.metaitem.01:17057>;
var brick = <minecraft:brick_block>;
var hull = <gregtech:gt.blockmachines:1>;
var hpHull = <gregtech:gt.blockmachines:3>;
var hpBricked = <gregtech:gt.blockmachines:4>;
var hpPipe = <gregtech:gt.blockmachines:5131>;
var bricked = <gregtech:gt.blockmachines:2>;
var casing = <gregtech:gt.blockcasings:10>;
var pipe = <gregtech:gt.blockmachines:5121>;
var ironPipe = <gregtech:gt.blockmachines:5261>;
var piston = <minecraft:piston>;
var furnace = <minecraft:furnace>;
var blast = <etfuturum:blast_furnace>;
var anvil = <minecraft:anvil>;
var frame = <miscutils:blockFrameGtTumbaga>;
var tumbaga = <miscutils:itemPlateTumbaga>;
var gear = <miscutils:itemGearTumbaga>;
var hopper = <minecraft:hopper>;

Assembler.addRecipe(hull, [bronze * 8, <gregtech:gt.integrated_circuit:8> * 0], null, 50, 15);
Assembler.addRecipe(bricked, [bronze * 5, brick * 3, <gregtech:gt.integrated_circuit:6> * 0], null, 50, 15);
// Circuit 8 with steel already produces the LV machine casing.
Assembler.addRecipe(hpHull, [steel * 8, <gregtech:gt.integrated_circuit:9> * 0], null, 50, 15);
Assembler.addRecipe(casing, [brick, bronze * 6, <gregtech:gt.integrated_circuit:1> * 0], null, 200, 30);

// LV boilers, furnace, macerator, extractor, hammer, compressor and alloy smelter.
// The solar boiler already has its own assembler recipe.
Assembler.addRecipe(<gregtech:gt.blockmachines:100>, [bronze * 5, brick * 2, blast], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:101>, [steel * 5, brick * 2, blast], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:103>, [bricked, pipe * 7, furnace], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:106>, [hull, pipe * 4, <minecraft:diamond> * 2, piston * 2], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:109>, [hull, pipe * 6, piston, <minecraft:glass>], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:112>, [hull, pipe * 6, piston, anvil], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:115>, [hull, pipe * 6, piston * 2], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:118>, [bricked, pipe * 6, furnace * 2], null, 200, 30);

// High pressure upgrades retain the original bronze machine.
Assembler.addRecipe(<gregtech:gt.blockmachines:104>, [<gregtech:gt.blockmachines:103>, steel, castIron * 2, ironPipe * 5], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:107>, [<gregtech:gt.blockmachines:106>, steel, castIron * 5, ironPipe * 2], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:110>, [<gregtech:gt.blockmachines:109>, steel, castIron * 2, ironPipe * 5], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:113>, [<gregtech:gt.blockmachines:112>, steel, castIron * 5, ironPipe * 2], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:116>, [<gregtech:gt.blockmachines:115>, steel, castIron * 2, ironPipe * 5], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:119>, [<gregtech:gt.blockmachines:118>, steel, castIron * 6, ironPipe], null, 200, 30);

// Direct high pressure builds, using the IIS steel workbench variant.
Assembler.addRecipe(hpBricked, [steel * 5, brick * 3, <gregtech:gt.integrated_circuit:6> * 0], null, 50, 15);
Assembler.addRecipe(<gregtech:gt.blockmachines:104>, [hpBricked, hpPipe * 7, furnace], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:107>, [hpHull, hpPipe * 4, <minecraft:diamond> * 2, piston * 2], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:110>, [hpHull, hpPipe * 6, piston, <minecraft:glass>], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:113>, [hpHull, hpPipe * 6, piston, anvil], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:116>, [hpHull, hpPipe * 6, piston * 2], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:119>, [hpBricked, hpPipe * 6, furnace * 2], null, 200, 30);

// LV steam hatch and buses. Circuit 1 selects input, 2 selects output.
Assembler.addRecipe(<gregtech:gt.blockmachines:31040>, [bronze * 6, <gregtech:gt.blockmachines:5122> * 2, <gregtech:gt.blockmachines:817>], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:31046>, [bronze * 4, tin * 2, tumbaga * 2, hopper, <gregtech:gt.integrated_circuit:1> * 0], null, 200, 30);
Assembler.addRecipe(<gregtech:gt.blockmachines:31047>, [bronze * 4, tin * 2, tumbaga * 2, hopper, <gregtech:gt.integrated_circuit:2> * 0], null, 200, 30);

// MV controllers in quest order. The steam furnace fits the six assembler slots
// by using the high-pressure furnace and blast furnace without the extra smoker.
// Grinder
Assembler.addRecipe(<gregtech:gt.blockmachines:31041>, [casing * 4, frame, <minecraft:diamond> * 2, piston * 2], null, 200, 120);
// Compressor
Assembler.addRecipe(<gregtech:gt.blockmachines:31078>, [casing * 4, frame, piston * 2, gear * 2], null, 200, 120);
// Centrifuge
Assembler.addRecipe(<gregtech:gt.blockmachines:31080>, [casing * 4, frame, castIron * 2, <gregtech:gt.metaitem.02:31300> * 2], null, 200, 120);
// Ore washer
Assembler.addRecipe(<gregtech:gt.blockmachines:31082>, [casing * 4, frame, castIron * 2, <gregtech:gt.metaitem.02:21057> * 2], null, 200, 120);
// Forge hammer
Assembler.addRecipe(<gregtech:gt.blockmachines:31083>, [casing * 4, frame, castIron * 3, anvil], null, 200, 120);
// Mixer
Assembler.addRecipe(<gregtech:gt.blockmachines:31084>, [casing * 4, frame, <miscutils:itemRingTumbaga> * 2, <miscutils:itemRotorTumbaga> * 2], null, 200, 120);
// Alloy smelter
Assembler.addRecipe(<gregtech:gt.blockmachines:31086>, [casing * 4, frame, <gregtech:gt.blockmachines:5120>, <gregtech:gt.blockmachines:5123>, blast * 2], null, 200, 120);
Assembler.addRecipe(<gregtech:gt.blockmachines:31087>, [<gregtech:gt.metaitem.01:18300> * 2, <gregtech:gt.metaitem.01:18304> * 2, frame, gear, blast, <gregtech:gt.blockmachines:104>], null, 200, 120);
