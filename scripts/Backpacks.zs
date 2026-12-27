// IIS 1.19.17. Only fresh parts go into the Assembler. Upgrade on a crafting
// grid so the recipe function can carry the actual input stack's NBT forward.
import minetweaker.item.IIngredient;
import minetweaker.item.IItemStack;
import mods.gregtech.Assembler;

val hide = <minecraft:leather>;
val thread = <minecraft:string>;
val treated = <Backpack:tannedLeather>;
val bound = <Backpack:boundLeather>;
val steel = <ore:plateSteel>;
val rubber = <ore:plateRubber>;
val screws = <ore:screwSteel>;
val ring = <ore:ringSteel>;
val driver = <ore:craftingToolScrewdriver>;
val knife = <ore:craftingToolKnife>;
val hammer = <ore:craftingToolHardHammer>;
val motor = <gregtech:gt.metaitem.01:32600>;
val circuit = <ore:circuitBasic>;
val tank = <adventurebackpack:backpackComponent:2>;
val roll = <adventurebackpack:backpackComponent:1>;
val engine = <adventurebackpack:backpackComponent:5>;
val rotor = <adventurebackpack:backpackComponent:6>;
val nozzle = <adventurebackpack:backpackComponent:3>;
val standard = <adventurebackpack:adventureBackpack:0>;

function upgrade(out as IItemStack, grid as IIngredient[][]) {
    recipes.addShaped(out, grid, function(result, inputs, info) {
        return result.withTag(inputs.bag.tag);
    });
}

// Keep the furnace tanning step and shapeless recolouring.
recipes.removeShaped(bound);
recipes.addShaped(bound, [[thread, knife, thread], [hide, thread, hide], [thread, thread, thread]]);
Assembler.addRecipe(bound, [hide * 2, thread * 6], null, 60, 16);

function sizes(small as IItemStack, medium as IItemStack, large as IItemStack, dye as IIngredient) {
    recipes.removeShaped(small);
    recipes.addShaped(small, [
        [<ore:ringBronze>, <minecraft:string>, <ore:ringBronze>],
        [<minecraft:leather>, dye, <minecraft:leather>],
        [<minecraft:leather>, <ore:craftingToolKnife>, <minecraft:leather>]
    ]);
    upgrade(medium, [
        [<ore:ringSteel>, <Backpack:tannedLeather>, <ore:ringSteel>],
        [<ore:screwSteel>, small.marked("bag"), <ore:screwSteel>],
        [<Backpack:tannedLeather>, <ore:craftingToolScrewdriver>, <Backpack:tannedLeather>]
    ]);
    upgrade(large, [
        [<ore:plateSteel>, <gregtech:gt.metaitem.01:32600>, <ore:plateSteel>],
        [<ore:plateRubber>, medium.marked("bag"), <ore:plateRubber>],
        [<Backpack:tannedLeather>, <ore:craftingToolScrewdriver>, <Backpack:tannedLeather>]
    ]);
}

