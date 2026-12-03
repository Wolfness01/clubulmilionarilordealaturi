---
name: steal-a-present-thumbnails
description: Make or edit thumbnails, icons, update banners and promo images for Steal a Present! (the Christmas steal-a-present Roblox game). Holds this game's thumbnail brief - facts, folders, approved finals, what the user rejected, text and pack rules. Use together with the general roblox-game-thumbnails skill whenever the art is for Steal a Present!.
---

# Steal a Present! thumbnails

Load the general **roblox-game-thumbnails** skill first: it has the workflow, review steps and stable taste rules. This skill adds what is specific to this game.

Workspace: `C:\Users\adria\Desktop\RBX\Thumbnails`
- Game folder: `THUMB Steal a present\`. It has the finals `Thumbnail N.png`, `Cinematic Update.png`, `Game Images\` (Enemies 32, Equipment 13, Presents 42, Toys in 10 rarity folders + `IndexAtlas`) and `Research Sheets\` (contact sheets).
- Shared: `Inspiration\` (17 reference thumbnails) and `Useful images Pack\` (read its `README.md`, `layers\INDEX.txt`, `layers\layers.json`; 1920x1080 canvas, arrows 116-122, text samples 123/126, faces in `faces\`).
- The full research log is `THUMBNAIL_RESEARCH.md` at the workspace root. Read it, and add a line there for every new final.
- Renders of game models also live in the repo: `Renders\` (Enemies, Equipment, Trails, Toys).

## Game facts (check them against CLAUDE.md before using)

- **Loop:** run into a guarded NPC plot → grab **one** present (one steal per run) → escape to the main-island safe zone before the plot guard catches you → place it on your base, it unwraps on a timer, open it → a toy on a stand earns $/s.
- **12 guards, one per plot:** Gingerbread Man, Penguin Squad, Evil Elf, Nutcracker, Evil Skeleton, Evil Snowman, Ice Yeti, Evil Polar Bear, **Krampus** (the most readable threat), Frost Bird, Evil Walrus, Evil Santa (boss).
- **Presents:** 10 rarities (Uncommon … Ancient) × Default / Gold / Emerald / Diamond. The **Secret default** present (white lid, red ribbon, dark body) is the strongest hero prop on blue-white snow.
- **Events:** Santa flies at :00 and drops Santa's Gifts; Night (5x unwrap speed); Blizzard (2x presents, 2x mutation chance).
- **Gear:** Ice Skates, Ski, Snowboard, Sled, Snowmobile, Reindeer, Polar Bear, Santa's Sled, Broom. Treadmills go from Wood up to Galaxy (shown as Cosmic).
- **Numbers change.** The toy count went from 96 to 201 (Thumbnail 9 says 96). Before putting any count, price, $/s or Speed on an image, read the current value in `CLAUDE.md` / `EconomyDesign.md` or ask.
- **IP:** no Grinch, Frosty or Rudolph likeness; no real brand logos.

## What the user liked

- One clear action, read at a glance, with a few big subjects. Good examples: a chase (player + present vs. Krampus, Thumbnail 1), a reveal burst (present → Ancient toy, Thumbnail 3), an event (Santa drop, Thumbnail 4), a progression (treadmill tiers, Thumbnail 10), a close heist (Thumbnail 11).
- Bright cyan/blue winter world, with a warm focal prop (the red ribbon, gold).
- **Simple, graphic, low-poly Roblox render style.** Never realistic. Poses must be physically grounded: feet visibly in the snowboard bindings, hands on what they hold.
- **Text is allowed when asked:**
  - Use the bundled **Fredoka One** font: a gradient fill, layered white + dark outlines, a slight tilt, a glow for rarity words.
  - Add it in post-production, then verify the exact final PNG.
  - Never deliver the text-free generator preview as the final.
- Pack arrows / labels: use the real pack layer, with the tail on the label and the head on the target ("YOU" + arrow, Thumbnail 6 Alt 2).

## What the user rejected

- The first snowboard draft: too realistic, and the feet weren't on the board.
- The first Night-event and mutation concepts: not exported.
- Too empty (a gradient with floating models) or too busy (many tiny props, sparkles, UI).
- `ctr_comp.py`'s `TEXT = False` is obsolete: text is allowed when requested.

## Output

- Continue the numbering in `THUMB Steal a present\` (the next is after the highest `Thumbnail N`). Name alternates `Thumbnail N Alt`, `Alt 2`, and keep older versions.
- 1920x1080 for thumbnails; square and safe for a circular crop for icons. Make a contact sheet for batches.
- Log each final in `THUMBNAIL_RESEARCH.md` with its concept, the inspiration it borrows from, and its text treatment.
