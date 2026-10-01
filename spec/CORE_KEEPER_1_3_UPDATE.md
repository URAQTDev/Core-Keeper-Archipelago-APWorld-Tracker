# Core Keeper 1.3 update status

Local test candidate: **1.2.0-rc.2**, targeting **Core Keeper 1.3.0.4 / Steam build 25625027**. This is not a published or gameplay-certified release.

## Implemented

- Tracker cattle colors: the extractor now exports ordinary-season visual-prefab icon gradients using the game's own skin-selection rules. The creature importer applies these before generating colored, completed, and unavailable states; old cattle exports without palette metadata are rejected with a re-extraction instruction.
- Skill icons: explicitly load the game's SkillIconsTable assets and export their sprite references at the main menu. Require all twelve icons before marking the export complete. Fresh extraction verified all twelve without manual asset repair.
- APWorld manifest: use numeric `world_version` `1.2.0`, accepted by Archipelago's version parser. The candidate's mod, tracker, and package labels remain `1.2.0-rc.2`.

- User-confirmed scope: legendary weapons are cache rewards only; Orex is pre-wall; enemy randomization and unrelated object checks are outside this update.

- Updated Core Rewards to `TryHideAllInventoryAndCraftingUI` and `ObjectID.TitanChest`. Preserves the native chest UI and right-click interaction.
- Refreshed the pinned configuration, enums, assembly inventory, and 3,020 runtime object/variation records. Regenerated acquisition evidence and crafting routes, including changed recipes and station outputs.
- Added **67 checks**, for **1,182 total catalog checks**: nine weapons (including six scepters), 30 jewelry pieces, ten armor pieces, two hookshots, two saddles, three egg checks and three hatch checks, Wingling and Searpent kills, their two figurines, Moss Block, Moorshroom, Orex, and Orex Truffle.
- The 53 new equipment items are eligible for their existing reward options. New pet eggs are in Pet Cache rewards. Licenses and skill points keep their existing immediate-delivery behavior.
- Both saddles use Toolsanity and tool rewards. Their checks require the Livestock Workbench license when enabled; Saddle requires furnace stage 2, Racing Saddle stage 3 and the three first titans.
- Preserved every published 1.1.0 item and location ID. A saved baseline fixture now tests this explicitly. New checks start at 8407300; existing equipment order was preserved.
- Corrected Purple Glowbug's goal scope, keeping its Nimruza requirement out of Core Commander goals. Restored Meadow Block's pre-wall availability consistently in the catalog and regions.
- License capacity validation now counts actual generated locations instead of a stale table. New weapon license requirements no longer crash older rule setup.
- Updated check-count hover text, tracker locations, layouts, native icons and pet palettes. Electro-Pet and Arcane Symbiote now use the extracted skin palettes; their 1.3 icons were confirmed grayscale.
- Updated extractor build metadata and main-menu localized-name fallback. Updated package versions to 1.2.0-rc.2.

## Validation

- Updated packaged tracker installer ran successfully against a fresh main-menu export: all twelve skill sprites, 120 skill-level icons, and cattle palettes generated without manual repair. All eight cattle icons verified in four sizes. The rebuilt APWorld passes Archipelago's actual APWorldContainer manifest parser; ten packaging regression tests pass.

- Client and extractor compile against the installed game with zero warnings/errors.
- 145 Python catalog, data, policy, tracker, package and compatibility tests pass.
- 350 Archipelago generation/rule tests pass, including all checks with all licenses, all checks without licenses, and the shorter Core Commander goal.
- C# client state, Core reward persistence/restart, and native inventory reconciliation tests pass.
- Mod/APWorld/tracker/installer archives pass content and privacy auditing.
- The texture-free tracker launches successfully in PopTracker in all four sizes.
- Inspected the current authoritative inventory handler: `CreateObject` and `AddAmount` still do not read `bool2`, preserving the mod's existing provenance marker at that entry point.

These are automated/static checks. They do not prove Harmony installation or gameplay behavior inside a running world.

