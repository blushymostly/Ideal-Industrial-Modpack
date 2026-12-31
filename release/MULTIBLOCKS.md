# Мультиблоки ИИС 1.19.18 и GTNH 2.9.3

Проверка проведена на сервере ИИС с GregTech iis.54 и IdealIndustrialCoreMod 0.1.5. В двух главах 144 уникальных задания, включая 140 из реестра GTNH. Шесть из них встречаются в обеих главах. В их числе два задания ИИС — обрабатывающий массив (202, контроллер 32104) и улучшенный обрабатывающий массив (206, контроллер 32103). В каждой главе они используют исходные требования и общий прогресс.

В таблице указаны номера контроллеров GregTech и ID заданий ИИС. Для машин проверены регистрация, ограничения ИИС и наличие выхода в рецептах верстака или GregTech. На отдельном сервере проверены структуры термального котла, теплицы, промышленной фермы и YOTTank. Котёл выдал пар и пахоэхоэ, теплица обработала обычную пшеницу и морковь. Ферма MV приняла пакет CropsNH, выдала пшеницу и вернула пакет при выгрузке. Для YOTTank проверены объёмы 9 и 18 млн мБ и восстановление жидкости из NBT после перезапуска. Для остальных предметов пометка «Проверить компоненты» означает, что не для каждого компонента найден рецепт в этих двух источниках.

В Mass Processing доступны 68 предметных целей GTNH, 8 вводных заданий и 2 задания ИИС по подаче пара и передаче предметов (1946 и 1947). В Multiblock Goals доступны 61 предметная цель и 7 вводных. Ещё 97 заданий находятся в отдельном наборе разработчика. Состав шести новых заданий ИИС записан в iisRequirements.

[Реестр GTNH](multiblocks-293.json) содержит исходные количества деталей и расположение заданий. Отдельная паровая глава удалена. Все её цели сохранили свои идентификаторы.

Для восьми поздних контроллеров и четырёх ступеней электромагнитов добавлены рецепты сборочной линии с исследованием. В ИИС предел напряжения UV, поэтому последние ступени отличаются от GTNH. В рецептах корпусов и контроллеров недоступные сплавы заменены доступными на соответствующем этапе. Доступность рецепта в реестре не гарантирует прохождение всей производственной цепочки.

## Корпуса массовой переработки

За основу взяты рецепты GregTech 5.09.54.279 и HorizonsCoreMod 2.9.108 из GTNH 2.9.3. Сравнение относится к корпусам и деталям конструкций. Рецепты контроллеров остаются отдельными.

| Деталь | Рецепт в ИИС |
|---|---|
| Укреплённый деревянный корпус | Как в GTNH. Сборщик, 6 пластин пропитанной древесины и рама из нержавеющей стали, 15 EU/t, 50 тиков, выход 1. |
| Корпус и решётка промышленного сита, корпуса мойки, пресса и проволочной фабрики, формовочное ядро | Восстановлены штатные рецепты GregTech и GT++. Для мойки используется Grisium, который в исходниках называется LEAGRISIUM. |
| Два корпуса экструдера | Как в GTNH. Сборщик HV, схема 1, по 10 секунд. |
| Корпус и радиатор массового затвердителя | Как в GTNH. Пластины Inconel 792 и Talonite, рама Watertight Steel. Из одного корпуса, насоса IV и семи пластин Grisium получаются два радиатора. |
| Корпус и трубный корпус компрессора | Как в GTNH. Пластины и малые трубы Incoloy 903. |
| Корпус и решётка Spinmatron | Как в GTNH. Корпус центрифуги с шестью пластинами HDCS и решётка сита с шестью стержнями обогащённого накадаха соответственно. |
| Воздухозаборник и турбинный корпус фильтра | Железные решётки вместо стальных прутьев HorizonsCoreMod. Доступны верстак и сборщик. |
| Изолированный трубный корпус | Фольга из ПТФЭ и алюминиевые кольца вместо слюдяной изоляции и опорных колец из оксида алюминия. |
| Улучшенный вакуумный корпус | Два гелиевых охладителя вместо пары гелий и NaK. Материалы рамы, пластин и шестерён сохранены. |
| Корпус холодильника и охлаждающий канал | Для охлаждения используются азот и гелий. Корпус изготавливается в прецизионном сборщике, канал в сборщике LuV. |
| Корпус экзотермической печи | Титановая деталь и обычный накадах вместо незеритовой детали и призматического накадаха. |
| Вакуумная печь и рама массового производства | Вместо Energy Crystal используются расплав вольфрамостали для печи и электрумовые болты для рамы. Для печи нужны шестерни Incoloy MA956, для рамы — расплав вольфрамостали. |
| Базовый корпус прецизионного сборщика | Двойной кабель из ванадия и галлия вместо осмиридиевого. Выход 2 за 40 секунд в сборщике IV. |
| Удерживающий корпус производства материи | Рецепт ИИС на основе корпуса фабрикатора материи, накадахового сплава и генератора поля ZPM. |

