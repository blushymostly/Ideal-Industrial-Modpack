// Let Et Futurum's 15 colour-specific recipes match before the vanilla fallback.
// Keep shapeless dye recipes and allow mixed wool to produce a red bed.
recipes.removeShaped(<minecraft:bed>, [
    [<minecraft:wool:*>, <minecraft:wool:*>, <minecraft:wool:*>],
    [<ore:plankWood>, <ore:plankWood>, <ore:plankWood>]
]);
recipes.addShaped(<minecraft:bed>, [
    [<minecraft:wool:*>, <minecraft:wool:*>, <minecraft:wool:*>],
    [<ore:plankWood>, <ore:plankWood>, <ore:plankWood>]
]);
