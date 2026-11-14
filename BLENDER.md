# BLENDER.md

Rules for every 3D asset made in Blender for **Steal a Present!**. Goal: light, readable, low-poly Roblox-style models.

> **Studs are ON HOLD.** Ignore all stud rules below (style bullet, Stud Texture section, checklist item 4) until the user turns them back on. Model plain surfaces for now.
>
> **Exception being tested:** the base present uses **modeled studs** (4 × 8-sided cylinders, 0.6 wide, 0.18 tall, on the lid corners, merged into the wrap mesh so they take the rarity color). Current version: `Assets/Presents/SM_Present_Studs.fbx` (364 tris). The plain version `Assets/Presents/SM_Present_Base.fbx` is kept as a fallback (all present files now live flat in `Assets/Presents/`).

## Style

- Blocky low-poly shapes and chunky proportions, readable from far away and at small size on a phone.
- Flat or lightly smoothed shading. Use bevels only on silhouettes that need them (1 segment).
- A few solid colors per model from the shared palette. No photoreal textures.
- **Studs on top surfaces only** (upward-facing flat faces: floors, plot tops, platform tops, present lids, treadmill decks). Sides and bottoms are plain.
- Christmas palette: snow white, ice blue, pine green, candy red, gold, warm wood brown, plus rarity accent colors.

