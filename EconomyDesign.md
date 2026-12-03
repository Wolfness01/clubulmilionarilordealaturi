# Steal a Present! - Economy Design

Working economy spec for Steal a Present! (Christmas remake of Brainrot Golf). The money curve is unchanged from Brainrot Golf: same incomes, level curve, mutation odds, and price targets. What changed is how each number is reached: Power → Speed, Weights → Treadmills, Clubs → Equipment, Brainrots → Toys.

Source of the final numbers: the Brainrot Golf "Structura finala" economy PDF (treadmill prices, rebirth, upgrade formula, luck cap).

## Balance Principle

The main economy walls are **treadmills and rebirth**. Toy upgrades are a cheap, satisfying side progression. Prices should push the player toward the next treadmill or rebirth while always leaving a few small upgrades to buy on the plot.

```text
train Speed -> steal present -> escape enemy -> place on plot -> hatch -> open (roulette) -> earn cash
  -> buy treadmills / rebirth / small toy upgrades -> reach farther plots
```

## Core Economy Formula

```text
IncomeAtLevel = BaseIncome * MutationMultiplier * 1.25 ^ (Level - 1)
BaseUpgradeCost = BaseIncome * MutationMultiplier
UpgradeCost(Level -> Level + 1) = floor(BaseUpgradeCost * 1.5 ^ (Level - 1) + 0.5)
Payout = IncomeAtLevel * RebirthCashMultiplier
```

Important: upgrade cost must include mutation multiplier. A Diamond toy earns more, so it must cost more to upgrade. The rebirth cash multiplier applies to payout only, never to upgrade cost.

In code: the golf numbers live in `ReplicatedStorage.Shared.EconomyConfig` / `Constants` / `Economy`, and `ToyEconomy` applies them to toys (verified identical for all 96 toys).

## Rebirth (max level 10)

```text
CashMultiplier = RebirthLevel + 1
MaxRebirthLevel = 10
```

**Unwrap speed (issue 40, 2026-11-15):** each rebirth also makes presents unwrap faster, front-loaded so the first rebirths are felt, max x3 (`EconomyConfig.Rebirth.UnwrapSpeed`). Stacks with Night, the ad and Instant Unwrap.

| Rebirth | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Unwrap speed | x1 | x1.25 | x1.5 | x1.75 | x2 | x2.2 | x2.4 | x2.6 | x2.75 | x2.9 | x3 |
| Ancient (1 h) | 60m | 48m | 40m | 34m | 30m | 27m | 25m | 23m | 22m | 21m | 20m |

The requirement is checked against current Speed. Rebirthing resets current Speed only; **money is kept** (user, 2026-11-10), as are toys, permanent items and unlocks.

| Transition | Required Speed | New Rebirth Level | Cash Multiplier |
| --- | ---: | ---: | ---: |
| 0 -> 1 | 1K | 1 | x2 |
| 1 -> 2 | 10K | 2 | x3 |
| 2 -> 3 | 100K | 3 | x4 |
| 3 -> 4 | 1M | 4 | x5 |
| 4 -> 5 | 10M | 5 | x6 |
| 5 -> 6 | 100M | 6 | x7 |
| 6 -> 7 | 1B | 7 | x8 |
| 7 -> 8 | 3B | 8 | x9 |
| 8 -> 9 | 10B | 9 | x10 |
| 9 -> 10 | 30B | 10 | x11 |

Note: Speed above ~2.8B no longer increases real WalkSpeed (cap 120, see Speed System), so rebirths 8-10 (3B-30B) mean training past the cap purely to rebirth. Golf also capped power (at 500M).

### Rebirth review (2026-11-10)

**Decision (user, 2026-11-10): keep the current requirements; no Speed boost per rebirth.** The numbers below are kept for reference if it needs revisiting after playtests.

Problem: Speed only comes from treadmills, so late rebirths take far too long. Running time with the best realistic treadmill at that point, our live values (1.326s tick), **without** the x2 Speed pass or clicked 2x (assumption on which treadmill a player owns, not checked against income):

| Rebirth | Required Speed | Treadmill (Speed/tick) | Running time | With option 1 (+50% per rebirth) |
|---|---:|---|---:|---:|
| 0 -> 1 | 1K | Candy (10) | ~2 min | ~2 min |
| 1 -> 2 | 10K | Gold (50) | ~4 min | ~3 min |
| 2 -> 3 | 100K | Ocean (150) | ~15 min | ~7 min |
| 3 -> 4 | 1M | Ice (400) | ~55 min | ~22 min |
| 4 -> 5 | 10M | Toxic (2.5K) | ~1.5 h | ~30 min |
| 5 -> 6 | 100M | Neon (15K) | ~2.5 h | ~40 min |
| 6 -> 7 | 1B | Cosmic (40K) | ~9 h | ~2.3 h |
| 7 -> 8 | 3B | Cosmic | ~28 h | ~6 h |
| 8 -> 9 | 10B | Cosmic | ~92 h | ~18 h |
| 9 -> 10 | 30B | Cosmic | ~11.5 days | ~50 h |

The Starfall trail (Rebirth 10) is practically unreachable today.

Options (pick one):
1. **Speed boost per rebirth (recommended):** each rebirth gives +50% treadmill Speed per tick (multiplier `1 + 0.5 × RebirthLevel`, Rebirth 6 = x4). Each rebirth helps reach the next one. 9 -> 10 is still ~50 h, so pair it with option 2 if that's too long.
2. **Lower late requirements:** for example 7 -> 8 = 2B, 8 -> 9 = 4B, 9 -> 10 = 8B.
3. Both, each milder.

Also to decide:
- **Money on rebirth:** the spec only says Speed resets. If money is kept, rebirth costs almost nothing. If it resets, say so clearly on the rebirth screen.
- **Rebirth screen:** show the required Speed, the new cash multiplier and what is lost, so players don't fear losing everything.
- Speed multipliers in code today: x2 Speed pass (`SwingPowerMultiplier`) and the clickable 2x (next tick doubled). Nothing scales with rebirth yet.

## Base Plot Slot Upgrades

Player plots start with 8 unlocked slots on floor 1. The plot has 16 upgrade levels, and each upgrade unlocks exactly 1 additional slot, for a maximum of 24 total slots.

A slot holds either a **hatching present** or a **toy**. When a present is opened, the toy takes the same slot. This makes slots the main pressure point: more presents hatching means less income from toys, and hatching presents on your plot are targets for other players.

| Upgrade | Total Slots | Price |
| ---: | ---: | ---: |
| 1 | 9 | 5K |
| 2 | 10 | 25K |
| 3 | 11 | 100K |
| 4 | 12 | 400K |
| 5 | 13 | 1.5M |
| 6 | 14 | 5M |
| 7 | 15 | 15M |
| 8 | 16 | 50M |
| 9 | 17 | 150M |
| 10 | 18 | 500M |
| 11 | 19 | 1.5B |
| 12 | 20 | 5B |
| 13 | 21 | 15B |
| 14 | 22 | 50B |
| 15 | 23 | 150B |
| 16 | 24 | 500B |

## Economy Master Chart

Speed Required replaces Power Required with the same thresholds. Toy counts per rarity are kept from the brainrot roster as targets until the toy roster is decided.

| Rarity | Toy Count | Speed Required | Plot | Base Income Lv.1 Default | Roulette Drop Chances |
| --- | ---: | ---: | ---: | ---: | --- |
| Uncommon | 26 | 1 - 49 | Plot 1-2 | $2/s - $25/s | 90% Uncommon, 10% Rare |
| Rare | 26 | 50 - 2.2K | Plot 3-4 | $75/s - $300/s | 30% Uncommon, 60% Rare, 10% Epic |
| Epic | 23 | 2.2K - 33K | Plot 5 | $800/s - $3K/s | 25% Rare, 60% Epic, 13% Legendary, 2% Mythic |
| Legendary | 21 | 33K - 225K | Plot 6 | $8K/s - $30K/s | 25% Epic, 58% Legendary, 14% Mythic, 3% Godly |
| Mythic | 21 | 225K - 1.05M | Plot 7 | $45K/s - $80K/s | 25% Legendary, 56% Mythic, 15% Godly, 4% Secret |
| Godly | 19 | 1.05M - 3.6M | Plot 8 | $120K/s - $220K/s | 25% Mythic, 56% Godly, 15% Secret, 4% Divine |
| Secret | 17 | 3.6M - 10.5M | Plot 9 | $325K/s - $425K/s | 80% Godly, 20% Secret |
| Divine | 16 | 10.5M - 30M | Plot 10 | $525K/s - $625K/s | 85% Secret, 15% Divine |
| Celestial | 16 | 30M - 249,999,999 | Plot 11 | $650K/s - $700K/s | 85% Divine, 15% Celestial |
| Ancient | 11 | 250M - 500M | Plot 12 | $900K/s - $1M/s | 75% Divine, 21% Celestial, 4% Ancient |

## Speed System

Display Speed (what players see and what treadmills add) is a big number. Real `WalkSpeed` is derived from it on a log curve, **with no cap** since v4.

Live formula (v4, 2026-11-17, `ReplicatedStorage.Shared.SpeedData`; checked in a playtest: 17K Speed = 167 WalkSpeed in plot 5):

```text
RealWalkSpeed = 40 + 30 * log10(max(DisplaySpeed, 1))      (only inside the NPC plots, no cap)
EnemySpeed[plot] = RealWalkSpeed(RequiredSpeed[plot]) * 0.98
```