## Test in game next

For rc.2 specifically: receive a Veil Crux Cache and confirm it yields one Veil Crux; kill an Orex and collect an Orex Truffle before lowering the wall. Neither legendary weapons nor decorative machinery gain checks.

1. Start the new mod on 1.3.0.4 and verify all gameplay hooks install without errors. Test both a fresh world and a backed-up existing world.
2. Core Rewards: right-click the outlined Core, withdraw single items and stacks, reject deposits and shift-click deposits, fill all slots, verify queued overflow resumes after withdrawal, then save/reload and reconnect. Normal Core dialogue must remain available. Repeat as a multiplayer guest.
3. DeathLink: teleport, use each hookshot, mount and dismount, die while riding, die normally, and respawn. Only real deaths should send DeathLink; incoming deaths must retain the selected inventory behavior.
4. Furnace licenses: dragging, shift-clicking and clicking the top recipe icon must all respect a blocked furnace. Test the changed recipes and new incubator eggs and saddles with licenses enabled and disabled.
5. New checks: naturally acquire each new item, hatch the three pets, kill Wingling and Searpent, and collect their figurines. Searpent tail destruction must not create an additional check. Disabled checks must produce no Checked message.
6. AP provenance: receiving or withdrawing an AP item must not satisfy its natural acquisition check. Repeat across reconnect, Core overflow and save/reload. Check the colored Checked text still fades.
7. Tracker: verify all four sizes, new check icons, pet colors, check transitions, and the optional local-texture installer against this game version.
8. Connect the new mod to an existing 1.1.0 room and confirm connection, reward delivery, old IDs and missing-option defaults. Existing rooms cannot acquire the new check list; generate a new AP world for that.

## Still to implement or verify

- **Veil Crux:** implemented as a dedicated legendary cache (enabled by default, one per generated world). No acquisition check, matching the existing legendary reward policy. Gameplay-test receipt through Core Rewards and direct inventory delivery.
- **Orex:** added to Cattle Mutilation, with Orex Truffle under Food; both are available before the wall per the user’s confirmed information. Gameplay-test adult/baby/mounted identity transitions, product pickup and kill attribution. Only the adult Raptor identity counts; baby and mount entities have no separate checks.
- **Enemy randomizer:** outside this main-project update. No new randomizer work is planned. Wingling and Searpent retain ordinary enemy checks; test Searpent kill attribution without duplicate tail checks.
- **Check scope:** follow the existing category themes. Training Dummy, Pressure Pedestal, decorative props, vegetation and map objects are not planned checks. Ground forms, baby forms and mount entities do not receive duplicate checks. Extracted recipe data remains available without implying a new check.
- **Changed existing objects:** review variants only for compatibility with existing checks; reclassified scenery and MapMarker changes do not justify new checks.
- **Talents and minions:** gameplay-test changed Magic, Summoning and Explosives behavior, skill XP/point grants, and exclusion of player summons from enemy checks/randomization.
- **Release:** complete the gameplay checklist, review release documentation, test fresh installation and the tracker installer, then synchronize the publishing repositories and publish only after approval. No GitHub or mod.io upload was performed.

No installed game mod, APWorld, player YAML or save was replaced during this update. The original source/data baseline is preserved under `build/corekeeper-1.3-update/baseline` in the workspace. The earlier full extraction remains under `build/corekeeper-1.3.0.4-audit`.

## Added check inventory

