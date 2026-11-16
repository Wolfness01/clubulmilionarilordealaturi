# UI_STYLE.md

How the menus of **Steal a Present!** are built: the "premium studded" look used by the Robux shop v3, the three cash shops (Treadmills / Trails / Equipment), the Rebirth panel v2, the Toy Index, the offline "WELCOME BACK!" screen, the leave gift and the Advent Calendar. Give this file to Claude when asking for a new menu or a restyle: "make it in the UI_STYLE.md look".

Details of each menu (names, ids, backups) are in CLAUDE.md; this file is the recipe.

---

## 0. Workflow (always)

1. **Back up first.** Before restyling an existing gui, copy it to `ServerStorage.Backups."<Name>_<YYYY-MM-DD>"` (and the scripts that drive it). Note the backup in CLAUDE.md.
2. **Keep names.** Scripts find things by name (`buton x`, `buy buton`, `bani`, `poza club`, `Frame main`, `ScrollingFrame`, the `OpenHandler` / `CloseHandler`). A restyle changes looks, never the names or the hierarchy scripts depend on. If a script reads "the first TextLabel" of a button, keep the price label the **first** TextLabel child.
3. **Build the look with a script in Studio** (MCP `execute_luau`), not by hand, so it can be re-run and tuned. Effects that move every frame go in a separate LocalScript in the gui (`ShopFX`, `CashShopFX`, `RebirthFX`, `OfflineEarningsFX`).
4. **Check in a playtest**: open the menu the real way (NPC prompt / side button), screenshot on a PC-sized and a phone-sized window, and check that purchases still resolve (button → product id → `GetProductInfo` price = button text).
5. Compile-check every edited script (`loadstring(source)` returns a function), then save the place and update CLAUDE.md.

---

## 1. Layout and sizing

- **Everything in Scale**, never Offset (positions, sizes, animations). Offsets are whole pixels: an animated Offset jumps pixel by pixel (the VIP card "lag" bug).
- **Wide panel**: `Frame main` with a `UIAspectRatioConstraint` (aspect ~1.6-1.9, `AspectType = FitWithinMaxSize`). A responsive sizer script sets the max size per device:
  - PC: ~0.7 × 0.6 of the screen (shops), ~0.76 × 0.8 (Robux shop). Keep the bottom above ~0.76 so the Money HUD (bottom-left) stays visible in cash shops.
  - Touch landscape: ~0.92 × 0.86. Portrait: ~0.97 × 0.55-0.6.
- When an aspect constraint should follow the parent, use `AspectType = ScaleWithParentSize` (with `FitWithinMaxSize` it can squeeze to the minimum).
- **Rows / cards**: a row carries an `Aspect` attribute (width / height) and the layout module sets its height from the panel width. Grids: compute columns from the width (3 / 4 / 5), centre every row (a lone last card sits in the middle), group cards by a `Section` attribute under the header whose `SectionHeader` attribute matches.
- **Strokes scale with the panel**: every `UIStroke` gets a `BaseThickness` attribute; the layout script sets `Thickness = BaseThickness × panelWidth / reference`, divided by every UIScale above it, so hover / open animations don't change it.
- **Text**: Fredoka (`FredokaOne`) for titles and numbers, `TextScaled` with a `UITextSizeConstraint` max. For a group of similar labels (round buttons, bar titles) give them **one uniform TextSize** (largest that fits all) instead of each scaling alone.
- Any menu opened from a gui with `ResetOnSpawn = false` must also be `ResetOnSpawn = false`, and its OpenHandler looks it up by name on every click.
- `Active = true` on any BillboardGui / Frame whose buttons must get taps.

---

## 2. The look (layers, back to front)

