# UI Style Guide — Steal a Present!

How we build and style every UI in the game: screen menus, HUD, popups, in-world signs and boards. It's distilled from what the user approved (Robux shop v3, cash shops v2, Toy Index v4, Rebirth v2, leave gift v2, HUD v2, side panel v3, event countdown, leaderboards v2). Use it for anything new and match it.

## 1. Principles

- **Simple content, premium look.** Show one thing clearly. Panels packed with information get rejected ("too loaded"). Keep the information small and make the look rich.
- **Alive, never static.** Everything has a gentle idle motion (bob, tilt, rays, shine sweep), pops when a value changes and celebrates when something happens. Motion is always smooth, never jumpy or laggy.
- **Christmas toy-box feel.** Chunky, bright, rounded shapes, Lego-style studs, gold accents, candy colours, snow and lights.
- **Readable everywhere.** Phone, PC and console; day and Night (`LightInfluence = 0` on world UI); from both sides and any angle for world text.
- **Cheap.** Effects run only while the UI is open or near the camera. No per-frame work on hidden things.

## 2. Typography

- **Font:** Fredoka One (`Enum.Font.FredokaOne`) for everything players read.
- **Text stroke:** thick black stroke on every label (`UIStroke`, colour ink `(12,14,30)`). It scales with the panel: `BaseThickness` attribute × panel width / reference width (`ShopLayout`, `CashShopFX`, `RebirthFX`). On world SurfaceGuis use fixed px (3-9).
- **Text gradients:** titles get a vertical `UIGradient` (white → pale gold `(255,236,160)`, or the theme gradient). A white shimmer passes across titles from time to time.
- **Uniform sizes:** labels of the same kind share one TextSize (largest that fits all; `SidePanelClient` "UNIFORM TEXT"). Use `TextScaled` plus `UITextSizeConstraint` (MaxTextSize) for names and values that vary in length.
- **Robux price:** the Builder Sans glyph `U+E002`, never "R$" in the UI. RichText: `<font family="rbxasset://fonts/families/BuilderSans.json">` + glyph + `</font>` + number, or a separate glyph label centred with the number (`ShopLayout.LayoutButton`). Write the TextLabel first and the glyph after (VipClient writes into the first TextLabel).
- **Numbers:** `Shared.Format.formatNumber` (K, M, B, T, Qd…). Money is `$` + number.

## 3. Colour

- **Dark panels:** navy gradients, e.g. panel `(28,30,36)` → `(58,62,72)` outer; navy `(24,28,52)` → `(8,10,22)`. Bright content sits on dark backgrounds.
- **Theme colour per screen / event / board:** a pair `ColorA` (light) → `ColorB` (dark), plus `Dark` for backgrounds. In use:
  - Cash: green `(110,240,120)` → `(20,160,75)`
  - Speed: yellow → orange `(255,220,70)` → `(255,120,25)`
  - Playtime / Index: sky blue → blue `(120,215,255)` → `(60,110,255)`
  - Robux / Rebirth NEXT: pink → purple `(255,130,220)` → `(165,70,255)`
  - Shop bar: pink → red, lip `(150,0,60)`
- **Gold accents** `(255,200,70)` / `(255,225,90)` → `(235,150,20)`: trims, crowns, "BEST VALUE", first place.
- **Podium:** gold `(255,225,90)→(235,150,20)`, silver `(235,242,255)→(150,165,190)`, bronze `(255,185,120)→(185,95,40)`.
- **Mutations:** Gold `(255,215,90)`, Emerald `(70,255,130)`, Diamond `(150,215,255)`. Rarity colours come from the shared rarity tables.
- **Disabled:** grey the button's Top gradient and Lip and fade its icon. **Never** lay a dark overlay on top (it looked like a black bar).
- **Buttons:** green = buy / claim / confirm, purple = Robux or info (STORE, WHEEL, SOON), blue = Equip, grey = Equipped / Owned / Claimed, red = close (X).

## 4. Building blocks