**Rarity presents (2026-11-09):** `Assets/Presents/build_presents.py` builds one present per rarity from the plain base (`SM_Present_Wrap` + `SM_Present_Ribbon` in `Assets/Presents/SM_Present_Base.blend`) **flat into `Assets/Presents/`** (`SM_Present_<Rarity>.fbx/.blend`, `T_Present_<Rarity>.png` 256², 276 tris), so all presents mass-import at once (user, 2026-11-09). `SM_Present_Base.fbx` and `SM_Present_Studs.fbx` sit in the same folder; skip them when mass-importing. Wrap = textured (gradient/holo/stars from the user's swatch picture, every face shows the full tile; gradient tops use the top colour), ribbon = plain colour to set in Studio: Uncommon/Epic/Mythic gold (255,205,60), Rare/Godly/Divine/Celestial/Ancient white, Legendary/Secret red (200,30,40). Scale 0.80 → 1.29 (footprint 2.1 → 3.4 studs, height 2.5 → 4.0), so all fit the pod pad.

**Ice Skates (default equipment, 2026-11-09):** `Assets/Equip_IceSkates/` (`build_iceskates.py`, `SM_Equip_IceSkate.fbx/.blend`, palette `T_IceSkate.png`, 720 tris, 1.26 × 1.76 × 1.85 studs). ONE symmetric skate worn twice: in Studio make an Accessory per foot whose Handle has an Attachment named `LeftFootAttachment` / `RightFootAttachment`, placed at the **foot sole = 0.45 studs above the blade bottom** (the mesh centre is not the foot). Fitted to the default R15 rig (foot 1.0 × 0.31 × 1.0, lower leg 1.0 × 1.3 × 0.97): the boot wraps the foot and shin up to the fluffy cuff. The blade hangs 0.45 studs below the foot, so raise `Humanoid.HipHeight` by 0.45 while skates are worn or the blade sinks into the floor. In Studio the worn skates are scaled to 0.85 (sole attachment and HipLift scaled with them: 0.38).

**Vehicle equipment (2026-11-09):** `Assets/Equip_Vehicles/build_vehicles.py` (`ITEM = "Snowboard" | "Ski" | "Sled" | None`) builds each into its own folder `Assets/Equip_<Item>/` (FBX + .blend + palette PNG). Facing -Y, origin bottom centre.
- **Snowboard** `SM_Equip_Snowboard` (488 tris, 1.28 × 4.40 × 0.80): red deck with white candy stripes, upturned nose/tail, steel edge, two bindings at y = ±0.75 with highbacks on +X. Rider stands **sideways** (body turned 90°), deck top at z = 0.12.
- **Ski** `SM_Equip_Ski` (264 tris, 0.38 × 4.35 × 0.44, one ski, worn per foot like the skates, binding centre at y = 0, sole z = 0.16). No poles (user removed them).
- **Sled** `SM_Equip_Sled` (1,416 tris, 2.18 × 5.99 × 1.85): steel runners curled at the front, wooden slat deck, red rails, white seat cushion (seat top z ≈ 0.68), seat back, **turbo engine** behind the seat (metal body, ice-blue rings, nozzle, fins). `SM_Equip_Sled_Flame` (32 tris) is separate: set it to Neon and scale/flicker it when boosting. Rider **sits**, legs forward.

**Snowmobile (2026-11-10):** `Assets/Equipment/Equip_Snowmobile/` (`build_snowmobile.py`, run headless: `blender --background --factory-startup --python build_snowmobile.py`; `SM_Equip_Snowmobile.fbx/.blend`, palette `T_Snowmobile.png`, renders `Render_Snowmobile*.png`). 1,332 tris total, 4.20 × 6.18 × 2.29 studs (wide running boards), facing -Y, origin bottom centre. Christmas snowmobile: red hood with white candy-cane stripes and gold trim, two front steering skis on spindles/A-arms, rubber rear track with lugs + bogie wheels, green seat with white piping, handlebar with black grips + red hand guards, steel footboards with gold toe rails, rear gold rack carrying a wrapped red/gold present, snow flap. Three meshes: `SM_Equip_Snowmobile` (main, 1,152), `_Windshield` (set Glass + transparency in Studio), `_Lights` (headlight + taillight, set Neon). Rider sits astride: seat top z = 1.25, hips around y = +0.55 (behind origin), feet on the running boards (top z = 0.3, x ±0.72..2.07, y -0.95..1.45), grips at (±0.82, -0.85, 2.12). The boards were first 0.5 high and narrow; fitting the default R15 rider showed the legs need ~1 stud of drop and knees splayed out (shins outside the ±0.75 tunnel, the R15 foot is 1 stud wide), so they were lowered and widened.

**Bat (2026-11-09):** `Assets/Tool_Bat/` (`SM_Tool_Bat.fbx/.blend`, palette `T_Bat.png`, 484 tris, 0.66 × 0.66 × 3.55 studs). Wooden, dark knob, red/white candy-stripe grip tape, dark band, rounded end. Modeled along +Z (Studio +Y), origin = knob bottom; it becomes the Bat tool's `Handle`.

**Starter Treadmill (2026-11-09):** `Assets/Treadmill_Starter/` (`build_treadmill.py`, `SM_Treadmill_Starter.fbx/.blend`). Two meshes in one FBX: `SM_Treadmill_Starter` (frame, 1,472 tris, candy-red body, white trim, candy-cane uprights, console with ice-blue screen, gold star; colours from the palette `T_Treadmill_Starter.png`, 4×4 cells of 64 px) and `SM_Treadmill_Starter_Belt` (12 tris, 2.6 × 6 studs, top at z = 0.71, texture `T_Treadmill_Belt.png` = 2 studs per tile: dark slats every 0.5 stud + dashed white edges so motion reads). Overall 3.7 × 8.0 × 5.2 studs, front (console) = -Y, the runner faces it and the belt top moves toward +Y. FBX can't carry UV animation, so in Studio the belt scrolls via a `Texture` on its Top face (`StudsPerTileU` = 2.6, `StudsPerTileV` = 2) with `OffsetStudsV` animated client-side; the .blend previews it (driver on the belt material's Mapping node, 8 studs/s, 24-frame seamless loop). **Other tiers:** copy the script, change `TIER` and `PALETTE` (same shape, new palette image; the belt texture is shared). Tier themes (user, 2026-11-09; shown name / internal key: decor, VFX done in Studio): Candy / Iron: lollipop topper, gumdrops, frosting drips, lollipops; pink rail lights. Ocean / Copper: starfish, coral, shell, seaweed; bubbles, aqua lights. Ice / Gold: crystal topper, icicles, snow cap, crystal clusters; crystal core, ice lights. Toxic / Fire: radiation sign, barrels, hazard stripes; slime puddle and drips, barrel ooze. Lava / Ice: volcano, rocks, horns; lava cracks, glowing upright stripes, crater. Gold / Neon: crown, gems, coin stacks; big diamond, gold lights. Hacker / Jade: monitor topper, keyboard with glowing WASD, server towers; falling-code strips, LEDs. Cyberpunk / Star: hexagon sign, fins, light pylons; cyan and magenta neon. Cosmic / Galaxy: ringed planet, moons, stars on posts; stars, planet ring. Default / Wood = the Starter model. Name each template after the internal key in `TreadmillData.Models` (e.g. `Models.Iron = "Candy"`).