sizes(<Backpack:backpack:0>, <Backpack:backpack:100>, <Backpack:backpack:200>, null);
sizes(<Backpack:backpack:1>, <Backpack:backpack:101>, <Backpack:backpack:201>, <ore:dyeBlack>);
sizes(<Backpack:backpack:2>, <Backpack:backpack:102>, <Backpack:backpack:202>, <ore:dyeRed>);
sizes(<Backpack:backpack:3>, <Backpack:backpack:103>, <Backpack:backpack:203>, <ore:dyeGreen>);
sizes(<Backpack:backpack:4>, <Backpack:backpack:104>, <Backpack:backpack:204>, <ore:dyeBrown>);
sizes(<Backpack:backpack:5>, <Backpack:backpack:105>, <Backpack:backpack:205>, <ore:dyeBlue>);
sizes(<Backpack:backpack:6>, <Backpack:backpack:106>, <Backpack:backpack:206>, <ore:dyePurple>);
sizes(<Backpack:backpack:7>, <Backpack:backpack:107>, <Backpack:backpack:207>, <ore:dyeCyan>);
sizes(<Backpack:backpack:8>, <Backpack:backpack:108>, <Backpack:backpack:208>, <ore:dyeLightGray>);
sizes(<Backpack:backpack:9>, <Backpack:backpack:109>, <Backpack:backpack:209>, <ore:dyeGray>);
sizes(<Backpack:backpack:10>, <Backpack:backpack:110>, <Backpack:backpack:210>, <ore:dyePink>);
sizes(<Backpack:backpack:11>, <Backpack:backpack:111>, <Backpack:backpack:211>, <ore:dyeLime>);
sizes(<Backpack:backpack:12>, <Backpack:backpack:112>, <Backpack:backpack:212>, <ore:dyeYellow>);
sizes(<Backpack:backpack:13>, <Backpack:backpack:113>, <Backpack:backpack:213>, <ore:dyeLightBlue>);
sizes(<Backpack:backpack:14>, <Backpack:backpack:114>, <Backpack:backpack:214>, <ore:dyeMagenta>);
sizes(<Backpack:backpack:15>, <Backpack:backpack:115>, <Backpack:backpack:215>, <ore:dyeOrange>);
sizes(<Backpack:backpack:16>, <Backpack:backpack:116>, <Backpack:backpack:216>, <ore:dyeWhite>);

val bench = <Backpack:workbenchbackpack:17>;
val bigBench = <Backpack:workbenchbackpack:217>;
recipes.removeShaped(bench);
recipes.removeShaped(bigBench);
upgrade(bench, [[screws, <minecraft:crafting_table>, screws], [steel, <Backpack:backpack:0>.marked("bag"), steel], [hammer, ring, driver]]);
upgrade(bigBench, [[screws, <minecraft:crafting_table>, screws], [motor, <Backpack:backpack:200>.marked("bag"), motor], [hammer, circuit, driver]]);
// The Ender storage is a different inventory. Never consume a normal bag here.
recipes.removeShaped(<Backpack:backpack:31999>);
recipes.addShaped(<Backpack:backpack:31999>, [[treated, <ore:circuitGood>, treated], [<ore:plateAluminium>, <minecraft:ender_chest>, <ore:plateAluminium>], [ring, <minecraft:ender_pearl>, ring]]);

recipes.removeShaped(roll);
recipes.addShaped(roll, [[thread, <minecraft:wool:*>, thread], [<minecraft:carpet:*>, <minecraft:carpet:*>, <minecraft:carpet:*>], [hide, knife, hide]]);
recipes.removeShaped(tank);
recipes.addShaped(tank, [[steel, ring, steel], [<minecraft:glass>, hammer, <minecraft:glass>], [steel, rubber, steel]]);
Assembler.addRecipe(tank, [<gregtech:gt.metaitem.01:17305> * 4, <minecraft:glass> * 2, <ore:ringSteel>, <ore:plateRubber>], null, 100, 24);
recipes.removeShaped(nozzle);
recipes.addShaped(nozzle, [[screws, ring, screws], [steel, <minecraft:bucket>, steel], [hammer, rubber, driver]]);
recipes.removeShaped(<adventurebackpack:backpackHose>);
recipes.addShaped(<adventurebackpack:backpackHose>, [[nozzle, rubber, ring], [null, driver, rubber], [null, null, ring]]);
recipes.removeShaped(engine);
recipes.addShaped(engine, [[steel, circuit, steel], [motor, <minecraft:cauldron>, motor], [screws, <minecraft:furnace>, screws]]);
recipes.removeShaped(rotor);
recipes.addShaped(rotor, [[steel, steel, steel], [hammer, ring, driver], [null, screws, null]]);
recipes.removeShaped(<adventurebackpack:copterPack>);
recipes.addShaped(<adventurebackpack:copterPack>.withTag({wearableData: {inventory: []}}), [[rotor, <ore:circuitGood>, rotor], [tank, engine, tank], [<ore:plateAluminium>, <gregtech:gt.metaitem.01:32601>, <ore:plateAluminium>]]);
recipes.removeShaped(<adventurebackpack:coalJetpack>);
recipes.addShaped(<adventurebackpack:coalJetpack>.withTag({wearableData: {inventory: []}}), [[steel, circuit, steel], [tank, engine, tank], [motor, steel, motor]]);