### Panel
- Navy gradient body (`UIGradient`, dark navy → slightly lighter), `UICorner` small (square-ish corners, ~4-12 px equivalent), dark ink `UIStroke`.
- **Faint studs**: ImageLabel `StudTexture` with image `rbxassetid://6927295847` (4×4 light bevelled studs, mostly transparent), `ScaleType = Tile`, `TileSize` set by the layout script so all studs in one menu are the **same size** (≈ 1.3 face heights on bars, `CONFIG.Stud` × section width on panels), white, its own `UICorner`.
- Optional dark inset body (`Body`) for content: slightly darker than the panel, its own faint studs.
- No 9-slice `OuterGlow` ring on scale-sized panels (its corner arcs stick out). Only the Robux shop keeps one (pixel-sized).

### Header
- Studded bar in the menu colour (gradient left → right): Treadmills orange, Trails blue → purple, Equipment green → blue, Rebirth purple, Index blue, Advent red.
- `Gloss` (white, top half, transparency ~0.8 → 1 gradient) + a `Shine` bar that sweeps across every few seconds.
- Big icon popping out of the left end (from the icon pack, bobs + tilts), title in white Fredoka with a thick dark stroke, small subtitle.
- **Close button** `buton x`: red 3D button (see buttons), same `CloseHandler`.

### Cards
1. Dark ink border frame (the card itself).
2. `Face` in the rarity / theme colour: 3-colour vertical `UIGradient`, faint studs, top `Gloss`, bevel `UIStroke` (lighter, inside), `Shine` sweep.
3. Behind the picture: spinning `Rays` image + pulsing `BurstGlow` (soft dot), soft `Shadow` under the item.
4. The item picture (bobs + slight tilt).
5. `Tier` pill (rarity name), item name, `StatPill` with a small icon (Speed / Luck / cash).
6. 3D buy button at the bottom.
- **Top tiers / featured**: spinning `Neon` border (`UIStroke` with a rotating rainbow or gold gradient), sparkles, stronger rays. The best item can get hero effects (starfield, shooting stars, gradient that turns, "★ MOST POWERFUL ★" pill).
- "BEST VALUE" / "NEW!" ribbons as tilted small pills.

### 3D buttons
- `Lip` (dark shade of the colour, offset down) + `Top` (gradient face, gloss, shine sweep), rounded.
- Green = buy / claim, purple = Robux / info (STORE, WHEEL, SOON), blue = Equip, grey = Equipped / Owned / disabled, red = close.
- Label is a direct child `TextLabel` (first), price with the Robux glyph: RichText with Builder Sans `U+E002` before the number ("R$499" → glyph + "499").
- Disabled: grey the `Top` gradient + `Lip`, fade the icon. Don't use a dark overlay (looks like a black bar).

### Rounded-corner clipping (important)
`ClipsDescendants` clips to a **rectangle**, not the `UICorner`. Put `Gloss`, `StudTexture`, `Rays`, `BurstGlow`, `Shine` etc. of a rounded card / button / header inside a **`CornerClip` CanvasGroup** with the same `UICorner` (CanvasGroups do clip to rounded corners). Otherwise every card gets grey corners.

### Colours
- Rarity colours vivid (Uncommon green, Rare blue, Epic purple, Legendary gold/orange, Mythic red/pink, … Ancient teal), gradients 3 stops (light top, base, darker bottom).
- Gold accents for "best" things, white text with a dark stroke everywhere, gradients on big numbers (cash green → light green, Speed orange, Luck green).

### Art
- Icons from the user's pack (`Packs/Free Icon Pack 3.0.1 (Basic)`, "1st Outline 256px"), uploaded **as the group** (Only Bangers Studio) through Open Cloud. Approved upload folders: `Assets/`, `Assets/UI/Shop`, `Renders`, `Packs`.
- Composite art (cash piles, shoe piles, rays, glow rings, sparkles) is drawn with Pillow (`Assets/UI/Shop/make_shop_art.py`) and uploaded; each ImageLabel carries an `Art` attribute so one asset can be swapped everywhere.
- Item pictures = the transparent Blender renders in `Renders/<Category>/`.

---

## 3. Animation (the FX LocalScript)