**Themed treadmills (2026-11-09):** `Assets/Treadmill_Themes/build_treadmill_themes.py` builds 9 themes into `Assets/Treadmill_<Theme>/`: **Candy, Ocean, Ice, Toxic, Lava, Gold, Hacker, Cyberpunk, Cosmic**. Run `exec(open(path).read(), {"THEME": "Lava", "__name__": "__main__"})`; it starts an empty file, builds, exports the FBX, renders `Render_Treadmill_<Theme>.png` (transparent, for the shop) and saves the .blend. The base frame and belt are identical to the Starter and centred with the Starter's offset (every theme is 3.7 × 8.01 studs, belt top 0.71, height 4.97–5.34, 1.8K–3.2K tris). Themes only add decorations (topper in place of the star, hood/rear-corner props, rail details) inside the same footprint. Each FBX holds `SM_Treadmill_<Theme>` (palette `T_Treadmill_<Theme>.png`), `SM_Treadmill_<Theme>_Belt` (its own belt tile `T_Treadmill_Belt_<Theme>.png`, same 2-studs-per-tile layout as the Starter, so the same `BeltTexture` scroll works with the themed texture) and `SM_Treadmill_<Theme>_Glow1` / `_Glow2`: the glow ("VFX") meshes. In Studio set the Glow parts to `Material = Neon`, `Color` = the theme's `glow1`/`glow2` colour in the script's `THEMES` table, `CanCollide = false`. Each theme also lists suggested ParticleEmitters (`particles`); these are not built yet.

**Event Santa sleigh (2026-11-10):** `Assets/Event_SantaSleigh/build_santa_sleigh.py` (headless: `blender --background --factory-startup --python build_santa_sleigh.py`) → `SM_Event_SantaSleigh.fbx/.blend`, palette `T_SantaSleigh.png`, renders. Jolly seated Santa, red/gold sleigh with curled runners, lanterns, sack of presents, 4 reindeer (dark noses, antlers, red harness, gold bells, green blankets). One mesh per moving piece (25, 11.8K tris; Sleigh 2.9K), hinged pieces have their origin at the hinge; the script also writes `hinges_studio.json` (hinge offset from each part's bounding-box centre in Studio axes = (-x, z, y)); copy it into `SantaEventData.Hinges` after changing the model. **Special toys (2026-11-10):** `Assets/Special/` (flat, like the other rarity folders): `build_<toy>.py` per toy (toy_lib) + runner `build_special_toys.py` (headless: `blender --background --factory-startup --python build_special_toys.py [-- ToyName]`; saves .blend, exports FBX, writes `<NAME>_colors.json` = part colours + Neon parts, renders `Render_<NAME>.png`). Reindeer Plush, Golden Jingle Bell (`SCALE` 1.2), Gingerbread House, Mini Christmas Tree, Toy Santa: 2.2-2.9K tris, ≤3.4 studs wide, 3.1-3.9 tall. Default only (no mutation variants). **Santa's Gift** (`Assets/Event_SantaSleigh/build_present_santagift.py`, output in the same folder) is built from `Assets/Presents/SM_Present_Base.blend` like the rarity presents.

**Shared build library (2026-11-14):** `Assets/_Shared/gear_lib.py` is used by the 8 new equipment and 6 new enemy build scripts (see CLAUDE.md "New enemies + equipment"). It has the Builder (box / profile / cyl / ball / strut / tube, palette UVs), `finish_static` (equipment: every part rests on z 0, FBX + .blend + `<name>_info.json` with hinges in Studio axes), `build_rig` + `finish_rig` (enemies: one mesh per bone named like the bone, armature exported with the meshes), `biped_bones` / `quad_bones` (R15 chains; four-legged = arms are the front legs) and `shop_render` (1024² transparent, orthographic, framed on the model, written to `Renders/<Category>/`).

## Triangle Budgets

Roblox's hard limit is **20,000 triangles per MeshPart**. Our budgets sit far below it so servers with many plots, presents, and enemies stay smooth on mobile.

| Asset type | Target tris | Max tris |
|---|---:|---:|
| Small prop (candy cane, ornament, sign) | 50 - 300 | 500 |
| Present (any rarity; one shared base mesh + recolors) | 100 - 400 | 600 |
| Toy (plot reward) | 500 - 2,000 | 3,000 |
| Equipment (skates, snowboard, ski, sled) | 200 - 1,000 | 1,500 |
| Bat | 100 - 400 | 600 |
| Treadmill | 800 - 2,500 | 4,000 |
| Enemy (rigged) | 2,000 - 5,000 | 8,000 |
| Boss enemy (Santa, Tree Golem) | 4,000 - 8,000 | 10,000 |
| Environment piece (tree, rock, fence, lamp) | 100 - 800 | 1,500 |
| Plot structure / building | 1,000 - 4,000 | 6,000 |

Rules:
- Check the count in Blender (**Viewport Overlays → Statistics**) after triangulating. Report the final count when delivering an asset.
- Repeated objects (trees, fences, presents) must reuse one mesh so Roblox instances it. Don't bake copies into one big mesh.
- Split a model into separate MeshParts only when parts must move, change color, or need different collision.

## Stud Texture (top surfaces) — ON HOLD, do not apply

- One shared **stud tile texture** (`T_Stud`, seamless, 1 stud per tile, 256×256) is used everywhere, so it's uploaded once.
- **Large flat areas** (plot floors, ground, platforms): use Roblox **Parts** in Studio with a `Texture` instance on the Top face (`StudsPerTileU/V = 1`). This is cheaper and easier than modelling floors.
- **Meshes with studded tops**: put the model's colors and the stud tile in a small texture atlas (max 512×512), and UV the top faces so one stud = one tile. Verify the tiling on the first import and record the working setup here.
- Never model studs as geometry, except on hero items seen up close (e.g. a toy brick), and then at most 6-sided cylinders.

## Textures and Materials

- One material per mesh where possible; at most 2.
- Texture size: 256×256 for small items, 512×512 for most assets, 1024×1024 only for bosses or plot buildings. Roblox caps uploads at 1024×1024.
- Prefer a shared palette atlas (`T_Palette`, color swatches) so many assets share one image.
- **Untextured materials import white/grey.** The Studio 3D Importer ignores a material's base colour when it has no image texture (Building Brick, 2026-11-09). For single-colour toys, set the MeshPart `Color` in Studio after import (the default colour is noted in each toy's build script as `COLOR`); multi-colour models use the palette texture as the enemies do.
- Rarity and mutation looks (Gold, Emerald, Diamond) are done in Studio (color, material, `SurfaceAppearance`, VFX), **not** as separate meshes.