// Replace the mod's shaped recipes before adding any specialised output.
recipes.removeShaped(<adventurebackpack:adventureBackpack:*>);
recipes.addShaped(standard.withTag({wearableData: {type: 0 as byte, inventory: []}}), [
    [treated, <ore:plateGold>, treated], [tank, <minecraft:chest>, tank], [ring, roll, ring]
]);

function variant(out as IItemStack, tier as IIngredient, emblem as IIngredient) {
    recipes.addShaped(out.withTag({wearableData: {type: out.damage as byte, inventory: []}}), [
        [<ore:screwSteel>, emblem, <ore:screwSteel>],
        [tier, <adventurebackpack:adventureBackpack:0>.marked("bag"), tier],
        [<ore:craftingToolHardHammer>, <Backpack:tannedLeather>, <ore:craftingToolScrewdriver>]
    ], function(result, inputs, info) {
        val old = result.tag.update(inputs.bag.tag);
        return result.withTag(old.update({wearableData: old.wearableData.update({type: result.damage as byte})}));
    });
}

// Steel
variant(<adventurebackpack:adventureBackpack:3>, <ore:ringSteel>, <ore:dyeBlack>); // BLACK
variant(<adventurebackpack:adventureBackpack:14>, <ore:ringSteel>, <ore:dyeBlue>); // BLUE
variant(<adventurebackpack:adventureBackpack:16>, <ore:ringSteel>, <ore:dyeBrown>); // BROWN
variant(<adventurebackpack:adventureBackpack:21>, <ore:ringSteel>, <ore:dyeCyan>); // CYAN
variant(<adventurebackpack:adventureBackpack:31>, <ore:ringSteel>, <ore:dyeGray>); // GRAY
variant(<adventurebackpack:adventureBackpack:32>, <ore:ringSteel>, <ore:dyeGreen>); // GREEN
variant(<adventurebackpack:adventureBackpack:36>, <ore:ringSteel>, <ore:dyeLightBlue>); // LIGHT_BLUE
variant(<adventurebackpack:adventureBackpack:38>, <ore:ringSteel>, <ore:dyeLightGray>); // LIGHT_GRAY
variant(<adventurebackpack:adventureBackpack:39>, <ore:ringSteel>, <ore:dyeLime>); // LIME
variant(<adventurebackpack:adventureBackpack:40>, <ore:ringSteel>, <ore:dyeMagenta>); // MAGENTA
variant(<adventurebackpack:adventureBackpack:49>, <ore:ringSteel>, <ore:dyeOrange>); // ORANGE
variant(<adventurebackpack:adventureBackpack:52>, <ore:ringSteel>, <ore:dyePink>); // PINK
variant(<adventurebackpack:adventureBackpack:55>, <ore:ringSteel>, <ore:dyePurple>); // PURPLE
variant(<adventurebackpack:adventureBackpack:58>, <ore:ringSteel>, <ore:dyeRed>); // RED
variant(<adventurebackpack:adventureBackpack:72>, <ore:ringSteel>, <ore:dyeWhite>); // WHITE
variant(<adventurebackpack:adventureBackpack:74>, <ore:ringSteel>, <ore:dyeYellow>); // YELLOW

