/*

<gregtech:gt.metaitem.01:29054>	FoilSilver
<gregtech:gt.metaitem.01:29033>	FoilCobalt
<gregtech:gt.metaitem.01:29090>	FoilBismut
<gregtech:gt.metaitem.01:17368>	Electrical Steel Plate

<gregtech:gt.metaitem.01:20035> plateQuadrupleCopper
<gregtech:gt.metaitem.01:20086>	plateQuadrupleGold
<gregtech:gt.metaitem.01:20089> plateQuadrupleLead

<gregtech:gt.metaitem.02:21019> RotorAluminium

<gregtech:gt.metaitem.01:2941>

*/

// Storage blocks are excluded from GT inventory unification. Keep the GT compression routes.
recipes.remove(<Forestry:resourceStorage:3>);
recipes.remove(<IC2:blockMetal:2>);
recipes.remove(<Railcraft:cube:2>);
recipes.remove(<Railcraft:cube:9>);
recipes.remove(<Railcraft:cube:10>);
recipes.remove(<Railcraft:cube:11>);

// ProjectRed also supplies an independent ruby unpacking recipe.
recipes.remove(<ProjRed|Core:projectred.core.part:37>);