## Scale and Orientation

- **1 Blender unit = 1 stud. Verified 2026-11-09:** a 1×1×1 Blender cube (metric, unit scale 1.0) exported with the FBX settings below imports into Roblox Studio at Size `1, 1, 1` with the default 3D Importer settings. No extra scaling needed.
- Reference sizes: character ≈ 5 studs tall; present ≈ 2-3 studs (rarity can scale it up); treadmill ≈ 6 × 3 studs; plot slot ≈ 6 × 6 studs.
- Origin at the **bottom center** of the object. Apply all transforms (Ctrl+A → All Transforms) before export.
- **Facing verified:** characters modeled facing Blender **-Y** (front view) import into Studio facing forward with these settings (Gingerbread Man, 2026-11-09). Character's left = Blender +X.
- **Imported pivots come in rotated (Present, 2026-11-09).** Parts import upright, but the MeshPart `PivotOffset` carries the FBX axis swap (90° about X, plus the origin offset). Scripts that `PivotTo` the model then lay it on its side. After import, set `PivotOffset = CFrame.new()` on the parts (or at least on the PrimaryPart).
- Export **FBX**: Forward = -Z, Up = Y, Apply Scalings = FBX All, Selected Objects only, Mesh (+ Armature for rigs). Turn off Leaf Bones.

## Rigged Enemies