- **Why v4 (user, 2026-11-17):** the game had to feel faster, with running clearly quicker, and the plots were made 3x longer (600-1020 studs) for that. v3 was `min(36 + 18·log10, 200)`; plot 12 ran at ~187.
- **Faster:** 1 Speed = 40 (= the island speed, so the plots are never slower), +30 per x10 Speed. Plot 2 at its requirement runs 100, plot 6 ~176, plot 12 ~292.
- **No cap:** more Speed is always faster. 1B Speed = 310 and 30B (the last rebirth) = 354, so rebirth Speed is no longer wasted past a cap. The growth is logarithmic, so it never explodes: 1T would be 400.
- **Each enemy uses its own plot's requirement** at 98%, so having the requirement means you're 2% faster and anything clearly below gets caught.
- **Requirements unchanged** from v3: 1, 100, 500, 2K, 8K, 33K, 225K, 1.05M, 3.6M, 10.5M, 30M, 250M (plots 1-5 from `SpeedData.RequiredSpeedOverride`, 6-12 from the golf `EconomyConfig.PowerZones`).
- **Two separate speeds:** trained Speed applies only inside the NPC plots. Everywhere else (main island: bases, spawn, shops) everyone walks at the fixed speed 40 (`DefaultWalkSpeed`).
- **Feeling of speed:** the camera FOV widens with running speed (`SpeedFeelClient`: +20° at 280 studs/s).
- **Run home (3x plots):** escaping plot 12 crosses ~9,500 studs, about 33s at 292 WalkSpeed; plot 6 ~4,200 studs, about 24s at 176.
- Enemies wander calmly on their plot (6 + 0.25 × height: 7.6 to 13.5). Their chase speed below is only used once you steal a present; the chase ends when you reach the main island (present secured) or when you are caught (present lost, respawn at your base).
- All constants (40, 30, 0.98, the overrides) are tuning values in `SpeedData`; enemy speeds are computed from them. Old values: v3 `ServerStorage.Backups."SpeedData_2026-11-17"`, v2 `ServerStorage.Backups.SpeedData_2026-11-14`. **Not final:** tweak them in playtests until the chase feels right.

- **Ambush + catch-up (2026-11-17):** a guard more than 80 studs away bursts out of the snow 80 studs behind the thief, and the chaser runs up to x1.5 faster while far away (x1 within 40 studs, x1.5 from 250). So the requirement matters again: on plot 6, a quarter of the requirement is caught in ~6s, a bit below it (20K) in ~18s, and the requirement escapes with the guard ~80 studs behind (`EnemyData.Defaults`).
- **The run home ends at the bottom of the ramp** up to the island (2026-11-17): the ramp counts as the safe zone, so it never slows a runner down. Inside the plots nothing collides with players (enemies, other players, decor); only the floor and the walls.

### Speed needed to escape each enemy

The table uses the live formula above. You escape an enemy when your WalkSpeed is higher than its chase speed. The enemy also reacts for 0.7s before running, so you get a head start.
- **Bare minimum:** the lowest Speed that is faster than the enemy at all. You only get away if you already have a lead, and the gap grows very slowly.
- **Required:** the plot's design requirement. It makes you 2% faster than the enemy.
- **Safe:** 10% faster than the enemy. You pull away clearly even if it starts close.

| Plot | Category (rarity) | Enemy | Enemy chase speed | Bare minimum Speed | Required Speed (your WalkSpeed) | Safe Speed (10% faster) |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 1 | Uncommon | Gingerbread Man | 39.2 | 1 | 1 (40.0) | 2 |
| 2 | Uncommon | Penguin Squad | 98.0 | 86 | 100 (100.0) | 182 |
| 3 | Rare | Evil Elf | 118.5 | 416 | 500 (121.0) | 1.03K |
| 4 | Rare | Nutcracker Soldier | 136.3 | 1.62K | 2K (139.0) | 4.6K |
| 5 | Epic | Evil Skeleton | 154.0 | 6.29K | 8K (157.1) | 20.5K |
| 6 | Legendary | Evil Snowman | 172.0 | 25.2K | 33K (175.6) | 94.4K |
| 7 | Mythic | Ice Yeti | 196.6 | 165K | 225K (200.6) | 748K |
| 8 | Godly | Evil Polar Bear | 216.2 | 748K | 1.05M (220.6) | 3.93M |
| 9 | Secret | Krampus | 232.0 | 2.5M | 3.6M (236.7) | 14.8M |
| 10 | Divine | Frost Bird | 245.6 | 7.15M | 10.5M (250.6) | 47.1M |
| 11 | Celestial | Evil Walrus | 259.0 | 20M | 30M (264.3) | 146M |
| 12 | Ancient | Evil Santa (boss) | 286.1 | 160M | 250M (291.9) | 1.44B |

Example: **52 Speed** = 91.5 WalkSpeed. That outruns only plot 1 (39.2); the Penguin Squad on plot 2 runs 98.0. Whether a slower player is really caught also depends on how far the enemy starts and how long the run home is: the chase lasts until the main island.

## Presents on Plots

Set 2026-11-09 (`ReplicatedStorage.Shared.PresentData`):
- Every NPC plot always holds **16 presents** at random free spots (issue 82, 2026-11-17: plots 3x longer, 162 × 600-1020 studs; was 12 on the 2x plots, 8 before, and 5 before 2026-11-11). **32 during the Blizzard event.** Longer plots mean longer runs home: escaping plot 12 crosses ~9,500 studs (~33s at 292 WalkSpeed), so each steal takes more time. Running is faster too (Speed v4, no cap; see Speed System).
- A present's rarity rolls on the plot's drop table (below) and its mutation on the mutation table (below) **when it appears**.
- Despawn timer: **12-18s**, ×0.7 for each rarity step above the plot's rarity, ×0.8 Gold / ×0.65 Emerald / ×0.5 Diamond, never under 5s. A despawned or stolen present is replaced at a random spot.
- Steal = hold E 0.5s. **One steal per run.** The plot's enemy chases the thief. The present becomes yours (saved) only when you reach the main island; caught = present lost, respawn at your base.

## Hatching

- Hatch times (user, 2026-11-09), fixed per rarity, ~1.84× per step:

| Uncommon | Rare | Epic | Legendary | Mythic | Godly | Secret | Divine | Celestial | Ancient |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 15s | 30s | 50s | 1:30 | 3:00 | 5:00 | 10:00 | 18:00 | 33:00 | 1:00:00 |