## Доступные цели (125)

| Глава | Цель | Предмет или машина | ID задания | Состояние |
|---|---|---|---:|---|
| Multiblock Goals | Промышленная теплица | Extreme Industrial Greenhouse · 12792 | 2726 | Есть рецепт |
| Multiblock Goals | Хранилище YOTTank | YOTTank · 32014 | 2778 | Есть рецепт |
| Multiblock Goals | Термальный котёл | Thermal Boiler · 15557 | 2809 | Есть рецепт |
| Multiblock Goals | Ящик для инструментов | IC2:itemToolbox@0 | 2681 | Есть рецепт |
| Multiblock Goals | Адсорбционный фильтр | gregtech:AdsorptionFilter@0 | 2684 | Есть рецепт |
| Multiblock Goals | Водоснабжение | Railcraft:machine.alpha@14 | 2807 | Есть рецепт |
| Multiblock Goals | Промышленная ферма | Industrial Farm · 28055 | 2836 | Есть рецепт |
| Mass Processing | Генератор булыжника Boldarnator | Boldarnator · 15556 | 2601 | Есть рецепт |
| Mass Processing | Улучшенная сборочная линия | Advanced Assembly Line · 13532 | 2602 | Есть рецепт |
| Mass Processing | Промышленный автоклав | Industrial Autoclave · 687 | 2603 | Есть рецепт |
| Mass Processing | Мегахимический реактор | Mega Chemical Reactor · 15515 | 2605 | Есть рецепт |
| Mass Processing | Промышленная дуговая печь | Industrial Arc Furnace · 15548 | 2606 | Есть рецепт |
| Mass Processing | Ректификационная колонна Dangote | Dangote Distillus · 31021 | 2610 | Есть рецепт |
| Mass Processing | Промышленный упаковщик | Amazon Warehousing Depot · 15513 | 2611 | Есть рецепт |
| Mass Processing | Большая пивоварня | Big Barrel Brewery · 3011 | 2612 | Есть рецепт |
| Mass Processing | Консервный завод TurboCan Pro | TurboCan Pro · 360 | 2614 | Есть рецепт |
| Mass Processing | Линия сборки микросхем | Circuit Assembly Line · 12735 | 2615 | Есть рецепт |
| Mass Processing | Электрический имплозионный компрессор | Electric Implosion Compressor · 15563 | 2616 | Есть рецепт |
| Mass Processing | Улучшенный имплозионный компрессор | Density^2 · 15547 | 2617 | Есть рецепт |
| Mass Processing | Мегаустановка крекинга | Mega Oil Cracker · 15569 | 2618 | Есть рецепт |
| Mass Processing | Большая термоцентрифуга | Large Thermal Refinery · 15538 | 2619 | Есть рецепт |
| Mass Processing | Рыбный порт Чжухай | Zhuhai Fishing Port · 15544 | 2620 | Есть рецепт |
| Mass Processing | Массовый затвердитель | Mass Solidifier · 368 | 2624 | Есть рецепт |
| Mass Processing | Эндотермический холодильник | Endothermic Fridge · 15518 | 2625 | Есть рецепт |
| Mass Processing | Криогенная морозильная камера | Cryogenic Freezer · 15565 | 2626 | Есть рецепт |
| Mass Processing | Доменная печь Volcanus | Volcanus · 963 | 2627 | Есть рецепт |
| Mass Processing | Плавильня Zyngen | Zyngen · 31023 | 2631 | Есть рецепт |
| Mass Processing | Промышленный 3D-копир | Industrial 3D Copying Machine · 15554 | 2632 | Есть рецепт |
| Mass Processing | Промышленная коксовая печь | Industrial Coke Oven · 15543 | 2633 | Есть рецепт |
| Mass Processing | Промышленный кузнечный молот | Industrial Sledgehammer · 15555 | 2634 | Есть рецепт |
| Обе | Комплекс переработки руды | Integrated Ore Factory · 15564 | 2636 | Есть рецепт |
| Mass Processing | Линия нанесения покрытий L.A.T.E.X. | L.A.T.E.X. · 15752 | 2637 | Есть рецепт |
| Mass Processing | Производство материи | Matter Fabrication CPU · 799 | 2639 | Есть рецепт |
| Mass Processing | Мегаплавильня сплавов | Mega Alloy Blast Smelter · 31150 | 2640 | Есть рецепт |
| Mass Processing | Экзотермическая печь | Exothermic Hearth · 15517 | 2644 | Есть рецепт |
| Обе | Прецизионный сборщик | Precise Auto-Assembler MT-3662 · 32018 | 2649 | Есть рецепт |
| Mass Processing | Большой автоматический сборщик | Large Scale Auto-Assembler v1.01 · 876 | 2651 | Есть рецепт |
| Mass Processing | Центрифуга Spinmatron-2737 | Spinmatron-2737 · 1033 | 2657 | Есть рецепт |
| Mass Processing | Промышленный экстрактор | Dissection Apparatus · 3010 | 2664 | Есть рецепт |
| Mass Processing | Промышленный нагреватель жидкостей | Thermic Heating Device · 31077 | 2667 | Есть рецепт |
| Mass Processing | Промышленная химическая ванна | Industrial Chemical Bath · 15551 | 2668 | Есть рецепт |
| Mass Processing | Мегаколонна ректификации | Mega Distillation Tower · 15516 | 2669 | Есть рецепт |
| Mass Processing | Большой электрический компрессор | Large Electric Compressor · 3005 | 2670 | Есть рецепт |
| Обе | Вакуумная печь Utupu-Tanuri | Utupu-Tanuri · 995 | 2671 | Есть рецепт |
| Mass Processing | Дубликатор элементов | Elemental Duplicator · 31050 | 2672 | Есть рецепт |
| Mass Processing | Промышленный электромагнитный сепаратор | Magnetic Flux Exhibitor · 358 | 2674 | Есть рецепт |
| Mass Processing | Улучшение дробилки до T2 | miscutils:MU-metaitem.01@32152 | 2663 | Есть рецепт |
| Mass Processing | Паровая центрифуга | Steam Separator · 31080 | 1953 | Есть рецепт |
| Mass Processing | Симулятор роста деревьев | Tree Growth Simulator · 15541 | 2214 | Есть рецепт |
| Mass Processing | Промышленный смеситель | Industrial Mixing Machine · 15566 | 2523 | Есть рецепт |
| Mass Processing | Промышленный гибочный станок | Industrial Bending Machine · 15553 | 2197 | Есть рецепт |
| Mass Processing | Промышленный режущий станок | Industrial Cutting Factory · 15540 | 2522 | Есть рецепт |
| Mass Processing | Большой химический реактор | Large Chemical Reactor · 1169 | 529 | Есть рецепт |
| Mass Processing | Лазерный гравировщик | Hyper-Intensity Laser Engraver · 3004 | 2525 | Есть рецепт |
| Mass Processing | Большой жидкостный экстрактор | Large Fluid Extractor · 2730 | 2215 | Есть рецепт |
| Mass Processing | Промышленная дробилка | Industrial Maceration Stack · 15539 | 2520 | Есть рецепт |
| Mass Processing | Промышленная центрифуга | Industrial Centrifuge · 15512 | 2213 | Есть рецепт |
| Mass Processing | Большой молекулярный сборщик | Large Molecular Assembler · 14101 | 2188 | Есть рецепт |
| Mass Processing | Доменная плавильня сплавов | Alloy Blast Smelter · 810 | 2641 | Есть рецепт |
| Mass Processing | Паровой компрессор | Steam Squasher · 31078 | 1951 | Есть рецепт |
| Mass Processing | Промышленный экструдер | Industrial Extrusion Machine · 15549 | 2201 | Есть рецепт |
| Mass Processing | Паровая рудомойка | Steam Purifier · 31082 | 1949 | Есть рецепт |
| Mass Processing | Промышленный токарный станок | Industrial Precision Lathe · 686 | 2200 | Есть рецепт |
| Mass Processing | Большое сито | Large Sifter · 15542 | 2194 | Есть рецепт |
| Mass Processing | Многоблочная печь | Multi Smelter · 1003 | 1775 | Есть рецепт |
| Обе | Паровая печь | Steam Hearth · 31087 | 1954 | Есть рецепт |
| Mass Processing | Промышленный проволочный станок | Industrial Wire Factory · 15511 | 2199 | Есть рецепт |
| Mass Processing | Паровой смеситель | Steam Blender · 31084 | 1952 | Есть рецепт |
| Mass Processing | Паровая печь сплавов | Steam Fuser · 31086 | 1955 | Есть рецепт |
| Mass Processing | Паровой кузнечный молот | Steam Presser · 31083 | 1950 | Есть рецепт |
| Mass Processing | Паровая дробилка | Steam Grinder · 31041 | 1948 | Есть рецепт |
| Mass Processing | Промышленный формовочный пресс | Industrial Forming Press · 15552 | 2521 | Есть рецепт |
| Mass Processing | Промышленная рудомойка | Ore Washing Plant · 15550 | 2195 | Есть рецепт |
| Mass Processing | Ректификационная колонна | Distillation Tower · 1126 | 334 | Есть рецепт |
| Mass Processing | Промышленный электролизёр | Industrial Electrolyzer · 15514 | 2524 | Есть рецепт |
| Multiblock Goals | Удвоение выплавки стали | Bricked Blast Furnace · 140 | 2676 | Есть рецепт |
| Multiblock Goals | Четырёхкратная выплавка стали | Bricked Blast Furnace · 140 | 2677 | Есть рецепт |
| Multiblock Goals | Сканер механизмов | A Very Useful Scanner | 2682 | Есть рецепт |
| Multiblock Goals | Сборка многоблоков | Advanced MB Construction | 2685 | Есть рецепт |
| Multiblock Goals | Очиститель воздуха | Electric Air Filter T1 · 12020 | 2192 | Есть рецепт |
| Multiblock Goals | Побочный продукт | An Unexpected Bonus | 2689 | Есть рецепт |
| Multiblock Goals | Сборочная линия | Assembly Line · 1170 | 26 | Есть рецепт |
| Multiblock Goals | Вакуумная морозильная камера | Vacuum Freezer · 1002 | 277 | Есть рецепт |
| Multiblock Goals | Автоматизация I | Large Bronze Fluid Pipe · 5123 | 2692 | Есть рецепт |
| Multiblock Goals | Автоматизация II | Automation, Tier 2 | 2693 | Есть рецепт |
| Multiblock Goals | Обслуживание механизмов | Better Than Duct Tape | 2697 | Есть рецепт |
| Multiblock Goals | Чистая комната | Cleanroom Controller · 1172 | 252 | Есть рецепт |
| Multiblock Goals | Имплозионный компрессор | Implosion Compressor · 1001 | 372 | Есть рецепт |
| Multiblock Goals | Люки доступа к данным | Data Access Hatch · 145 | 126 | Есть рецепт |
| Multiblock Goals | Паровой водяной насос | Water Pump · 31085 | 2709 | Есть рецепт |
| Multiblock Goals | Мониторинг доменной печи | EBF Info | 2719 | Есть рецепт |
| Multiblock Goals | Электрическая доменная печь | Electric Blast Furnace · 1000 | 114 | Есть рецепт |
| Multiblock Goals | Большой вольфрамостальной котёл | Large Tungstensteel Boiler · 15532 | 1780 | Есть рецепт |
| Multiblock Goals | Тринитрат глицерина | Glyceryl Trini...... What? | 2731 | Есть рецепт |
| Multiblock Goals | Катушки HSS-G | HSS-G Coil Upgrade | 2733 | Есть рецепт |
| Multiblock Goals | Гелий | Helium is Not Just for Balloons | 2736 | Есть рецепт |
| Multiblock Goals | Бак высокого давления | High-Pressure Boiler Tank | 2738 | Есть рецепт |
| Multiblock Goals | Производство древесного угля | High-Speed Charcoal | 2739 | Есть рецепт |
| Multiblock Goals | Стекло IV | IV Glass | 2746 | Есть рецепт |
| Multiblock Goals | Большой бронзовый котёл | Large Bronze Boiler · 15529 | 754 | Есть рецепт |
| Multiblock Goals | Снижение потерь энергии | Less Power Loss | 2751 | Есть рецепт |
| Multiblock Goals | Установка крекинга | Oil Cracking Unit · 1160 | 1016 | Есть рецепт |
| Multiblock Goals | Топка на жидком топливе | Liquid-Fuelled Firebox | 2755 | Есть рецепт |
| Multiblock Goals | Бак низкого давления | Low-Pressure Boiler Tank | 2756 | Есть рецепт |
| Multiblock Goals | Стекло LuV | LuV Glass | 2757 | Есть рецепт |
| Multiblock Goals | Большой титановый котёл | Large Titanium Boiler · 15531 | 1779 | Есть рецепт |
| Multiblock Goals | Канталовые катушки | More Heat - Kanthal Coil Upgrade | 2761 | Есть рецепт |
| Multiblock Goals | Резервуары Railcraft | Multiblock Tanks... Railcraft Tanks | 2763 | Есть рецепт |
| Multiblock Goals | Катушки из сплава наквадаха | Naquadah Alloy Coil Upgrade | 2768 | Есть рецепт |
| Multiblock Goals | Катушки из наквадаха | Naquadah Coil Upgrade | 2769 | Есть рецепт |
| Multiblock Goals | Нихромовые катушки | Nichrome Coil Upgrade | 2774 | Есть рецепт |
| Multiblock Goals | Пороховые бочки | Powderbarrels | 2786 | Есть рецепт |
| Multiblock Goals | Паровая энергетика Railcraft | Railcraft Steam Power | 2791 | Есть рецепт |
| Multiblock Goals | Большой стальной котёл | Large Steel Boiler · 15530 | 1778 | Есть рецепт |
| Multiblock Goals | Стальные резервуары | Steel Multiblock Tanks | 2797 | Есть рецепт |
| Multiblock Goals | Пиролизная печь | Pyrolyse Oven · 15546 | 533 | Есть рецепт |
| Multiblock Goals | Тротил | TNT | 2804 | Есть рецепт |
| Multiblock Goals | Катушки TPV | TPV Coil Upgrade | 2805 | Есть рецепт |
| Multiblock Goals | Рудная буровая | Ore Drilling Plant · 1158 | 865 | Есть рецепт |
| Multiblock Goals | Нефтяная вышка | Fluid Drilling Rig · 1157 | 1012 | Есть рецепт |
| Multiblock Goals | Кирпичная доменная печь | Bricked Blast Furnace · 140 | 457 | Есть рецепт |
| Multiblock Goals | Стекло UV | UV Glass | 2825 | Есть рецепт |
| Multiblock Goals | Коксовая печь | Coke Oven · 236 | 2829 | Есть рецепт |
| Multiblock Goals | Стекло ZPM | ZPM Glass | 2833 | Есть рецепт |
| Multiblock Goals | Промышленный тротил | iTNT | 2834 | Есть рецепт |