- Use an R15-compatible armature where possible so standard Roblox animations and the `Humanoid` work. Custom rigs are allowed for non-humanoid enemies (Penguin, Yeti, Present Mimic, Tree Golem).
- At most 4 bone influences per vertex. Keep bone counts low (a humanoid ≈ 15-20 bones).
- The collision/hitbox is a simple invisible Part in Studio, not the mesh (`CollisionFidelity = Box` on visual meshes).
- **Verified Studio import result (Gingerbread, 2026-11-09):** the 3D Importer turns our R15-named parts + bones into a rigid rig: one MeshPart per body part joined by `Motor6D`s, a transparent 2×2×1 `RootPart` at the **feet** (where the `Root` bone is), and an `AnimationController`. To make it a working enemy:
  1. Rename `RootPart` → `HumanoidRootPart`, move it up 2 studs to the hips and recompute `LowerTorsoMotor6D.C0` so the body doesn't move; `CanCollide = false`.
  2. Replace `AnimationController` with a `Humanoid` (`RigType = R15`, `HipHeight = 1`, with an `Animator`), set `PrimaryPart`.
  3. Only Head/UpperTorso/LowerTorso collide. Standard R15 animations (e.g. walk `507777826`) play on it correctly.
  4. Place it on solid ground; unanchored models in empty space fall and get deleted in Play.
- **Extra bones are allowed** beyond R15 (Ice Yeti: `Jaw` and `EyeGlow`, both children of `Head`). Give each extra bone its own same-named mesh object so the importer makes a separate MeshPart + Motor6D. Yeti jaw opens with **positive** local X rotation (+28° ≈ 1 stud drop). Set `EyeGlow` to `Material = Neon` in Studio.
- Big enemies need their own `HipHeight`: put the HumanoidRootPart center at hip level (Yeti hips at 3.0 studs → HRP center ~3.4, `HipHeight` ≈ 2.4).
- **Do NOT export a `HumanoidRootPart` mesh.** The 3D Importer brings it in as a visible box over the torso. Keep the `HumanoidRootNode` bone, but add the `HumanoidRootPart` (invisible 2×2×1 Part, `Transparency = 1`, `CanCollide = false`) in Studio when setting up the enemy's `Humanoid`.
- Each block-built enemy has a `build_<name>.py` in its asset folder (box list + bones + palette). Edit the box list and re-run it to change the model, then save the .blend and export as before.
- **Never use `bpy.data.libraries.write` with a temp scene** to save one asset's .blend: it crashed Blender (2026-11-09, Polar Bear). Save each asset's .blend with `save_as_mainfile` from a scene that holds only that asset.
- Roblox lighting washes out colors compared with Blender. Pick palette colors a little darker and more saturated than they should look (e.g. cookie brown `150, 78, 32`).

## Naming

```text
SM_<Category>_<Name>        static mesh      SM_Present_Base, SM_Prop_CandyCane
SK_Enemy_<Name>             skinned enemy    SK_Enemy_Krampus
SM_Toy_<Rarity>_<Name>      toy              SM_Toy_Epic_RobotSanta
SM_Equip_<Name>             equipment        SM_Equip_Snowboard
T_<Name>                    texture          T_Stud, T_Palette
```

## Checklist Before Delivering an Asset

1. Triangle count is within budget (state the number).
2. Transforms applied, origin at bottom center, correct stud scale.
3. Normals point outward (no black or inside-out faces); no loose or duplicate vertices.
4. Faces use the shared palette (stud UVs are on hold).
5. Named per the convention; one material (two at most).
6. **Toys are the exception (user, 2026-11-09):** toy files go flat into their rarity folder, `Assets/<Rarity>/` (e.g. `Assets/Rare/SM_Toy_Rare_Kite.fbx`, `.blend`, `build_kite.py`), with no per-toy subfolder, so a whole rarity can be mass-imported into Studio at once. Shared toy helpers live in `Assets/_Shared/toy_lib.py`.
7. **Every other item gets its own folder:** `Assets/<ItemName>/` (named like its Blender collection, e.g. `Assets/Present_Base/`, `Assets/Enemy_Gingerbread/`) holding that item's `.fbx`, `.blend`, and textures. Never put item files loose in `Assets/`. Test exports go in `Assets/_Tests/`. Textures referenced by a `.blend` must point at the copy inside that item's folder.

## Enemy Model List (final, all built)

Gingerbread Man, Penguin (Squad), Evil Elf, Nutcracker Soldier, Evil Skeleton, Evil Snowman, Ice Yeti, Evil Polar Bear, Krampus, Frost Bird, Evil Walrus, Evil Santa. Each lives in `Assets/Enemy_<Name>/`; the newer ones have a `build_<name>.py`. No Grinch, Frosty, or Rudolph likenesses.
