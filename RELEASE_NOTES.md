# Core Keeper Archipelago 1.1.0

## Core Rewards

Core Rewards is enabled by default for newly generated worlds. Physical AP rewards wait in a 36-slot inventory at the Core, using Core Keeper’s native chest interface. Right-click the selected Core to collect them; normal Core dialogue remains available.

The inventory accepts AP rewards only. Excess rewards queue until space becomes available, and stored rewards persist between sessions. Licenses and skill points still apply immediately. The option tooltip explains access on its own second line.

## Fixes

- Teleporting no longer sends DeathLink.
- The recipe icon cannot bypass a blocked furnace.
- Colored AP check messages fade with the game’s normal message display.
- Disabled checks no longer produce “Checked” messages or get submitted.

Use the matching 1.1.0 mod and APWorld. Existing generated worlds retain their original options; regenerate to change Core Rewards.

Known limitation: the all-checks generation test reported Purple Glowbug as unreachable in logic. This release does not claim to resolve that existing logic issue.
