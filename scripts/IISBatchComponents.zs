// GTNH 2.9.0 assembler routes. Keep the low-tech IIS recipes alongside these.
// Each mode uses a non-consumable programmed circuit.
import mods.gregtech.Assembler;
import mods.gregtech.BlastFurnace;
import mods.gregtech.Mixer;
import mods.gregtech.VacuumFreezer;

var tube = <gregtech:gt.metaitem.03:32012>;
var lamp = <gregtech:gt.metaitem.01:32700>;
var diode = <gregtech:gt.metaitem.01:32715>;
var coil = <gregtech:gt.metaitem.03:32014>;
var capacitor = <gregtech:gt.metaitem.01:32718>;
var wafer = <gregtech:gt.metaitem.03:32033>;
var gaas = <gregtech:gt.metaitem.01:1980>;
var copper = <gregtech:gt.blockmachines:1360>;
var annealed = <gregtech:gt.blockmachines:1380>;
var fineCu = <gregtech:gt.metaitem.02:19035>;
var fineAnnealed = <gregtech:gt.metaitem.02:19345>;
var fineTa = <gregtech:gt.metaitem.02:19080>;
var rods = <gregtech:gt.metaitem.01:23305>;
var steelRing = <gregtech:gt.metaitem.01:28305>;
var ferriteRing = <gregtech:gt.metaitem.01:28613>;
var film = <gregtech:gt.metaitem.01:29874>;
var mode3 = <gregtech:gt.integrated_circuit:3> * 0;
var mode4 = <gregtech:gt.integrated_circuit:4> * 0;
var mode5 = <gregtech:gt.integrated_circuit:5> * 0;

// IIS mixer setting 3. Redstone alloy is distinct from the early copper/red alloy.
var redstoneAlloyDust = <gregtech:gt.metaitem.01:2381>;
Mixer.addRecipe(redstoneAlloyDust * 3,
    [<minecraft:redstone>, <gregtech:gt.metaitem.01:2020>, <gregtech:gt.metaitem.01:2535>, mode3], 300, 8);
BlastFurnace.addRecipe([<gregtech:gt.metaitem.01:11381>], null,
    [redstoneAlloyDust, <gregtech:gt.integrated_circuit:11> * 0], <liquid:oxygen> * 1000, 800, 120, 1000);

// Both IIS and GTNH oxidize the mixer's ferrite mixture directly in the EBF.
BlastFurnace.addRecipe([<gregtech:gt.metaitem.01:11613>], null,
    [<gregtech:gt.metaitem.01:2612>], <liquid:oxygen> * 2000, 600, 120, 1500);

// GTNH no-gas route for tantalum from tantalite electrolysis.
var hotTa = <gregtech:gt.metaitem.01:12080>;
BlastFurnace.addRecipe([hotTa],
    [<gregtech:gt.metaitem.01:2080>, <gregtech:gt.integrated_circuit:1> * 0], 2400, 480, 2400);
VacuumFreezer.addRecipe(<gregtech:gt.metaitem.01:11080>, hotTa, 540);

// Vacuum tubes. Better conductor and molten alloy raise the yield independently.
Assembler.addRecipe(lamp * 2, [tube * 2, copper * 4, rods * 4, mode5], <liquid:molten.redstone> * 144, 160, 7);
Assembler.addRecipe(lamp * 4, [tube * 4, copper * 4, rods * 4, mode5], <liquid:molten.redalloy> * 72, 160, 7);
Assembler.addRecipe(lamp * 8, [tube * 4, annealed * 4, rods * 4, mode5], <liquid:molten.redalloy> * 72, 160, 7);
Assembler.addRecipe(lamp * 8, [tube * 4, copper * 4, rods * 4, mode5], <liquid:molten.redstonealloy> * 72, 160, 7);
Assembler.addRecipe(lamp * 16, [tube * 4, annealed * 4, rods * 4, mode5], <liquid:molten.redstonealloy> * 72, 160, 7);

// IIS cobaltite roasting and GaAs smelting (1200 K). Keep the GT5U electrolyzer
// step (5 trioxide -> 2 arsenic), since the reverse oxidation produces 5 dust.
// Smelt both elemental dusts in a furnace. Macerate GaAs for diodes, or melt
// the ingots for quantum wafers. One full dust splits into four small piles.
BlastFurnace.addRecipe([<gregtech:gt.metaitem.01:2616>, <gregtech:gt.metaitem.01:2615>],
    <liquid:sulfurdioxide> * 1000, [<gregtech:gt.metaitem.01:2827>], <liquid:oxygen> * 3000, 120, 120, 1200);