### Studs
- Image `rbxassetid://6927295847` (the user's "Studs" decal), `ScaleType = Tile`, white. Studs on headers and buttons are clear. On bodies, cards and cells they're faint (`ImageTransparency` 0.55-0.9).
- Keep one stud size per screen (Index: `CONFIG.Stud` = 0.048 of the section width; `TileSize` is set per object by the script).
- Studs drawn with UI frames looked bad: always use the image.

### Panel
- Outer frame: dark gradient + faint studs + rounded corners.
- **Header:** a studded bar in the theme gradient, with gloss on the top half (white, transparency 0.55 → 1), a shine sweep, a big icon popping out of the left end (bobbing and tilting), the title and a subtitle.
- **Close X:** red 3D button (Lip + Top), top right, same `CloseHandler`.
- **Wide panels** for menus (aspect ~1.6-1.9, `UIAspectRatioConstraint` FitWithinMaxSize), plus a tab rail on the left when there are sections.
- **Sizing:** PC max ~0.7-0.76 × 0.6-0.8 of the screen; leave the Money HUD (bottom left) visible in cash shops. Touch landscape 0.92 × 0.86, portrait 0.97 × 0.55-0.6.

### Card (shop item, reward tile, Index cell)
1. **Ink border:** a dark outer frame, or a UIStroke in ink.
2. **Face:** gradient in the rarity or theme colour (3 stops for premium cards).
3. Faint studs, top gloss, bevel stroke.
4. **Behind the picture:** spinning `Rays` (`72026057244482`) + pulsing `BurstGlow` + soft `Shadow` under the item.
5. **Picture:** bobs and tilts (Scale only, see §6).
6. **Pills:** tier / stat pills (dark pill + icon); the price on a 3D button.
7. **Shine:** sweeps across every few seconds.
8. **Top tier / featured** cards get a **neon border**: a rotating rainbow or theme `UIStroke` gradient, sparkles and an outer glow. The hero card (e.g. Cosmic) gets more: a starfield, two ray layers, shooting stars and a "★ MOST POWERFUL ★" pill.
9. **Ribbons:** "BEST VALUE" on the most-per-Robux tier.

### 3D button
- `Lip` (dark, offset down) + `Top` (gradient, gloss, shine sweep). Hover scale 1.05, press 0.93 (UIScale tween, not per frame).
- The label is the button's **first** TextLabel; the scripts find buttons by name.

### Rounded-corner clipping (important)
- `ClipsDescendants` clips to a rectangle, not to a `UICorner`. Put gloss, studs, rays, glows and shines on a rounded card inside a **`CornerClip` CanvasGroup** with the same UICorner, or you get grey square corners.
- **But a CanvasGroup re-renders every frame while anything inside it moves** (a sweeping shine, turning rays). One or two are fine; a scrolling list of cards each with its own animated CanvasGroup lags (Advent Calendar v3, 2026-11-16). Cheaper way, used there: give each overlay (studs ImageLabel, gloss Frame, shine Frame) its **own copy of the parent's UICorner** (Frames and ImageLabels clip themselves to it), make the shine a light band in a `UIGradient` and slide its `Offset`, and keep rotating rays as a round burst sized inside the card (no clip needed). Never pulse a UIScale over text every frame: pulse a glow image instead.

### Pills and badges
- Count pill: dark rounded, white text (green when complete).
- Red "!" badge: a round red Frame with "!" that pops once every ~3s (×1.35 + small wiggle). No constant pulsing.
- Round badges are the only fully round corners on square-styled screens (Index v4 uses 4 px corners everywhere else).

## 5. Icons and art

- **Icon pack:** "Free Icon Pack 3.0.1 (Basic)", style **1st Outline 256px**, uploaded as the group (Only Bangers Studio). Ids in use:
  - Cash `139793192158439`, Lightning `125122383557764`, Clover `117143081884055`, Friend `139170718201095`, Add Player `128280186154639`
  - Blue Book `133970690915849`, Red Bag `124355743823353`, Rebirth `104371679032338`, Wheel `119409309845196`, Calendar `131298297224259`, Gift `70441756016584`
  - Golden Star `99689484943288`, Golden Ticket `105543545079272`, Codes `115731954972329`, Music ON `133694146728334` / OFF `113280735634016`, Crown `95493906048967`
- **Shop art** (`Assets/UI/Shop/make_shop_art.py`): Rays `72026057244482`, GlowRing `102959445677400` (pixel-sized only), Sparkle `79161033847078`, cash and speed piles. Images carry an `Art` attribute so they can be swapped by key.
- **Particle sprites:** Soft `81428971815236`, Twinkle `106677761689615`, Star `87160903308215`, Snowflake `71053864352324`.
- **Renders** (equipment, trails, enemies) come from `Renders/<Category>/`, uploaded as the group.
- **No emoji** in titles when a pack icon exists. An emoji is only a fallback until the icon is uploaded.
- **Upload folders:** `Assets/UI/Shop` and `Renders` are approved for Open Cloud uploads. `Packs` and `Assets/UI` are **not** (the user must approve a folder in Assistant Settings → MCP Permissions first).

## 6. Animation rules

- **Animate positions with Scale, never Offset.** Offsets are whole pixels, so bobbing looked laggy (Robux shop VIP fix).
- **Never change a UIScale every frame on a panel with text** (it re-lays the text and lags). Tween it on events: open, hover, press, pop.
- Drive idle effects from **attributes** set at build time (`Spin`, `Pulse`, `Float`, `Sweep`, `NeonSpin`, `Shimmer`, `Sparkles`, `Twinkle`, `Bob`, `Nudge`…) with one FX script per gui (`ShopFX`, `CashShopFX`, `RebirthFX`). It runs only while the gui is enabled.
- **Typical speeds:** rays 10-20°/s, neon border ~70°/s, float ~1.6 Hz with Scale amplitude ~0.02, shine every 3-5 s lasting ~1 s, badge pop every 3 s.
- **Opening:** pop or slide in with Back-Out (0.35-0.5 s), a white flash for big moments.
- **Celebrations:** flash + card pop + a star burst from the button + floating text ("CLAIMED!", "REDEEMED!"), with confetti scaled to the importance (spin wheel tiers: 18-70 pieces).
- **Value changes:** count up (money 0.6 s up, 0.3 s down; HUD numbers wait for the flying popups), and pop the changed label.
- **Urgency:** in the last seconds, turn red, pulse and shake.
- **Endings:** fade or slide out softly (no Back-In shrink), and pulse twice before closing.

## 7. Layout and plumbing

- **Scale sizing everywhere** (`UDim2.fromScale`). Use `UIAspectRatioConstraint` for squares and fixed ratios; use `AspectType = ScaleWithParentSize` when FitWithinMaxSize squeezes it (music control fix).
- **Menus opened from non-resetting guis** must be `ResetOnSpawn = false`, and handlers look the menu up by name on every click. Otherwise the button opens a destroyed copy after the first respawn.
- Open and close menus through `Shared.MenuGuiController.Open`. It hides the HUD, except the Money row in cash shops (`KEEP_MONEY_MENUS`).
- **DisplayOrder layers:** event chip 5 (hidden under menus and FX) · menus default · leave gift 1700 · run result 1750 · event announce 1790. Overlays must not cover the plot banner, roulette or shops.
- **Mobile:** any `BillboardGui` with buttons needs `Active = true`. Custom prompts show **TAP** (one press) or **HOLD**. Every prompt is one press now.
- **Built in code vs StarterGui:** popups that are built entirely in code (`LeaveRewardFX`, `RunResultFX`, `EventFX`, the leaderboards) must **never** have a copy left in StarterGui.
- **Backups:** before restyling a gui, copy the old one to `ServerStorage.Backups."<Name>_<date>"` (and `_v2`, `_v3` for later rounds), with its scripts disabled.
- **Keep names:** keep instance and button names the scripts look up (`buy buton`, `bani`, `poza club`, `Frame main`, `buton x`…). Restyle the looks, not the wiring.

## 8. World UI (signs, boards, countdowns)

- **SurfaceGui / BillboardGui:** `LightInfluence = 0`, a `MaxDistance` limit, built on the client and parented to PlayerGui with `Adornee` (or local), and `ResetOnSpawn = false`. **A BillboardGui inside a Folder in PlayerGui is never drawn**, so parent it straight to PlayerGui.
- Shape the UI to the scene: text curving along the garland (event countdown), a title "crest" sign above a board, physical frames.
- **Physical dressing:** gold trim, candy-cane posts (red/white cylinder segments), snow caps and piles, a bauble topper, Neon glow strips in the theme colour (pulsed on the client), and Christmas bulbs tagged `ChristmasBulb` with `BulbIndex` / `BaseColor` / `BulbLight` / `BulbSparkle` (animated by `ChristmasLightsClient`, one string per parent model).
- **Readable from the side they face.** When text could be seen from behind, mirror it or reorder the letters.
- **Animate only near the camera** (~150-300 studs), and only through local properties.

## 9. Sound (UI)

- Quiet by default; the user often asks for things to be quieter.
  - `UISwoosh` 0.06-0.1 on open
  - `Pop` 0.1-0.35 on tiles and pops
  - `RankClimb01-09` 0.09-0.15 for rising steps
  - `Brainrot Won` 0.14-0.25 to celebrate
  - `WOOW` only for big moments
  - `UIError` on failure
- Play one-shots as **fresh clones**, not by rewinding a shared Sound.
- Any audio must be group-owned (or allowed for the universe), or it won't load.

## 10. Performance checklist

- Effects only while visible or nearby (`RenderStepped` connected while open, distance checks for world UI).
- **Never scan `Workspace:GetDescendants()` on a timer** (it caused a ~90 ms hitch every 2 s). Use tags and `DescendantAdded`.
- Preload images the first time a big screen opens (`ContentProvider:PreloadAsync`), so scrolling never shows blanks.
- Cache thumbnails (`GetUserThumbnailAsync`) per userId.
- Stay under the 200-locals-per-script limit: use `do … end` blocks and modules.