// LV
variant(<adventurebackpack:adventureBackpack:15>, motor, <minecraft:bookshelf>); // BOOKSHELF
variant(<adventurebackpack:adventureBackpack:43>, motor, <minecraft:brown_mushroom>); // BROWN_MUSHROOM
variant(<adventurebackpack:adventureBackpack:18>, motor, <minecraft:cake>); // CAKE
variant(<adventurebackpack:adventureBackpack:5>, motor, <minecraft:carrot>); // CARROT
variant(<adventurebackpack:adventureBackpack:19>, motor, <minecraft:chest>); // CHEST
variant(<adventurebackpack:adventureBackpack:6>, motor, <minecraft:coal_block>); // COAL
variant(<adventurebackpack:adventureBackpack:20>, motor, <minecraft:cookie>); // COOKIE
variant(<adventurebackpack:adventureBackpack:7>, motor, <minecraft:diamond>); // DIAMOND
variant(<adventurebackpack:adventureBackpack:23>, motor, <minecraft:egg>); // EGG
variant(<adventurebackpack:adventureBackpack:8>, motor, <minecraft:emerald>); // EMERALD
variant(<adventurebackpack:adventureBackpack:37>, motor, <minecraft:glowstone>); // GLOWSTONE
variant(<adventurebackpack:adventureBackpack:9>, motor, <minecraft:gold_block>); // GOLD
variant(<adventurebackpack:adventureBackpack:33>, motor, <minecraft:hay_block>); // HAYBALE
variant(<adventurebackpack:adventureBackpack:34>, motor, <minecraft:saddle>); // HORSE
variant(<adventurebackpack:adventureBackpack:10>, motor, <minecraft:iron_block>); // IRON
variant(<adventurebackpack:adventureBackpack:12>, motor, <minecraft:lapis_block>); // LAPIS
variant(<adventurebackpack:adventureBackpack:35>, motor, <minecraft:leather>); // LEATHER
variant(<adventurebackpack:adventureBackpack:50>, motor, <minecraft:grass>); // OVERWORLD
variant(<adventurebackpack:adventureBackpack:53>, motor, <minecraft:porkchop>); // PIG
variant(<adventurebackpack:adventureBackpack:54>, motor, <minecraft:pumpkin>); // PUMPKIN
variant(<adventurebackpack:adventureBackpack:56>, motor, <minecraft:quartz_block>); // QUARTZ
variant(<adventurebackpack:adventureBackpack:13>, motor, <minecraft:redstone_block>); // REDSTONE
variant(<adventurebackpack:adventureBackpack:44>, motor, <minecraft:red_mushroom>); // RED_MUSHROOM
variant(<adventurebackpack:adventureBackpack:59>, motor, <minecraft:sandstone>); // SANDSTONE
variant(<adventurebackpack:adventureBackpack:60>, motor, <minecraft:wool>); // SHEEP
variant(<adventurebackpack:adventureBackpack:65>, motor, <minecraft:bone>); // SKELETON
variant(<adventurebackpack:adventureBackpack:68>, motor, <minecraft:snow>); // SNOW
variant(<adventurebackpack:adventureBackpack:69>, motor, <minecraft:spider_eye>); // SPIDER
variant(<adventurebackpack:adventureBackpack:75>, motor, <minecraft:rotten_flesh>); // ZOMBIE