- When the timer ends the present waits ("Ready to open!") until the owner opens it. Opening gives a toy of the **present's rarity** (the roulette, when built, can use the drop table below).
- Skip options: **Instant Unwrap with Robux (built)**; **watch an ad = 2x unwrap speed (built 2026-11-10)**; **Night event = 5x unwrap speed for 1 minute, 4 times an hour (built 2026-11-11, see Events)**.
- **Ad unwrap:** after placing a **Rare or better** present, a small card slides in on the right ("2x Unwrap Speed", the present's name, a "Watch Ad" button, X to close; hides itself after 12s). It only shows when Roblox has a rewarded video ad ready. Watching the whole ad halves that present's remaining time, once per present. The ad reward is the Developer Product "2x Unwrap Speed (Ad Reward)" (3730244470, R$9, never sold for Robux in-game; `PresentData.AdUnwrap.ProductId`); in Studio the ad is simulated.
- Unwrapping presents are saved with their end time and keep counting offline (2026-11-10).
- Hatching presents can be stolen by other players with Robux (built 2026-11-10): same price as stealing a toy of that rarity + mutation (`StealConfig`, lowered ~half 2026-11-10; Default/Gold/Emerald/Diamond): Uncommon 9/12/15/25, Rare 25/29/35/75, Epic 49/59/75/149, Legendary 99/119/149/299, Mythic 175/199/249/499, Godly 299/349/425/899, Secret 499/599/725/1499, Divine 749/899/1099/2249, Celestial 1249/1499/1825/3749, Ancient 1649/1999/2399/4999. Special present R$499. Toys on stands cost the same; Special toys: Reindeer Plush 175, Golden Jingle Bell 299, Gingerbread House 499, Mini Christmas Tree 749, Toy Santa 1649.

### Instant Unwrap prices (Robux)

**-25% since 2026-12-03 (user).** Price = rarity base × mutation multiplier (Gold 1.25, Emerald 1.5, Diamond 2), rounded **up** to the next of the 18 old tiers (9, 15, 19, 25, 39, 49, 59, 75, 79, 99, 119, 149, 199, 249, 299, 399, 449, 599), then mapped to its discounted price (7, 11, 14, 19, 29, 37, 44, 56, 59, 74, 89, 112, 149, 187, 224, 299, 337, 449; `PresentData.InstantUnwrap.Discount`). Each tier is one Developer Product, "Instant Unwrap <price>" (created 2026-11-10, re-priced 2026-12-03 with the same IDs; `PresentData.InstantUnwrap.ProductIds`). Special presents use the R$112 tier.

| Rarity | Default | Gold | Emerald | Diamond |
|---|---:|---:|---:|---:|
| Uncommon | 7 | 11 | 11 | 14 |
| Rare | 11 | 14 | 19 | 29 |
| Epic | 19 | 29 | 29 | 44 |
| Legendary | 29 | 37 | 44 | 74 |
| Mythic | 44 | 56 | 74 | 89 |
| Godly | 59 | 74 | 89 | 149 |
| Secret | 74 | 112 | 112 | 149 |
| Divine | 112 | 149 | 187 | 224 |
| Celestial | 149 | 187 | 224 | 299 |
| Ancient | 224 | 299 | 337 | 449 |

## Drop Chances

Today this table picks **which rarity of present appears on a plot** (the plot's main rarity is the row). The toy from opening has the present's rarity. Ancient presents only come from Plot 12. There is no Common rarity.

| Main Rarity | Drop Chances |
| --- | ---: |
| Uncommon | 90% Uncommon, 10% Rare |
| Rare | 30% Uncommon, 60% Rare, 10% Epic |
| Epic | 25% Rare, 60% Epic, 13% Legendary, 2% Mythic |
| Legendary | 25% Epic, 58% Legendary, 14% Mythic, 3% Godly |
| Mythic | 25% Legendary, 56% Mythic, 15% Godly, 4% Secret |
| Godly | 25% Mythic, 56% Godly, 15% Secret, 4% Divine |
| Secret | 80% Godly, 20% Secret |
| Divine | 85% Secret, 15% Divine |
| Celestial | 85% Divine, 15% Celestial |
| Ancient | 75% Divine, 21% Celestial, 4% Ancient |

## Mutation Chances And Multipliers

**The mutation is rolled when the present appears on an NPC plot** (changed 2026-11-09 from "when stolen", so players can see and chase mutated presents) and shows on the wrapping (e.g. a Diamond Ancient present). The toy keeps that mutation. A present stolen by another player keeps its mutation too.

**Only four mutations exist (2026-11-09): Default, Gold, Emerald, Diamond.** Mutations do not stack. There are no event mutations (Molten and Galaxy from Brainrot Golf are removed), so there is no event roll.

The three non-default mutations reuse the golf economy's slots so the money curve is unchanged: Gold = old Gold, Emerald = old Diamond slot, Diamond = old Rainbow slot. Multipliers confirmed by the user (2026-11-09).

| Mutation | Income Multiplier | Look in Studio |
| --- | ---: | --- |
| Default | x1 | Toy's own colours |
| Gold | x2 | Gold (255,205,60), SmoothPlastic, no reflectance (Foil, glossy and Metal were rejected) |
| Emerald | x4 | Green (10,185,90), Foil |
| Diamond | x16 | Blue (125,200,255), Ice |

`MutationVisuals`' own glow/sparkle VFX stays off (`ADD_FX = false`). Instead (user, 2026-11-09), every Gold/Emerald/Diamond toy variant in `Workspace.Toys` carries the golf mutation particles: Gold = golf Golden set, Diamond = golf Diamond set, Emerald = Diamond set recoloured to hue 0.38 (green); Default has none. Template source: `ServerStorage.Brainrots.<any>.Golden/Diamond` (5 emitters, identical on every golf brainrot). On built toys the emitters sit on an invisible, non-colliding `MutationVFX` Part sized to the toy's bounding box (MutationVisuals ignores it because it is fully transparent); emitter Size, Speed, Acceleration and the attachment offset are scaled by `largest toy dimension / 9`. On the 5 brainrot toys they sit on the MeshPart instead (see the roster notes). Re-running the setup replaces an existing `MutationVFX` part, so a newly added toy just needs the same step.

Looks live in `ReplicatedStorage.Shared.MutationData` and are applied by `MutationVisuals.Apply(model, mutation)` (approved by the user on the Building Brick, 2026-11-09). Glass and pale Foil looked bad; don't use them. Mutations tint per part (details stay readable) rather than flattening the toy to one colour. A toy whose own colour is close to a mutation gets a model attribute override, e.g. the Rubber Duck has `GoldColor = (205,125,15)` and `GoldSparkleRate = 7` so its gold reads as deeper metallic gold, not as its normal yellow.

| Rarity | Default | Gold | Emerald | Diamond |
| --- | ---: | ---: | ---: | ---: |
| Uncommon | 86.5% | 7.5% | 5% | 1% |
| Rare | 87% | 7.5% | 4.6% | 0.9% |
| Epic | 87.5% | 7.25% | 4.4% | 0.85% |
| Legendary | 88.25% | 7% | 4% | 0.75% |
| Mythic | 89% | 6.75% | 3.6% | 0.65% |
| Godly | 90% | 6.5% | 2.9% | 0.6% |
| Secret | 91% | 6% | 2.5% | 0.5% |
| Divine | 92% | 5.5% | 2.1% | 0.4% |
| Celestial | 93% | 5% | 1.65% | 0.35% |
| Ancient | 94% | 4.5% | 1.2% | 0.3% |

## Speed packs (Robux)

Added 2026-11-15 (`RobuxShopConfig.SpeedPacks`, Robux shop "SPEED" section). Speed added at once (`PlayerData.AddStrength`), so it is lost on rebirth like any Speed. Bigger packs give more Speed per Robux; +1M carries the "BEST VALUE" ribbon.

| Pack | Price | Speed per Robux |
|---|---:|---:|
| +5K | R$39 | 128 |
| +25K | R$119 | 210 |
| +100K | R$319 | 313 |
| +250K | R$639 | 391 |
| +500K | R$1049 | 477 |
| +1M | R$1599 | 625 |

Prices lowered ~20% on 2026-12-03 (were 49 / 149 / 399 / 799 / 1299 / 1999), see "Robux prices (2026-12-03)".

## Robux prices (2026-12-03)

User: the passes were too expensive, and everything else should be a bit cheaper, except Instant Unwrap. Changed on Roblox through Open Cloud (pictures kept), and in every in-game text.

**Game Passes (prices set by the user):**

| Pass | Old | New | Crossed-out in the shop |
|---|---:|---:|---:|
| VIP | R$499 | **R$250** | R$499 |
| x2 Money | R$399 | **R$149** | R$399 |
| x2 Speed | R$399 | **R$149** | R$399 |
| +100% Luck | R$349 | **R$139** | R$349 |
| Auto Collect | R$69 | **R$29** | none (it already had a card in the Robux shop PASSES section) |

**Developer Products (about 20% off):**

| Product | Old | New |
|---|---:|---:|
| $100K / $1M / $5M / $50M / $100M cash | 39 / 69 / 99 / 199 / 299 | 29 / 55 / 79 / 159 / 239 |
| Server Luck (crossed-out R$249) | 249 | 199 |
| Snowboard / Snowmobile / Skis | 799 / 499 / 199 | 639 / 399 / 159 |
| Trails Present Parade / Blizzard / Frostfire | 99 / 199 / 349 | 79 / 159 / 279 |
| Offline Claim x10 | 69 | 55 |
| Skip Rebirth 1-10 | 29 / 49 / 79 / 129 / 199 / 299 / 449 / 649 / 899 / 1199 | 25 / 39 / 65 / 99 / 159 / 239 / 359 / 519 / 719 / 959 |

**Not changed (user):** Instant Unwrap, the ad reward and every steal product. Spin packs are off sale (wheel vaulted), so they were left alone. The old Snowboard product 3730252311 (R$619) is still for sale on Roblox but never prompted (only kept for late receipts).

## Toy rarity 1 in N

Approved by the user on 2026-11-17 (chart artifact "Toy Rarity 1 in N"). Every toy + mutation has a "1 in N" number that is **only** shown at case opening (count-up sticker in `RouletteClient`), never on nameplates. Code: `ReplicatedStorage.Shared.ToyOdds`.

It is a **rarity scale** (how hard the toy is to reach), not the exact drop chance. The real per-present chance doesn't rise with rarity because of how the plots are gated (a Divine would come out "more common" than an Uncommon), which would confuse kids.

```text
Default N = Base[rarity] * (Base[next rarity] / Base[rarity]) ^ (0.85 * f)
    f = position inside the rarity, sorted by base income (0 = lowest earner, 1 = highest)
Mutation N = Default N * Default% / Mutation%   (the real mutation chart of that rarity)
Special N = 500,000 / (DropWeight / 100)        (no mutations)
Rounded to 3 significant digits (under 100: whole numbers)
```

| Rarity | Base | Default range | Diamond multiplier | Rarest Diamond |
|---|---:|---:|---:|---:|
| Uncommon | 10 | 1 in 10 - 39 | ×86.5 | 1 in 3,400 |
| Rare | 50 | 1 in 50 - 196 | ×96.7 | 1 in 19,000 |
| Epic | 250 | 1 in 250 - 812 | ×103 | 1 in 83,600 |
| Legendary | 1K | 1 in 1K - 3.93K | ×118 | 1 in 462K |
| Mythic | 5K | 1 in 5K - 19.6K | ×137 | 1 in 2.69M |
| Godly | 25K | 1 in 25K - 81.2K | ×150 | 1 in 12.2M |
| Secret | 100K | 1 in 100K - 393K | ×182 | 1 in 71.5M |
| Divine | 500K | 1 in 500K - 1.96M | ×230 | 1 in 452M |
| Celestial | 2.5M | 1 in 2.5M - 8.12M | ×266 | 1 in 2.16B |
| Ancient | 10M | 1 in 10M - 32.5M | ×313 | 1 in 10.2B |
| Santa's Gifts | | 1 in 1.43M (Reindeer Plush) - 8.33M (Toy Santa) | none | |

Gold and Emerald use the same rule (Uncommon: Gold ×11.5, Emerald ×17.3). Labels (they level up live while the number counts): NO WAY! 1K, INCREDIBLE! 3K, ABSURD! 10K, UNBELIEVABLE! 30K, MIND-BLOWING! 100K, UNSTOPPABLE! 300K, ONE IN A MILLION! 1M, UNREAL! 3M, IMPOSSIBLE! 10M, ASTRONOMICAL! 30M, OUTRAGEOUS! 100M (the whole server is told), INSANE! 300M (fireworks over the base), ONE IN A BILLION! 1B, GLITCHED! 3B, HACKER?! 6B, ADMIN?! 9B (only the very top Diamond Ancients).

## Toy Index rewards

Set 2026-11-15 (`ReplicatedStorage.Shared.IndexRewardsData`). Finding every toy of a rarity (in one mutation tab) unlocks a one-time reward of cash + Speed. It's a small boost on purpose: the cash is about 1-3 minutes of that rarity's full set income (Lv.1 Default), and the Speed is about 10-15% of the plot's requirement. Mutation tabs pay more because they're much harder to complete: Gold ×2, Emerald ×4, Diamond ×8. Santa's Gifts only has the Normal tab. Since 2026-11-16 each rarity has about twice as many toys (26 Uncommon ... 11 Ancient), so completing a tab takes longer; the rewards were not changed.

| Rarity | Cash | Speed |
|---|---:|---:|
| Uncommon | $15K | 50 |
| Rare | $150K | 300 |
| Epic | $1.5M | 1.5K |
| Legendary | $15M | 6K |
| Mythic | $50M | 30K |
| Godly | $150M | 150K |
| Secret | $300M | 500K |
| Divine | $500M | 1.5M |
| Celestial | $750M | 4M |
| Ancient | $1B | 30M |
| Santa's Gifts (5 Special toys) | $300M | 1M |

All 41 rewards add up to about $41.8B cash and 544M Speed (the Diamond tab is more than half of it). Speed resets on rebirth like any Speed; a claimed reward can't be claimed again.

## Free Gift (like + join the group)

Built 2026-11-16 (`Shared.FreeGiftData`). Once per player ever, after favoriting the game and joining the group: **x2 Money for 10 min + 1 Rare present** (2026-12-03: the present replaced the 2 spins when the wheel was vaulted; issue 83, 2026-11-16: was x2 Money + x2 Speed for 15 min each) (the same timed boosts as the daily calendar: they count down only while online and stack with everything). A first version gave a present one rarity above the best toy + 5 spins; the user found it too strong for a new player (a Celestial present early on), so it became a small, short boost.

## Advent Calendar

Built 2026-11-16 (issue 72), replaces the 7-day daily rewards below. **Opens on 1 December** (00:00 UTC, user 2026-11-17). 24 doors; **door N opens on December N** (date sync since 2026-12-03: a player who starts on the 3rd opens doors 1-3 at once, in order); missing a day resets nothing. Rewards set 2026-11-16 (`DailyRewardData.Days`); the doors only show black silhouettes, except the Broom on door 24, which players can recognise. Boosts count down only online.

| Day | Rewards | Day | Rewards |
|---:|---|---:|---|
| 1 | 1 Rare present | 13 | x2 Luck 30 min |
| 2 | 1 Rare present | 14 | 2 Legendary presents, Gold or better |
| 3 | x2 Money 30 min | 15 | x2 Speed 1h |
| 4 | x2 Speed 30 min | 16 | 2 Mythic presents |
| 5 | 1 Rare present, Gold or better | 17 | 1 Godly present |
| 6 | 2 Epic presents | 18 | 1 Godly present, Gold or better |
| 7 | 1 Epic present, Gold or better | 19 | 2 Mythic presents |
| 8 | x2 Luck 30 min | 20 | x2 Money 1h + 1 Mythic present, Gold or better |
| 9 | 2 Epic presents | 21 | 2 Godly presents |
| 10 | x2 Money 45 min | 22 | 1 Secret present |
| 11 | 1 Legendary present | 23 | 1 Secret present, Gold or better |
| 12 | **Advent Star trail** (owned: 1 Legendary present, Gold or better) + 1 Legendary present | 24 | **Broom** equipment, +80% Luck, exclusive (owned: 1 Divine present) |

No VIP hours on the doors. The 9 spin doors were replaced on 2026-12-03 (spin wheel vaulted) by presents and short x2 boosts. Presents have a **fixed rarity per door** (`Rarity` on the reward) that climbs from Rare to Secret, the same for every player (the first table used the rarity of the player's best toy).

**Opening all 24 doors: VIP for 30 days** (real days, also offline): x2 Money, +50% Luck, VIP tag; never the real VIP pass. Real VIP owners get x2 Money + x2 Luck for 3 hours instead. Shown openly at the bottom of the calendar.

**Broom luck:** x1.8 sits between the Skis (x1.6) and the Sled (x1.9), below the Robux Snowmobile (x2.1) and Snowboard (x2.67).

**Toy drops (issue 75, 2026-11-16):** the toy from a present is an equal pick among the toys of its rarity (a 3x weight for never-found toys was tried and reverted the same day, user: every toy must have the same chance). Special toys keep their own weights.

## Daily rewards (old 7-day calendar, replaced)

Built 2026-11-16 (`ReplicatedStorage.Shared.DailyRewardData`). One claim every 20h; missing 48h resets to day 1. Presents are the rarity of the player's best toy (so they stay useful at every stage without breaking the economy). Boosts only count down while the player is online.

| Day | Rewards |
|---:|---|
| 1 | 3 spins |
| 2 | x2 Money, 30 min |
| 3 | 1 present + x2 Speed, 15 min |
| 4 | x2 Luck, 30 min + 3 spins |
| 5 | 1 present with a sure mutation (Gold or better) + x2 Money, 30 min |
| 6 | 2 presents + x2 Speed, 30 min |
| 7 | VIP for 1 hour (x2 Money, +50% Luck, Sled lent, [VIP] tag) + 1 present one rarity up with a sure mutation + 3 spins |

Real VIP owners get x2 Money for 2 hours instead of the VIP hour. The first full week also gives the exclusive **Advent Star** trail (once). Boosts stack with everything else (they multiply).

## Spin Wheel (vaulted 2026-12-03)

**Vaulted (user, 2026-12-03):** the wheel is off. Leftover tickets give nothing (a $25K-per-ticket payout was built and turned off the same day, user: the wheel going away is no reason to hand out money), the spin packs are off sale, and the Skis are a Robux product (R$199). The table below is the old wheel, kept for reference.

Set 2026-11-10 (`ReplicatedStorage.SpinAsset.SpinnerReward`; the wheel labels are rewritten in-game from this config).

| Prize | Chance | What you get |
|---|---:|---|
| Skis | 1% | Skis equipment (+20% Luck), saved and equipped. Already owned = $100M |
| VIP | 0.01% | VIP gamepass perks |
| $10K | 64% | Cash |
| +2 Spins | 20% | 2 spin tickets (was 3, changed 2026-11-11) |
| $1M | 10% | Cash |
| Divine Present | 5% | A Divine present in your inventory, exactly like one secured from a plot: mutation rolled on the Divine table, place it on a free stand, it unwraps in 18:00, open it for a Divine toy |

Free spins: 1 ticket every 5 min online (cap 10); **VIP gets 2 per regen**.

## Events

Built 2026-11-11 (`ReplicatedStorage.Shared.EventData`; Santa in `SantaEventData`). Events never add new mutations. Every hour on the UTC clock, the same on every server:

| Minute | Event | Length | What it gives |
|---|---|---:|---|
| :00 | Flying Santa | ~1-1.5 min flight | 3 Santa's Gifts (Special presents) dropped on 3 random plots |
| :10 | Night | 1 min | 5x unwrap speed (1 minute = 5 minutes of unwrapping); the world goes dark |
| :20 | Night | 1 min | 5x unwrap speed |
| :30 | Blizzard | 10 min (until :40) | 2x mutation chance on presents that appear on plots, 2x presents per plot (32); snowstorm everywhere |
| :45 | Night | 1 min | 5x unwrap speed |
| :55 | Night | 1 min | 5x unwrap speed |

**Blizzard mutation odds** = the base chart × 2 (same numbers as the "Snowboard: +100% (x2)" chart under Luck), rolled when the present appears on a plot. Example Uncommon: 73% Default / 15% Gold / 10% Emerald / 2% Diamond instead of 86.5 / 7.5 / 5 / 1. The player's own Luck still rolls when the present is opened, on top of that (upward only), so a Blizzard present opened with a Snowboard ends close to the x4 odds. Presents won on the spin wheel during a Blizzard get the 2x too; Santa's Gifts never mutate.

**Night maths:** each Night saves 4 minutes on every present that is unwrapping (16 minutes per hour, 4 Nights). Any present with 5:00 or less left when a Night starts finishes during it (a fresh Godly or anything below); an Ancient (1 h) loses 4 minutes. Stacks with the ad boost (the halved time runs 5x faster) and Instant Unwrap.

Tuning: `EventData.Events.<Id>.Duration` / `Effects` (`MutationLuck`, `PresentSpawns`, `HatchSpeed`), `EventData.Schedule`. Test commands: `/blizzard [seconds]`, `/night [seconds]`, `/event stop`.

The old Brainrot Golf schedule (Molten 0:20–0:30, Galaxy 0:50–1:00 each hour) is dropped.

## Luck

Built 2026-11-10 (user-approved design). Code: `ReplicatedStorage.Shared.LuckData` (all numbers + the roll), `EquipmentData.Items[id].LuckMultiplier`, `StealService` (roll when opening), `StarterPlayerScripts.LuckMutateClient` ("LUCKY!" popup).

### How it works

1. A present's mutation is rolled on the **base chart** when it appears on an NPC plot (everyone sees the same presents).
2. Luck is applied **when the owner opens the present** (after it unwraps). The present gets **one luck roll for every tier above its mutation**, best first: Diamond, then Emerald, then Gold. **Mutations only go up, never down**: a Default can become Gold/Emerald/Diamond, a Gold can become Emerald/Diamond, an Emerald can still become Diamond, a Diamond stays Diamond.
3. On a hit, the present on the stand turns into the mutated one (with its sparkles), the player gets a **"LUCKY!"** popup ("Your Epic Present mutated into DIAMOND!", or "Your Emerald Epic Present upgraded to DIAMOND!"; screen flash in the mutation colour, sparkles, WOOW sound, their luck %), and ~2.6s later the toy unwraps with that mutation.
4. Each tier's chance is the same for every present below it and is solved so the **final odds are exactly the boosted chart below** (`LuckData.UpgradeRates`; verified with 400k-present simulations on several rarities and luck levels, zero downgrades).

Chance a present gets upgraded when opened (Snowboard, x2):

| Rarity | Default present | Gold present | Emerald → Diamond |
|---|---:|---:|---:|
| Uncommon | 15.6% | 6.4% | 1.0% |
| Epic (Skis x1.5) | 7.1% | 2.8% | 0.43% |
| Ancient | 6.4% | 1.5% | 0.3% |

### Luck = a multiplier, shown as a percent

Luck multiplies the Gold, Emerald and Diamond chances of a rarity; Default loses the difference. Cards show it as a percent: x1.5 = "+50% Luck".

| Source | Card | Multiplier | How you get it |
|---|---|---:|---|
| Ice Skates | – | x1 | Default |
| Skis | +60% Luck | x1.6 | Robux, R$199 (since 2026-12-03; was the spin wheel 1%) |
| Sled | +90% Luck | x1.9 | VIP only |
| Snowboard | +167% Luck | x2.67 | Robux, R$639 (best equipment; R$799 until 2026-12-03) |
| Reindeer | +25% Luck | x1.25 | Cash, $100M (2026-11-15) |
| Polar Bear | +50% Luck | x1.5 | Cash, $25B (2026-11-15) |
| Santa's Sled | +75% Luck | x1.75 | Cash, $1T (2026-11-15) |
| Broom | +80% Luck | x1.8 | Advent Calendar door 24 only (2026-11-16) |
| Snowmobile | +110% Luck | x2.1 | Robux, R$399 (below the Snowboard; R$499 until 2026-12-03) |
| VIP | +50% Luck | x1.5 | VIP gamepass (R$250 since 2026-12-03, crossed-out R$499) |
| "+100% Luck" pass | +100% Luck | x2 | Robux gamepass, R$139 since 2026-12-03 (crossed-out R$349) (`PermanentMutationLuckMultiplier`) |
| Server Luck | +100% Luck | x2 | Robux, R$199 since 2026-12-03 (crossed-out R$249), whole server, 15 min (`ServerMutationLuckMultiplier`) |

**Issue 80 (2026-11-16, user):** equipment Luck raised: Skis x1.5 → x1.6, Sled x1.75 → x1.9, Snowmobile x2 → x2.1, Snowboard x2.5 → x2.67 (cards rewritten; the cash mounts are unchanged). The charts below are kept at their round reference multipliers (x1.5, x2, x2.625, x3), so they no longer match an exact item.

**All sources multiply** (Snowmobile x2.1 × VIP x1.5 = x3.15 = "+215% Luck"; Snowboard x2.67 × VIP = x4.0; Sled + VIP = x2.85). **2026-11-16 (user):** the Snowboard is the best equipment (highest Luck and price). **Caps:** total x6 at most, and Default never drops under 25% (Gold/Emerald/Diamond are scaled down together if needed). Tuning knobs: `LuckData.VipMultiplier`, `MaxMultiplier`, `MinDefault`, `RevealSeconds`.

Snowboard is the best equipment so it is worth buying on its own, even for VIPs (it costs more than VIP, which already includes the Sled). The Snowboard Developer Product must match the card price. Skis are not sold.

### Luck charts (final chances after opening)

**No luck (base chart)**

| Rarity | Default | Gold | Emerald | Diamond |
|---|---:|---:|---:|---:|
| Uncommon | 86.5% | 7.5% | 5% | 1% |
| Rare | 87% | 7.5% | 4.6% | 0.9% |
| Epic | 87.5% | 7.25% | 4.4% | 0.85% |
| Legendary | 88.25% | 7% | 4% | 0.75% |
| Mythic | 89% | 6.75% | 3.6% | 0.65% |
| Godly | 90% | 6.5% | 2.9% | 0.6% |
| Secret | 91% | 6% | 2.5% | 0.5% |
| Divine | 92% | 5.5% | 2.1% | 0.4% |
| Celestial | 93% | 5% | 1.65% | 0.35% |
| Ancient | 94% | 4.5% | 1.2% | 0.3% |

**Skis: +50% (x1.5)**

| Rarity | Default | Gold | Emerald | Diamond |
|---|---:|---:|---:|---:|
| Uncommon | 79.75% | 11.25% | 7.5% | 1.5% |
| Rare | 80.5% | 11.25% | 6.9% | 1.35% |
| Epic | 81.25% | 10.88% | 6.6% | 1.28% |
| Legendary | 82.38% | 10.5% | 6% | 1.13% |
| Mythic | 83.5% | 10.13% | 5.4% | 0.98% |
| Godly | 85% | 9.75% | 4.35% | 0.9% |
| Secret | 86.5% | 9% | 3.75% | 0.75% |
| Divine | 88% | 8.25% | 3.15% | 0.6% |
| Celestial | 89.5% | 7.5% | 2.48% | 0.53% |
| Ancient | 91% | 6.75% | 1.8% | 0.45% |

**Snowboard: +100% (x2)**

| Rarity | Default | Gold | Emerald | Diamond |
|---|---:|---:|---:|---:|
| Uncommon | 73% | 15% | 10% | 2% |
| Rare | 74% | 15% | 9.2% | 1.8% |
| Epic | 75% | 14.5% | 8.8% | 1.7% |
| Legendary | 76.5% | 14% | 8% | 1.5% |
| Mythic | 78% | 13.5% | 7.2% | 1.3% |
| Godly | 80% | 13% | 5.8% | 1.2% |
| Secret | 82% | 12% | 5% | 1% |
| Divine | 84% | 11% | 4.2% | 0.8% |
| Celestial | 86% | 10% | 3.3% | 0.7% |
| Ancient | 88% | 9% | 2.4% | 0.6% |

**Sled + VIP: +163% (x2.625)**

| Rarity | Default | Gold | Emerald | Diamond |
|---|---:|---:|---:|---:|
| Uncommon | 64.56% | 19.69% | 13.13% | 2.63% |
| Rare | 65.88% | 19.69% | 12.08% | 2.36% |
| Epic | 67.19% | 19.03% | 11.55% | 2.23% |
| Legendary | 69.16% | 18.38% | 10.5% | 1.97% |
| Mythic | 71.13% | 17.72% | 9.45% | 1.71% |
| Godly | 73.75% | 17.06% | 7.61% | 1.58% |
| Secret | 76.38% | 15.75% | 6.56% | 1.31% |
| Divine | 79% | 14.44% | 5.51% | 1.05% |
| Celestial | 81.63% | 13.13% | 4.33% | 0.92% |
| Ancient | 84.25% | 11.81% | 3.15% | 0.79% |

**Snowboard + VIP: +200% (x3)**

| Rarity | Default | Gold | Emerald | Diamond |
|---|---:|---:|---:|---:|
| Uncommon | 59.5% | 22.5% | 15% | 3% |
| Rare | 61% | 22.5% | 13.8% | 2.7% |
| Epic | 62.5% | 21.75% | 13.2% | 2.55% |
| Legendary | 64.75% | 21% | 12% | 2.25% |
| Mythic | 67% | 20.25% | 10.8% | 1.95% |
| Godly | 70% | 19.5% | 8.7% | 1.8% |
| Secret | 73% | 18% | 7.5% | 1.5% |
| Divine | 76% | 16.5% | 6.3% | 1.2% |
| Celestial | 79% | 15% | 4.95% | 1.05% |
| Ancient | 82% | 13.5% | 3.6% | 0.9% |

Everything stacked (Snowboard + VIP + pass + Server Luck = x12) is capped at **x6**; on Uncommon that hits the 25% Default floor: 25% / 41.67% / 27.78% / 5.56%.

### Equipment and VIP

**VIP perks (R$250 since 2026-12-03, crossed-out R$499 in the store; set by the user 2026-11-10):**

| Perk | In code |
|---|---|
| VIP tag above the head | Built (`OwnerRankService`, "[VIP]" nameplate) |
| +50% Luck (x1.5, multiplies the equipment) | Built 2026-11-10: `LuckData.VipMultiplier` (reads player attribute `IsVIP`) |
| **x1.25 unwrap speed** (2026-12-03, replaced "2x free spins" when the wheel was vaulted) | Built: `PresentData.VipUnwrapSpeed`, multiplied with the rebirth unwrap speed (real VIP only) |
| Sled (VIP-only equipment) | `ShopPurchaseService` grants the Sled to VIPs; Equipment shop card says "VIP" |
| **x2 Money** (2026-11-16, user) | Built: `PlayerData.GetMoneyMultiplier` multiplies by 2 for `IsVIP` (live income, offline cash, Rebirth panel numbers via `RebirthService`); stacks with rebirth, friend boost and the x2 Money pass (all multiply). Golf's old +0.5 on the rebirth multiplier stays removed. Store VIP card shows a "2x MONEY" chip |

The old golf luck formula (`DisplayLuck / 10` added to the chances, 60/30/10 split) is replaced by the multiplier system above; the golf `ClubLuck` / `DisplayLuck` attributes and `BrainrotDropConfig` luck are no longer used for presents. The golf club Luck tiers (Ruby … Galaxy, RA, Zeus, Kraken, Unicorn) are dropped (user, 2026-11-10). **Cash Luck items (user, 2026-11-15):** Reindeer, Polar Bear and Santa's Sled. What Luck is worth (Uncommon, expected mutation multiplier of a new toy): x1 1.375, x1.25 1.47 (+7%), x1.5 1.56 (+14%), x1.75 1.66 (+21%), x2 1.75 (+27%). Cash items stay at or below x1.75 so the Robux Snowboard (x2.5, the best) and Snowmobile (x2) stay above them; each price sits just under a treadmill milestone (Ice $350M, Toxic $85B, Hacker $1.2T) and the top one matches the "Equipment up to 1T" target.

## Starting Level Items (TBA, formerly Golf Balls)

Golf balls set the starting level of new brainrots. Steal a Present has no replacement yet. The table is kept so the price targets aren't lost if a replacement is added (for example a Santa Sack upgrade that raises the starting level of opened toys).

| Item (old ball name) | Type | Cash Price | Toy Level Range | Expected Income Value | Level Chances |
| --- | ---: | ---: | ---: | ---: | ---: |
| Default | Free | Free | Level 1 | 1.00x | 100% Lv.1 |
| Ruby | Normal | 10M | Level 1-3 | 1.13x | 60% Lv.1, 30% Lv.2, 10% Lv.3 |
| Gold | Normal | 100M | Level 2-4 | 1.44x | 55% Lv.2, 32% Lv.3, 13% Lv.4 |
| Diamond | Normal | 1B | Level 3-5 | 1.83x | 50% Lv.3, 35% Lv.4, 15% Lv.5 |
| Pool | Normal | 10B | Level 4-6 | 2.30x | 48% Lv.4, 36% Lv.5, 16% Lv.6 |
| Bones | Normal | 100B | Level 5-8 | 3.03x | 45% Lv.5, 30% Lv.6, 18% Lv.7, 7% Lv.8 |
| Earth | Normal | 1T | Level 7-10 | 4.82x | 42% Lv.7, 30% Lv.8, 20% Lv.9, 8% Lv.10 |

These only affect newly obtained toys, so they're long-term purchases that don't replace treadmills or rebirth.

## Treadmills

Treadmills are the main cash and Speed milestone. They add display Speed every tick (1.326s, the golf `TrainingTickSeconds`) while the player runs on them, × the x2 Speed pass, × the clickable 2x (next tick doubled). Built 2026-11-09 (`SpeedData`, `TreadmillService`); in code Wood is free like in golf. Gains and prices are the final Brainrot Golf weight values. Names set by the user (2026-11-09); the internal key (golf weight name) stays in code and saves.

| Treadmill | Internal key | Speed / tick | Cost | Theme: decor (VFX) | Role in progression |
| --- | --- | ---: | ---: | --- | --- |
| Normal | Wood | 2 | Free | Starter model | Everyone starts with it |
| Candy | Iron | 10 | 75K | Lollipop topper, gumdrops, frosting drips, lollipops (pink rail lights) | Prepares Rare/Epic |
| Gold | Copper | 50 | 500K | Crown, gems, coin stacks (big diamond, gold lights) | Rare stable, Epic reachable |
| Ocean | Gold | 150 | 7.2M | Starfish, coral, shell, seaweed (bubbles, aqua lights) | Epic/Legendary farm |
| Ice | Fire | 400 | 350M | Crystal topper, icicles, snow cap, crystal clusters (crystal core, ice lights) | Mid-game wall |
| Lava | Ice | 1K | 6.2B | Volcano, rocks, horns (lava cracks, glowing upright stripes, crater) | Godly/Secret approach |
| Toxic | Neon | 2.5K | 85B | Radiation sign, barrels, hazard stripes (slime puddle and drips, barrel ooze) | Secret/Divine approach |
| Hacker | Jade | 6.25K | 1.2T | Monitor topper, keyboard with glowing WASD, server towers (falling-code strips, LEDs) | Divine push |
| Neon | Star | 15K | 18T | Model "Cyberpunk": hexagon sign, fins, light pylons (cyan and magenta neon) | Celestial push |
| Cosmic | Galaxy | 40K | 500T | Ringed planet, moons, stars on posts (stars, planet ring) | Final treadmill, Ancient grind |

Order and names set by the user 2026-11-10 (Speed and prices unchanged). Careful: shown "Neon" = internal `Star`; internal `Neon` = Toxic. Models: `TreadmillData.Models` (Copper = Gold model, Gold = Ocean, Fire = Ice, Neon = Toxic, Star = Cyberpunk).

If Cosmic at 500T feels too slow without 100K and 300K tiers, either add two late-game treadmills or lower its price. 40K = 500T is the current plan.

## Trails

Cosmetic only (no Speed, Luck or cash effect). 10 trails (2026-11-10; looks reworked 2026-11-12, each trail starts at the back of the equipment you ride, see CLAUDE.md "Trails"): 6 for cash, 1 Rebirth 10 reward, 3 Robux only. Cash prices are a proposal, spread over the whole run so there is always a next trail to save for (each step ~20-40×); they sit below the treadmill at the same stage so trails never block progression. Robux prices are a proposal too.

| # | Trail | Unlock | Price | Look |
| ---: | --- | --- | ---: | --- |
| 1 | Snow Dust | Cash | 25K | A glittering blue-white snow path, snowflakes, snow puffs, twinkles |
| 2 | Candy Cane | Cash | 500K | Red/white candy stripes with white piping, peppermint swirls and sweets flying up |
| 3 | Frost Bite | Cash | 10M | Cracked ice path with a jagged edge, ice shards flying up, snowflakes, frost mist |
| 4 | Christmas Lights | Cash | 250M | Two light strings with red/gold/green/blue bulbs, glowing colour dots |
| 5 | Aurora | Cash | 5B | Wide green-cyan-purple northern-lights rays + a standing curtain, rising wisps |
| 6 | Golden Ribbon | Cash | 100B | Shiny gold satin ribbon with light flashes, coins thrown up, gold glints |
| 7 | Starfall | Rebirth 10 | Free at Rebirth 10 | Rainbow road with white stars + a bright core, gold/pink/blue stars |
| 8 | Present Parade | Robux | 99 R$ | Red wrapping paper with a gold ribbon, wrapped presents and confetti popping out |
| 9 | Blizzard | Robux | 199 R$ | The widest: wind streaks over blue haze + a standing gale, a storm of snowflakes and gusts |
| 10 | Frostfire | Robux | 349 R$ | Blue ice flames with an orange inner flame + a standing blaze, blue fire, embers |
| 11 | Advent Star | Daily rewards (first full week) | Free | Gold ribbon with a soft core and a red-gold-green glow band, gold / red / green stars, twinkles (2026-11-16) |

## Income Examples

| Toy Example | Lv.1 Default | Lv.50 Default | Lv.100 Default | Lv.100 Diamond (x16) |
| --- | ---: | ---: | ---: | ---: |
| First Uncommon | $2/s | $112.10K/s | $7.85B/s | $125.67B/s |
| Best Uncommon | $25/s | $1.40M/s | $98.18B/s | $1.57T/s |
| Best Godly | $220K/s | $12.33B/s | $863.99T/s | $13.82Q/s |
| Best Ancient | $1M/s | $56.05B/s | $3.93Q/s | $62.84Q/s |

## Full Level Multiplier Chart 1-100

| Level | Display Multiplier | Raw Multiplier |
| --- | ---: | ---: |
| 1 | x1 | 1.000000 |
| 2 | x1 | 1.250000 |
| 3 | x2 | 1.562500 |
| 4 | x2 | 1.953125 |
| 5 | x2 | 2.441406 |
| 6 | x3 | 3.051758 |
| 7 | x4 | 3.814697 |
| 8 | x5 | 4.768372 |
| 9 | x6 | 5.960464 |
| 10 | x7 | 7.450581 |
| 11 | x9 | 9.313226 |
| 12 | x12 | 11.641532 |
| 13 | x15 | 14.551915 |
| 14 | x18 | 18.189894 |
| 15 | x23 | 22.737368 |
| 16 | x28 | 28.421709 |
| 17 | x36 | 35.527137 |
| 18 | x44 | 44.408921 |
| 19 | x56 | 55.511151 |
| 20 | x69 | 69.388939 |
| 21 | x87 | 86.736174 |
| 22 | x108 | 108.420217 |
| 23 | x136 | 135.525272 |
| 24 | x169 | 169.406589 |
| 25 | x212 | 211.758237 |
| 26 | x265 | 264.697796 |
| 27 | x331 | 330.872245 |
| 28 | x414 | 413.590306 |
| 29 | x517 | 516.987883 |
| 30 | x646 | 646.234854 |
| 31 | x808 | 807.793567 |
| 32 | x1.01K | 1009.741959 |
| 33 | x1.26K | 1262.177448 |
| 34 | x1.58K | 1577.721810 |
| 35 | x1.97K | 1972.152263 |
| 36 | x2.47K | 2465.190329 |
| 37 | x3.08K | 3081.487911 |
| 38 | x3.85K | 3851.859889 |
| 39 | x4.81K | 4814.824861 |
| 40 | x6.02K | 6018.531076 |
| 41 | x7.52K | 7523.163845 |
| 42 | x9.40K | 9403.954807 |
| 43 | x11.75K | 11754.943508 |
| 44 | x14.69K | 14693.679385 |
| 45 | x18.37K | 18367.099232 |
| 46 | x22.96K | 22958.874039 |
| 47 | x28.70K | 28698.592549 |
| 48 | x35.87K | 35873.240687 |
| 49 | x44.84K | 44841.550858 |
| 50 | x56.05K | 56051.938573 |
| 51 | x70.06K | 70064.923216 |
| 52 | x87.58K | 87581.154020 |
| 53 | x109.48K | 109476.442525 |
| 54 | x136.85K | 136845.553157 |
| 55 | x171.06K | 171056.941446 |
| 56 | x213.82K | 213821.176807 |
| 57 | x267.28K | 267276.471009 |
| 58 | x334.10K | 334095.588762 |
| 59 | x417.62K | 417619.485952 |
| 60 | x522.02K | 522024.357440 |
| 61 | x652.53K | 652530.446800 |
| 62 | x815.66K | 815663.058500 |
| 63 | x1.02M | 1019578.823125 |
| 64 | x1.27M | 1274473.528906 |
| 65 | x1.59M | 1593091.911132 |
| 66 | x1.99M | 1991364.888916 |
| 67 | x2.49M | 2489206.111144 |
| 68 | x3.11M | 3111507.638931 |
| 69 | x3.89M | 3889384.548663 |
| 70 | x4.86M | 4861730.685829 |
| 71 | x6.08M | 6077163.357286 |
| 72 | x7.60M | 7596454.196608 |
| 73 | x9.50M | 9495567.745760 |
| 74 | x11.87M | 11869459.682200 |
| 75 | x14.84M | 14836824.602750 |
| 76 | x18.55M | 18546030.753437 |
| 77 | x23.18M | 23182538.441796 |
| 78 | x28.98M | 28978173.052245 |
| 79 | x36.22M | 36222716.315307 |
| 80 | x45.28M | 45278395.394134 |
| 81 | x56.60M | 56597994.242667 |
| 82 | x70.75M | 70747492.803334 |
| 83 | x88.43M | 88434366.004167 |
| 84 | x110.54M | 110542957.505209 |
| 85 | x138.18M | 138178696.881511 |
| 86 | x172.72M | 172723371.101889 |
| 87 | x215.90M | 215904213.877361 |
| 88 | x269.88M | 269880267.346701 |
| 89 | x337.35M | 337350334.183377 |
| 90 | x421.69M | 421687917.729221 |
| 91 | x527.11M | 527109897.161526 |
| 92 | x658.89M | 658887371.451908 |
| 93 | x823.61M | 823609214.314885 |
| 94 | x1.03B | 1029511517.893606 |
| 95 | x1.29B | 1286889397.367007 |
| 96 | x1.61B | 1608611746.708759 |
| 97 | x2.01B | 2010764683.385949 |
| 98 | x2.51B | 2513455854.232436 |
| 99 | x3.14B | 3141819817.790545 |
| 100 | x3.93B | 3927274772.238181 |

## Shop Economy Targets

| System | Endgame Price Target |
|---|---:|
| Treadmills | Up to 500T |
| Equipment (Luck) | Up to 1T |
| Starting level items | Up to 1T |
| Toy upgrades | Q+ through level scaling |
| Long-term saved cash | Qn - S |

## Balance Notes

- First Uncommon stays at $2/s.
- Best Ancient default Lv.1 stays at $1M/s.
- Secret, Divine, Celestial, and Ancient have wider income gaps so endgame progression feels meaningful.
- There is a direct $200K/s Lv.1 Default gap between top Celestial and bottom Ancient.
- Large B/T/Q numbers come from upgrades, mutations, and long-term accumulation.
- The x1.25 per level curve is very rewarding. The 1.5x cost growth keeps each level harder than the income it adds, but treadmills and rebirth stay the main walls.
- Robux equipment can be pay-to-win through higher Luck.

## Toy Roster

Final list (2026-11-09). Counts follow the Economy Master Chart (13 / 13 / 11 / 10 / 10 / 9 / 8 / 8 / 8 / 6 = 96). Robux-only toys are still TBA. No brand or character names or likenesses: every toy is a generic, original design (e.g. the Building Brick has no logo on its studs).

| # | Toy | Rarity |
|---:|---|---|
| 1 | Building Brick | Uncommon |
| 2 | Racing Car | Uncommon |
| 3 | Rubber Duck | Uncommon |
| 4 | Yo-Yo | Uncommon |
| 5 | Bouncy Ball | Uncommon |
| 6 | Puzzle Cube | Uncommon |
| 7 | Toy Dinosaur | Uncommon |
| 8 | Teddy Bear | Uncommon |
| 9 | Toy Robot | Uncommon |
| 10 | Jumping Frog | Uncommon |
| 11 | Toy Airplane | Uncommon |
| 12 | Water Gun | Uncommon |
| 13 | Toy Boat | Uncommon |
| 14 | Fashion Doll | Rare |
| 15 | Foam Blaster | Rare |
| 16 | Kite | Rare |
| 17 | Modeling Clay | Rare |
| 18 | Spring Toy | Rare |
| 19 | Toy Drum | Rare |
| 20 | Fortune Ball | Rare |
| 21 | Plush Bunny | Rare |
| 22 | Finger Skateboard | Rare |
| 23 | Mini Basketball Hoop | Rare |
| 24 | Fidget Spinner | Rare |
| 25 | Mini Dollhouse | Rare |
| 26 | Toy Sword | Rare |
| 27 | Monster Truck | Epic |
| 28 | Walkie-Talkies | Epic |
| 29 | Karaoke Microphone | Epic |
| 30 | Toy Cash Register | Epic |
| 31 | Transforming Robot | Epic |
| 32 | RC Helicopter | Epic |
| 33 | Octopus Plush | Epic |
| 34 | Pogo Stick | Epic |
| 35 | Mini Arcade Machine | Epic |
| 36 | Wind-Up Chattering Teeth | Epic |
| 37 | Toy Crossbow | Epic |
| 38 | Unicorn Plush | Legendary |
| 39 | Hatching Egg Pet | Legendary |
| 40 | Snowball Blaster | Legendary |
| 41 | Go-Kart | Legendary |
| 42 | Retro Handheld | Legendary |
| 43 | Toy Train Set | Legendary |
| 44 | Robot Dog | Legendary |
| 45 | Game Controller | Legendary |
| 46 | Rocking Horse | Legendary |
| 47 | Toy Submarine | Legendary |
| 48 | Electric Scooter | Mythic |
| 49 | Jumbo Squish Plush | Mythic |
| 50 | Toy Camera | Mythic |
| 51 | Toy Pirate Ship | Mythic |
| 52 | Bubble Machine | Mythic |
| 53 | Console | Mythic |
| 54 | Lava Lamp | Mythic |
| 55 | Toy Ferris Wheel | Mythic |
| 56 | Capybara Plush | Mythic |
| 57 | Toy Sniper Rifle | Mythic |
| 58 | Superhero Action Figure | Godly |
| 59 | Electric Guitar Toy | Godly |
| 60 | Jetpack Toy | Godly |
| 61 | Gumball Machine | Godly |
| 62 | Remote Control Tank | Godly |
| 63 | Pinball Machine | Godly |
| 64 | Claw Machine | Godly |
| 65 | Light Sword | Godly |
| 66 | Toy Revolver | Godly |
| 67 | Toy Motorcycle | Secret |
| 68 | Treasure Chest | Secret |
| 69 | Ballerina Music Box | Secret |
| 70 | RC Excavator | Secret |
| 71 | Toy Piano | Secret |
| 72 | Toy Fire Truck | Secret |
| 73 | Cotton Candy Machine | Secret |
| 74 | Toy Rocket Launcher | Secret |
| 75 | Jukebox | Divine |
| 76 | Space Shuttle | Divine |
| 77 | Time Machine | Divine |
| 78 | Disco Ball | Divine |
| 79 | Telescope | Divine |
| 80 | Hoverboard | Divine |
| 81 | Brr Brr Patapim (brainrot) | Divine |
| 82 | Ballerina Cappuccina (brainrot) | Divine |
| 83 | Hologram Projector | Celestial |
| 84 | 67 (brainrot) | Celestial |
| 85 | Magic Lamp | Celestial |
| 86 | Crystal Snow Globe | Celestial |
| 87 | Axolotl Plush | Celestial |
| 88 | Toy Hot Air Balloon | Celestial |
| 89 | Skibidi Toilet (brainrot) | Celestial |
| 90 | Strawberry Elephant (brainrot) | Celestial |
| 91 | Pop It | Ancient |
| 92 | Butter Squishy | Ancient |
| 93 | Jack-in-the-Box | Ancient |
| 94 | Holo Trading Card | Ancient |
| 95 | Labubu | Ancient |
| 96 | Toy UFO | Ancient |

### New toys (97-196)

Built and added to the game on 2026-11-16 (CLAUDE.md "100 new toys"). They drop from presents like the first 96 (equal chance among all toys of the rarity), earn money, can be upgraded, sold and stolen, and are in the Index.

**Base incomes (Lv.1 Default, $/s):** each rarity keeps its min-max range; the new toys are spread evenly over the same range, between the first ones (new toy i of n = min + (max - min) * (i + 0.5) / n, rounded). So the money curve per rarity is unchanged, and the average toy of a rarity earns the same as before.

| Rarity | New toy incomes in roster order |
|---|---|
| Uncommon | 3, 5, 6, 8, 10, 12, 14, 15, 17, 19, 21, 22, 24 |
| Rare | 84, 101, 118, 136, 153, 170, 188, 205, 222, 239, 257, 274, 291 |
| Epic | 892, 1,080, 1,260, 1,440, 1,620, 1,810, 1,990, 2,180, 2,360, 2,540, 2,720, 2,910 |
| Legendary | 9,000, 11,000, 13,000, 15,000, 17,000, 19,000, 21,000, 23,000, 25,000, 27,000, 29,000 |
| Mythic | 46,590, 49,770, 52,950, 56,140, 59,320, 62,500, 65,680, 68,860, 72,050, 75,230, 78,410 |
| Godly | 125,000, 135,000, 145,000, 155,000, 165,000, 175,000, 185,000, 195,000, 205,000, 215,000 |
| Secret | 330,560, 341,670, 352,780, 363,890, 375,000, 386,110, 397,220, 408,330, 419,440 |
| Divine | 531,250, 543,750, 556,250, 568,750, 581,250, 593,750, 606,250, 618,750 |
| Celestial | 653,120, 659,380, 665,620, 671,880, 678,120, 684,380, 690,620, 696,880 |
| Ancient | 910,000, 930,000, 950,000, 970,000, 990,000 |

| # | Toy | Rarity |
|---:|---|---|
| 97 | Spinning Top | Uncommon |
| 98 | Candy-Cane Whistle | Uncommon |
| 99 | ABC Wooden Blocks | Uncommon |
| 100 | Marble Bag | Uncommon |
| 101 | Toy Trumpet | Uncommon |
| 102 | Baby Rattle | Uncommon |
| 103 | Squeaky Hammer | Uncommon |
| 104 | Stretchy Sticky Hand | Uncommon |
| 105 | Wind-Up Mouse | Uncommon |
| 106 | Jump Rope | Uncommon |
| 107 | Pull-Along Toy Phone | Uncommon |
| 108 | Crayon Box | Uncommon |
| 109 | Mini Snowman Kit | Uncommon |
| 110 | Magic Drawing Board | Rare |
| 111 | Toy Tea Set | Rare |
| 112 | Paddle Ball | Rare |
| 113 | Toy Xylophone | Rare |
| 114 | Kaleidoscope | Rare |
| 115 | Slime Jar | Rare |
| 116 | Toy Police Car | Rare |
| 117 | Doctor Kit | Rare |
| 118 | Stacking Rings | Rare |
| 119 | Suction-Cup Bow | Rare |
| 120 | Fox Plush | Rare |
| 121 | Marble Run | Rare |
| 122 | Toy Tractor | Rare |
| 123 | Toy Castle | Epic |
| 124 | Chemistry Set | Epic |
| 125 | Mini Bowling Set | Epic |
| 126 | Ice Cream Cart | Epic |
| 127 | Toy Drone | Epic |
| 128 | Laser Tag Set | Epic |
| 129 | Toy Kitchen | Epic |
| 130 | Panda Plush | Epic |
| 131 | Toy Microscope | Epic |
| 132 | Magnetic Dart Board | Epic |
| 133 | RC Speedboat | Epic |
| 134 | Magnetic Fishing Game | Epic |
| 135 | Dragon Plush | Legendary |
| 136 | Toy Carousel | Legendary |
| 137 | Loop Race Track | Legendary |
| 138 | Toy Vending Machine | Legendary |
| 139 | Talking Owl | Legendary |
| 140 | Air Hockey Table | Legendary |
| 141 | Battle Mech | Legendary |
| 142 | Wizard Wand | Legendary |
| 143 | Toy Jet Ski | Legendary |
| 144 | Igloo Playhouse | Legendary |
| 145 | Shark Plush | Legendary |
| 146 | Mini Roller Coaster | Mythic |
| 147 | Popcorn Machine | Mythic |
| 148 | DJ Turntable | Mythic |
| 149 | Robot Spider | Mythic |
| 150 | Knight Armor Set | Mythic |
| 151 | Toy Hovercraft | Mythic |
| 152 | Toy Lighthouse | Mythic |
| 153 | Volcano Science Kit | Mythic |
| 154 | Bumper Car | Mythic |
| 155 | Toy Treehouse | Mythic |
| 156 | Penguin Race Slide | Mythic |
| 157 | Robot Dragon | Godly |
| 158 | Toy Battleship | Godly |
| 159 | Toy Airship | Godly |
| 160 | Minigun Water Blaster | Godly |
| 161 | Robot Battle Arena | Godly |
| 162 | Haunted Dollhouse | Godly |
| 163 | Laser Blaster | Godly |
| 164 | Mini Golf Course | Godly |
| 165 | Space Rover | Godly |
| 166 | Toy Crane Truck | Godly |
| 167 | Mystery Box | Secret |
| 168 | Clock Tower | Secret |
| 169 | Robot Butler | Secret |
| 170 | Ice Palace | Secret |
| 171 | Dragon Egg Incubator | Secret |
| 172 | Toy Fighter Jet | Secret |
| 173 | Carnival Game Booth | Secret |
| 174 | Pirate Cannon | Secret |
| 175 | Gold Mine Cart | Secret |
| 176 | Planetarium Globe | Divine |
| 177 | Phoenix Plush | Divine |
| 178 | Toy Space Station | Divine |
| 179 | Robot Titan | Divine |
| 180 | Cloud Castle | Divine |
| 181 | Unicorn Carriage | Divine |
| 182 | Aurora Lamp | Divine |
| 183 | Mermaid Aquarium | Divine |
| 184 | Solar System Mobile | Celestial |
| 185 | Crystal Dragon | Celestial |
| 186 | Galaxy Jar | Celestial |
| 187 | Comet Racer | Celestial |
| 188 | Moon Bunny Lamp | Celestial |
| 189 | Star Scepter | Celestial |
| 190 | Black Hole Spinner | Celestial |
| 191 | Toy Satellite | Celestial |
| 192 | Golden Mech Titan | Ancient |
| 193 | Lucky Block | Ancient |
| 194 | Ice Crown | Ancient |
| 195 | Crystal Phoenix | Ancient |
| 196 | Infinity Toy Box | Ancient |

### Toy base incomes (Lv.1 Default, $/s)

Assigned 2026-11-09 in roster order (first toy of a rarity = rarity minimum, last = maximum), using the Brainrot Golf values. Source of truth in code: `ReplicatedStorage.Shared.ToyData` (`BaseIncome`).

| Rarity | Incomes in roster order |
|---|---|
| Uncommon | 2, 4, 6, 8, 10, 12, 14, 15, 17, 19, 21, 23, 25 |
| Rare | 75, 94, 113, 131, 150, 169, 188, 206, 225, 244, 263, 281, 300 |
| Epic | 800, 1,020, 1,240, 1,460, 1,680, 1,900, 2,120, 2,340, 2,560, 2,780, 3,000 |
| Legendary | 8,000, 10,440, 12,890, 15,330, 17,780, 20,220, 22,670, 25,110, 27,560, 30,000 |
| Mythic | 45,000, 48,890, 52,780, 56,670, 60,560, 64,440, 68,330, 72,220, 76,110, 80,000 |
| Godly | 120,000, 132,500, 145,000, 157,500, 170,000, 182,500, 195,000, 207,500, 220,000 |
| Secret | 325,000, 339,290, 353,570, 367,860, 382,140, 396,430, 410,710, 425,000 |
| Divine | 525,000, 539,290, 553,570, 567,860, 582,140, 596,430, 610,710, 625,000 |
| Celestial | 650,000, 657,140, 664,290, 671,430, 678,570, 685,710, 692,860, 700,000 |
| Ancient | 900,000, 920,000, 940,000, 960,000, 980,000, 1,000,000 |

Showcase nameplates: every model in `Workspace.Toys` has a `Nameplate` copied from the golf brainrot nameplate (Mutation / $ per second / Rarity / Name, Fredoka One, golf gradients: Gold and Diamond mutation gradients from the golf templates, a matching green one for Emerald; Celestial rainbow and Ancient teal rarity gradients from the golf templates, other rarities built from the golf rarity colours). Plates are world-sized (4.6 × 3.2 studs, `MaxDistance` 45) and adorned to a `NameplateAnchor` attachment at the toy's centre. Each model also has attributes `ToyId`, `Rarity`, `Mutation`, `BaseIncome`, `IncomePerSecond` (= BaseIncome × mutation multiplier, Lv.1). The Uncommon brick folder was renamed from "Brick LEGO" to "Building Brick" (LEGO is a trademark).

IP notes: Labubu was built in the Labubu-style look by the user's choice (2026-11-09: pink furry monster, tall ears, toothy grin; `Assets/Ancient/build_labubu.py`). It is close to Pop Mart's character, so if moderation flags it, change the ears/teeth and rename it in-game. "Pop It" may be a trademark; "Bubble Popper" is the safe in-game name. The Fortune Ball has a white circle with an "8" on the front by the user's choice (2026-11-09), knowing it is close to the Magic 8 Ball trade dress; if Roblox moderation flags it, remove the 8 (`build_fortuneball.py`). The Console is a tall two-tone PS5-style console by the user's choice (2026-11-09; no logos or PlayStation symbols, but close to Sony's design; change it in `build_console.py` if moderation flags it). The 5 Brainrot slots were picked by the user (2026-11-09): Brr Brr Patapim and Ballerina Cappuccina (Divine), 67, Skibidi Toilet and Strawberry Elephant (Celestial). They are the textured Brainrot Golf models, not Blender builds: in Studio each keeps the golf textures (Default = golf Normal, Gold = golf Golden, Diamond = golf Diamond, Emerald = golf Diamond texture tinted green via a `SurfaceAppearance` with `Color = (60,255,120)`), with nameplates and the Galaxy/Molten/Rainbow variants removed, scaled to pod size and turned to face -Z. Mutation VFX (user, 2026-11-09): the shared golf particle sets from `ServerStorage.Brainrots.<any>.Golden/Diamond` (5 emitters, one inside an `Attachment` renamed `MutationVFX`) are copied onto the MeshPart of the Gold and Diamond variants; Emerald gets the Diamond set with every colour moved to hue 0.38 (green). Default has none. Emitter Size, Speed, Acceleration and the attachment offset are multiplied by how much that brainrot was shrunk from its golf size (Brr Brr 0.381, Ballerina 0.531, 67 0.302, Skibidi 0.518, Strawberry Elephant 0.184), so the effect keeps its golf proportions. Because they are textured, don't run `MutationVisuals.Apply` on them (it would change their material); their `Mutation` attribute is set directly. IP: Skibidi Toilet is an existing YouTube character (DaFuq!?Boom!); if moderation or a claim comes up, swap it out.

### Special toys (Santa event, 2026-11-10)

Only from Santa's Gift (Special present: grabbed on a plot during the flying Santa event, which runs **every hour at :00** and drops 3 gifts per server; 20 min unwrap, Instant Unwrap R$149). Each toy has Christmas VFX (snow, sparkles, glow). **No mutations** (Default only, no luck roll). Incomes **double each step** (user, 2026-11-10: bigger curve than the first 60K-150K proposal); the top toy sits just under the best Ancient ($1M/s). **Weighted chances** (user, 2026-11-10): the better the toy, the rarer (`ToyData` `DropWeight`, used by `BrainrotDropConfig.RollBrainrot`; 200k-roll simulation matched). Expected income per gift ≈ $210K/s.

| Toy | Chance | Income Lv.1 | Sell (5×) |
|---|---:|---:|---:|
| Reindeer Plush | 35% | $60K/s | $300K |
| Golden Jingle Bell | 27% | $120K/s | $600K |
| Gingerbread House | 20% | $240K/s | $1.2M |
| Mini Christmas Tree | 12% | $480K/s | $2.4M |
| Toy Santa | 6% | $960K/s | $4.8M |

### Toy model sizes

Toys stand on the plot pods (Golf-era "brainrot stand": 4×4 base, 2.56 tall, 3.8×3.7 top pad). Keep a toy's footprint within ~3.6×3.6 studs so it never overhangs the pad, and aim for 1.5–4 studs of height so it reads from player eye level (5 studs). Each toy is its own folder `Assets/Toy_<Name>/` with `SM_Toy_<Rarity>_<Name>`. Single-colour toys export with a plain material and no texture so mutations can recolour them in Studio (`Color` + `Material`).

## Legacy Brainrot Roster (enemy candidates only)

Brainrots are no longer rewards. Some may come back as plot enemies. Old catalog, kept for reference:

### Uncommon (13)

AgarriniLaPallini, Alessio, BambiniCrostini, CachorritoMelonito, ChillinChili, FluriFlura, Madung, Mateo, Meowl, NooMyExamine, PipiKiwi, PipiPotato, TimCheese

### Rare (13)

AvocadiniAntilopini, AvocadiniGuffo, BananitoDelfinito, BanditoBobrito, BurbalolliLulilolli, ChicleteiraBicicleteira, ChicleteirinaBicicleteirina, FrigoCamelo, Garamararam, KarkerkarKurkur, NoobiniPizzanini, SwagSoda, YesMyExamine

### Epic (11)

BalerinoLololo, BlueberrinniOctopusini, BonecaAmbalabu, BrrBicusDicus, ChimpanziniBananini, EspressoSignora, GanganzelliTrulala, GangsterFootera, JobJobJobSahur, Lerulerulerule, PandacciniBananini

### Legendary (10)

CactoHipopotamo, CavalloVirtuoso, ChefCrabracadabra, DragonCannelloni, KetchuruAndMusturu, OdinDinDinDun, PotHotspot, RhinoToasterino, SalaminoPinguino, TatatataSahur

### Mythic (10)

BombombiniGusini, ElefantoCocofanto, GiraffaCelestre, GorilloWatermelondrillo, LiriliLarila, OrangutiniAnanassini, Pakrahmatmamat, SigmaBoy, TigroligreFrutonni, TikTakSahur

### Godly (9)

CappuccinoAssassino, GlorboFruttodrillo, LaGrandeCombination, LaVaccaSaturnoSaturnita, NuclearoDinosauro, OrcaleroOrcala, QuesadillaCrocodila, TrippiTroppi, TrulimeroTrulicina

### Secret (8)

GraipusMedussi, Los Tralalelitos, Pakrahmatmatina, StrawberrelliFlamingelli, SvininaBombardino, TalpaDiFero, Tralaledon, TricTracBarabum

### Divine (8)

HappyBananaCat, LioneloCactuseli, TirilikalikaTirilikalako, TorrtuginniDragonfrutini, TralalitaTralala, TriplitoTralaleritos, TrippiTroppiTroppaTrippa, ZibraZubraZibralini

### Celestial (8)

Balerina Capucina, Tralalelo Tralala, Bombardiro Crocodilo, Tung Tung Sahur, 69, Happy Banana meme, Smurf cat, Ketupat Kepat

### Ancient (6)

Brr brr patapim, Trollface, Illuminati, Strawberry Elephant, 67, Skibidi Toilet

### Robux (4)

Ben, Esok Sekolah, Nyan Cat, Pepe