| AP ID | Check | Option |
|---|---|---|
| 8407300 | Collect Hookshot | accessanity |
| 8407301 | Collect Gilded Hookshot | accessanity |
| 8407302 | Collect Withered Scepter | weaponsanity |
| 8407303 | Collect Runestone Scepter | weaponsanity |
| 8407304 | Collect Blightbloom Scepter | weaponsanity |
| 8407305 | Collect Abyssal Scepter | weaponsanity |
| 8407306 | Collect Hollowcore Scepter | weaponsanity |
| 8407307 | Collect Pandoric Scepter | weaponsanity |
| 8407308 | Collect Corrosion Staff | weaponsanity |
| 8407309 | Collect Blizzard Staff | weaponsanity |
| 8407310 | Collect Sniper Rifle | weaponsanity |
| 8407311 | Collect Toothed Ring | jewelrysanity |
| 8407312 | Collect Azure Ring | jewelrysanity |
| 8407313 | Collect Singed Ring | jewelrysanity |
| 8407314 | Collect Moonbell Ring | jewelrysanity |
| 8407315 | Collect Infested Ring | jewelrysanity |
| 8407316 | Collect Scaled Ring | jewelrysanity |
| 8407317 | Collect Bubble Ring | jewelrysanity |
| 8407318 | Collect Brimstone Shard Ring | jewelrysanity |
| 8407319 | Collect Sacred Ring | jewelrysanity |
| 8407320 | Collect Lava Spike Ring | jewelrysanity |
| 8407321 | Collect Power Ring | jewelrysanity |
| 8407322 | Collect Clarity Ring | jewelrysanity |
| 8407323 | Collect Brimstone Ring | jewelrysanity |
| 8407324 | Collect Warped Ring | jewelrysanity |
| 8407325 | Collect Jailor's Ring | jewelrysanity |
| 8407326 | Collect Azure Necklace | jewelrysanity |
| 8407327 | Collect Orb Necklace | jewelrysanity |
| 8407328 | Collect Singed Necklace | jewelrysanity |
| 8407329 | Collect Moonbell Necklace | jewelrysanity |
| 8407330 | Collect Thorn Necklace | jewelrysanity |
| 8407331 | Collect Codex Necklace | jewelrysanity |
| 8407332 | Collect Smoke Pearl Necklace | jewelrysanity |
| 8407333 | Collect Knight's Necklace | jewelrysanity |
| 8407334 | Collect Chime Necklace | jewelrysanity |
| 8407335 | Collect Enigmatic Necklace | jewelrysanity |
| 8407336 | Collect Eruptive Necklace | jewelrysanity |
| 8407337 | Collect Helio Necklace | jewelrysanity |
| 8407338 | Collect Needle Necklace | jewelrysanity |
| 8407339 | Collect Warped Necklace | jewelrysanity |
| 8407340 | Collect Bombshell Necklace | jewelrysanity |
| 8407341 | Collect Warrior Helmet | armorsanity |
| 8407342 | Collect Warrior Chestplate | armorsanity |
| 8407343 | Collect Warrior Greaves | armorsanity |
| 8407344 | Collect Skirmisher Harness | armorsanity |
| 8407345 | Collect Bomb Scarab Visor | armorsanity |
| 8407346 | Collect Bomb Scarab Harness | armorsanity |
| 8407347 | Collect Bomb Scarab Legs | armorsanity |
| 8407348 | Collect Moss Mask | armorsanity |
| 8407349 | Collect Moss Chestpiece | armorsanity |
| 8407350 | Collect Moss Leggings | armorsanity |
| 8407351 | Collect Hoppy Egg | petsanity |
| 8407352 | Hatch Hoppet | petsanity |
| 8407353 | Collect Lazy Egg | petsanity |
| 8407354 | Hatch Cattiva | petsanity |
| 8407355 | Collect Glimmering Egg | petsanity |
| 8407356 | Hatch Azeos Jr. | petsanity |
| 8407357 | Slay Wingling | enemies |
| 8407358 | Slay Searpent | enemies |
| 8407359 | Collect Wingling Figurine | figurinesanity |
| 8407360 | Collect Searpent Figurine | figurinesanity |
| 8407361 | Collect Moss Block | blocksanity |
| 8407362 | Collect Moorshroom | food |
| 8407363 | Collect Saddle | toolsanity |
| 8407364 | Collect Racing Saddle | toolsanity |
| 8407365 | Slay Orex | cattle_mutilation |
| 8407366 | Collect Orex Truffle | food |