// MV
variant(<adventurebackpack:adventureBackpack:2>, <gregtech:gt.metaitem.01:32601>, <minecraft:fermented_spider_eye>); // BAT
variant(<adventurebackpack:adventureBackpack:17>, <gregtech:gt.metaitem.01:32601>, <minecraft:cactus>); // CACTUS
variant(<adventurebackpack:adventureBackpack:28>, <gregtech:gt.metaitem.01:32601>, <minecraft:feather>); // CHICKEN
variant(<adventurebackpack:adventureBackpack:1>, <gregtech:gt.metaitem.01:32601>, <minecraft:beef>); // COW
variant(<adventurebackpack:adventureBackpack:64>, <gregtech:gt.metaitem.01:32601>, <minecraft:gunpowder>); // CREEPER
variant(<adventurebackpack:adventureBackpack:11>, <gregtech:gt.metaitem.01:32601>, <minecraft:iron_block>); // IRON_GOLEM
variant(<adventurebackpack:adventureBackpack:41>, <gregtech:gt.metaitem.01:32601>, <minecraft:magma_cream>); // MAGMA_CUBE
variant(<adventurebackpack:adventureBackpack:42>, <gregtech:gt.metaitem.01:32601>, <minecraft:melon_block>); // MELON
variant(<adventurebackpack:adventureBackpack:45>, <gregtech:gt.metaitem.01:32601>, <minecraft:mushroom_stew>); // MOOSHROOM
variant(<adventurebackpack:adventureBackpack:46>, <gregtech:gt.metaitem.01:32601>, <minecraft:nether_brick>); // NETHER
variant(<adventurebackpack:adventureBackpack:48>, <gregtech:gt.metaitem.01:32601>, <minecraft:obsidian>); // OBSIDIAN
variant(<adventurebackpack:adventureBackpack:29>, <gregtech:gt.metaitem.01:32601>, <minecraft:fish>); // OCELOT
variant(<adventurebackpack:adventureBackpack:51>, <gregtech:gt.metaitem.01:32601>, <minecraft:golden_sword>); // PIGMAN
variant(<adventurebackpack:adventureBackpack:61>, <gregtech:gt.metaitem.01:32601>, <minecraft:stonebrick>); // SILVERFISH
variant(<adventurebackpack:adventureBackpack:67>, <gregtech:gt.metaitem.01:32601>, <minecraft:slime_ball>); // SLIME
variant(<adventurebackpack:adventureBackpack:70>, <gregtech:gt.metaitem.01:32601>, <minecraft:sponge>); // SPONGE
variant(<adventurebackpack:adventureBackpack:62>, <gregtech:gt.metaitem.01:32601>, <minecraft:dye>); // SQUID
variant(<adventurebackpack:adventureBackpack:63>, <gregtech:gt.metaitem.01:32601>, <minecraft:double_plant>); // SUNFLOWER
variant(<adventurebackpack:adventureBackpack:71>, <gregtech:gt.metaitem.01:32601>, <minecraft:emerald_block>); // VILLAGER
variant(<adventurebackpack:adventureBackpack:73>, <gregtech:gt.metaitem.01:32601>, <minecraft:bone>); // WOLF

// HV
variant(<adventurebackpack:adventureBackpack:4>, <gregtech:gt.metaitem.01:32602>, <minecraft:blaze_rod>); // BLAZE
variant(<adventurebackpack:adventureBackpack:24>, <gregtech:gt.metaitem.01:32602>, <minecraft:redstone_block>); // ELECTRIC
variant(<adventurebackpack:adventureBackpack:27>, <gregtech:gt.metaitem.01:32602>, <minecraft:end_stone>); // END
variant(<adventurebackpack:adventureBackpack:26>, <gregtech:gt.metaitem.01:32602>, <minecraft:ender_eye>); // ENDERMAN
variant(<adventurebackpack:adventureBackpack:30>, <gregtech:gt.metaitem.01:32602>, <minecraft:ghast_tear>); // GHAST
variant(<adventurebackpack:adventureBackpack:76>, <gregtech:gt.metaitem.01:32602>, <appliedenergistics2:tile.BlockInterface>); // MODDED_NETWORK
variant(<adventurebackpack:adventureBackpack:57>, <gregtech:gt.metaitem.01:32602>, <minecraft:golden_apple>); // RAINBOW
variant(<adventurebackpack:adventureBackpack:66>, <gregtech:gt.metaitem.01:32602>, <minecraft:skull:1>); // WITHER_SKELETON

// EV
variant(<adventurebackpack:adventureBackpack:25>, <gregtech:gt.metaitem.01:32603>, <minecraft:diamond_block>); // DELUXE
variant(<adventurebackpack:adventureBackpack:22>, <gregtech:gt.metaitem.01:32603>, <minecraft:dragon_egg>); // DRAGON
variant(<adventurebackpack:adventureBackpack:47>, <gregtech:gt.metaitem.01:32603>, <minecraft:nether_star>); // WITHER