BlastFurnace.addRecipe([<gregtech:gt.metaitem.01:11980> * 2],
    [<gregtech:gt.metaitem.01:11037>, <gregtech:gt.metaitem.01:11039>], 600, 120, 1200);

// Diodes. Glass encapsulation is available before polyethylene.
Assembler.addRecipe(diode, [fineCu * 4, wafer, mode4], <liquid:molten.glass> * 288, 600, 30);
Assembler.addRecipe(diode * 2, [fineCu * 4, gaas, mode4], <liquid:molten.glass> * 288, 600, 30);
Assembler.addRecipe(diode * 2, [fineCu * 4, wafer, mode4], <liquid:molten.plastic> * 144, 600, 30);
Assembler.addRecipe(diode * 4, [fineAnnealed * 4, wafer, mode4], <liquid:molten.plastic> * 144, 600, 30);
Assembler.addRecipe(diode * 8, [fineTa * 4, wafer, mode4], <liquid:molten.plastic> * 144, 600, 30);
Assembler.addRecipe(diode * 4, [fineCu * 4, gaas, mode4], <liquid:molten.plastic> * 144, 600, 30);
Assembler.addRecipe(diode * 6, [fineAnnealed * 4, gaas, mode4], <liquid:molten.plastic> * 144, 600, 30);
Assembler.addRecipe(diode * 16, [fineTa * 4, gaas, mode4], <liquid:molten.plastic> * 144, 600, 30);

// Coils and capacitors.
Assembler.addRecipe(coil * 2, [steelRing, fineCu * 2, mode3], <liquid:molten.plastic> * 36, 320, 30);
Assembler.addRecipe(coil * 4, [ferriteRing, fineCu * 2, mode3], <liquid:molten.plastic> * 36, 320, 30);
Assembler.addRecipe(coil * 4, [steelRing, fineAnnealed * 2, mode3], <liquid:molten.plastic> * 36, 320, 60);
Assembler.addRecipe(coil * 8, [ferriteRing, fineAnnealed * 2, mode3], <liquid:molten.plastic> * 36, 320, 60);
Assembler.addRecipe(capacitor * 8, [film, <gregtech:gt.metaitem.01:29019> * 2, mode3], <liquid:molten.plastic> * 144, 320, 120);
Assembler.addRecipe(capacitor * 12, [film, <gregtech:gt.metaitem.01:29080> * 2, mode3], <liquid:molten.plastic> * 144, 320, 120);

// HV surface-mount parts. IIS already has a cheaper electrum resistor route.
var smdResistor = <gregtech:gt.metaitem.03:32011>;
var smdDiode = <gregtech:gt.metaitem.03:32016>;
var smdTransistor = <gregtech:gt.metaitem.03:32018>;
var smdCapacitor = <gregtech:gt.metaitem.03:32020>;
var galliumFoil = <gregtech:gt.metaitem.01:29037>;
var silicone = <gregtech:gt.metaitem.01:29471>;
var pvc = <gregtech:gt.metaitem.01:29649>;
var aluminium = <gregtech:gt.metaitem.01:29019>;
var tantalum = <gregtech:gt.metaitem.01:29080>;

Assembler.addRecipe(smdResistor * 32, [<gregtech:gt.metaitem.01:2010>, fineTa * 4, mode3], <liquid:molten.plastic> * 288, 160, 480);
Assembler.addRecipe(smdDiode * 64, [<gregtech:gt.metaitem.02:19085> * 16, <gregtech:gt.metaitem.01:2980>, mode3], <liquid:molten.plastic> * 576, 600, 480);
Assembler.addRecipe(smdTransistor * 16, [galliumFoil, fineAnnealed * 8, mode3], <liquid:molten.plastic> * 288, 160, 480);
Assembler.addRecipe(smdTransistor * 32, [galliumFoil, fineTa * 8, mode3], <liquid:molten.plastic> * 288, 160, 480);
Assembler.addRecipe(smdCapacitor * 16, [silicone * 2, aluminium * 2, mode3], <liquid:molten.plastic> * 144, 160, 480);
Assembler.addRecipe(smdCapacitor * 24, [pvc * 4, aluminium * 2, mode3], <liquid:molten.plastic> * 144, 160, 480);
Assembler.addRecipe(smdCapacitor * 32, [silicone * 2, tantalum * 2, mode3], <liquid:molten.plastic> * 144, 160, 480);