One LocalScript per gui reads **attributes** set by the build script and animates on `RenderStepped`, **only while the gui is enabled / open**:

| Attribute | Effect |
|---|---|
| `Spin` | rotate (rays, neon border gradient), deg/s |
| `Pulse` | glow transparency / size breathing |
| `Float` | bob in `Position.Y.Scale` (`FloatScale` ~0.02, `FloatSpeed` ~1.6) + tilt (`TiltDeg` ~2.5) |
| `Sweep` | shine bar crosses every few seconds |
| `NeonSpin` | rotate the neon border gradient (~70°/s, not faster) |
| `Shimmer` | gradient title shine (rebuild the gradient only while the shine passes) |
| `Sparkles` / `SparkleColor` | small stars fade in/out around the card (ease in/out) |
| `Twinkle`, `GradSpin`, `Shoot`, `HeroSparkles` | hero card extras |
| `Bob`, `Nudge`, `Turn` | icon bob, arrow nudge, slow turn |

Rules:
- Hover 1.05 / press 0.93 with short tweens on a `UIScale`; no per-frame text resizing, no per-frame UIScale changes on big text (re-lays the text and lags).
- Cache the last size/text in layout functions so tweens don't re-fit text every frame (1 px flicker).
- Idle motion is gentle; urgency only in the last seconds (pulse red, shake).
- **Celebrations** on success (claim / purchase / rebirth): card pop, white flash, 12-16 star burst from the button, a floating "CLAIMED!" / "REDEEMED!", sounds `Pop` 0.35 + `Brainrot Won` 0.25 (+ `WOOW` for big ones). Failure: shake + `UIError`.
- Sounds quiet: `UISwoosh` ~0.1 on open, `UIHover` / `UIClick` on buttons.
- `RenderStepped` doesn't fire while Studio isn't drawing: look at animations in a real playtest.

---

## 4. Menu behaviour

- Open / close through `Shared.MenuGuiController` (slides the HUD away; cash shops keep the Money HUD via `KEEP_MONEY_MENUS`). New menus: add them there and to `EventClient` `CHIP_HIDE_MENUS` so the event chip hides.
- Server logic never moves into the UI: buttons fire the same remotes / `PromptProductPurchase` as before; the FX script only animates.
- Built-in-code guis (`LeaveRewardFX`, `DailyRewards`, roulette…) are created by their LocalScript; never leave a built copy in `StarterGui`.

---

## 5. Reference implementations (copy from these)

| Menu | Gui | Scripts |
|---|---|---|
| Robux shop v3 | `StarterGui."robux shop"` | `ShopLayout` (module), `ShopFX`, `RobuxShopResponsive`, `RobuxShopClient` |
| Cash shops v2 | `StarterGui.Shops.Treadmills / Trails / Equipment` | `CashShopFX` (template `ServerStorage.Backups.CashShopFX_Template`), `ResponsiveShopSizer`, `ShopBuyClient` |
| Rebirth v2 | `StarterGui.Rebirth` | `RebirthFX`, `RebirthClient` |
| Toy Index v4 | `StarterGui.Index` | `IndexController` (templates in `Index.Templates`) |
| Offline earnings | `StarterGui."jucarii offline"` | `OfflineEarningsFX`, `OfflineIncomeClient` |
| Leave gift / Advent / Daily | built in code | `LeaveRewardClient`, `DailyRewardClient` |

## 6. Short prompt to reuse

> Restyle / build `<menu>` in the UI_STYLE.md look: back it up first, keep all names the scripts use, wide navy studded panel with a coloured studded header (gloss + shine, icon, red 3D X), cards with ink border + gradient face + studs + gloss + rays/glow + shadow + 3D button, neon border on the best items, CornerClip for rounded pieces, everything in Scale, effects in an FX LocalScript driven by attributes and running only while open, celebration on success. Check it in a playtest on PC and phone sizes, then update CLAUDE.md.