## Вводные задания (15)

| Глава | Цель | Предмет или машина | ID задания | Состояние |
|---|---|---|---:|---|
| Mass Processing | Многоблоки EV | Extreme Voltage Multiblocks | 2623 | Справка |
| Mass Processing | Многоблоки HV | High Voltage Multiblocks | 2628 | Справка |
| Mass Processing | Многоблоки IV | Insane Voltage Multiblocks | 2635 | Справка |
| Mass Processing | Многоблоки UV и выше | Mass Processing at UV and Beyond! | 2642 | Справка |
| Mass Processing | Многоблоки LuV | Mass Processing in LuV | 2643 | Справка |
| Mass Processing | Многоблоки ZPM | Megalomania | 2645 | Справка |
| Mass Processing | Первые многоблоки | Multiblock Revolution | 2191 | Справка |
| Mass Processing | Паровые многоблоки | STEAM-POWERED BREAKTHROUGH | 2652 | Справка |
| Multiblock Goals | Введение в физику частиц | A Beginner's Guide to Particle Physics | 2678 | Справка |
| Multiblock Goals | Сложные конструкции | Expert MB-Construction | 2725 | Справка |
| Multiblock Goals | Эффективность бактериального чана | Making the Vat More Efficient! | 2758 | Справка |
| Multiblock Goals | Работа с доменной печью | Moron's Manual for Effective EBFing | 2762 | Справка |
| Multiblock Goals | Предотвращение аварий | Nobody Wants an Explosion... | 2776 | Справка |
| Multiblock Goals | Оповещение об отключении питания | Powerfail Notifications | 2787 | Справка |
| Multiblock Goals | Запуск плавильни | You Are Now Prepared, Hopefully! | 2832 | Справка |

## Производство сплавов

Для проверки цепочки в NEI откройте рецепт пластины в гибочном станке и перейдите к слитку. В рецептах переплавки готовых деталей встречается тот же слиток. Первичное производство можно проверить на следующих примерах.

| Материал | Смешивание пыли | Обработка |
| --- | --- | --- |
| Maraging 350 | 16 стали, 1 алюминия, 1 молибдена, 4 никеля и 2 кобальта дают 24 порции | Доменная печь, вакуумное охлаждение, прокатка |
| Карбид ниобия | Ниобий и углерод | Доменная печь, вакуумное охлаждение, прокатка |
| Баббит | 5 олова, 36 свинца, 8 сурьмы и 1 мышьяка дают 50 порций | Печь для сплавов с формой слитка, прокатка |

Промежуточная смесь Eglin Steel Base Compound идёт в смеситель для получения Eglin Steel. Отдельный слиток для неё не предусмотрен.
