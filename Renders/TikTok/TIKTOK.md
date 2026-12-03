# TikToks for Steal a Present!

Promo videos cut from live-game recordings with Python + ffmpeg, 1080x1920, 60 fps. Same pipeline and the same user preferences as **Steal an Alien Egg!** (that repo's `Renders/TikTok/TIKTOK.md` has the full guide: inspo links, hook rules, posting).

Git keeps the scripts and this file. Recordings (`raw/`), temp files (`work/`) and the videos (`*.mp4`) stay on the PC that made them (`.gitignore`).

## The user's preferences (2026-12-03)

- **Adam voice edits are the favourite.** Hook in the first second, short sentences, numbers in yellow, then an ending: "Steal a Present is out now on Roblox. Go try it yourself."
- **Phonk edits** too: cut on a 130 BPM grid, silent; the user adds the sound in TikTok. They end with "STEAL A PRESENT / OUT NOW ON ROBLOX".
- The real game only, 60 fps, no music from us.
- Record with commands, not by walking around on camera. Hide the chat after each command (chat icon, top left).

## Record

```powershell
ffmpeg -f lavfi -i "ddagrab=output_idx=0:framerate=60:draw_mouse=0,hwdownload,format=bgra" -c:v h264_amf -rc cqp -qp_i 18 -qp_p 20 raw/session1.mkv
```

Live game: `roblox://experiences/start?placeId=117045247135409`. A recording stopped with `taskkill /F` needs a remux (`ffmpeg -i raw/x.mkv -c copy raw/x_fixed.mkv`).

**Test commands that help filming** (admins only, see CLAUDE.md): `/pull <N>` or `/pull <toy> [gold|emerald|diamond]` plays a whole case opening without giving anything (e.g. `/pull 10b`); `/night [sec]`, `/blizzard [sec]`, `/santa`, `/event stop`; `/rebirthfx [level]`; rides `/reindeer /santasled /rocket /snowboard ...`; `/trail <name>`; `/treadmill <tier>`; `/speed <amount>`, `/money <amount>` (both **saved**). There's no teleport command: steal runs need real running (the user played them).

The admin panel opens by itself on join for owners: close it first.

## Footage index of `raw/session1_fixed.mkv` (2026-12-03, 10:18, 60 fps)

Recorded with `/speed 1m` and `/money 50b` on the owner's account (real save; the user also did a real Rebirth 1 at 543).

| Seconds | What |
|---|---|
| 0-20 | spawn, Blizzard on |
| 23-40 | `/pull 10b`: spinner 23-28 (Diamond Ancient), card 29, count 30-36 (ONE IN A BILLION 34, GLITCHED 35), **ADMIN?! 1 in 10,200,000,000 Toy UFO** 37-40 |
| 64-79 | `/pull 1b`: Emerald Ancient spinner 64-70, count 72-76, **INSANE 1 in 992,000,000 Butter Squishy** 77-79 |
| 87-102 | `/pull 680m`: Gold Ancient spinner, flash 94, count 95-99, **INSANE 1 in 679,000,000 Gold Toy UFO** 100-102 |
| 113-128 | `/pull 50m`: Emerald Divine spinner 113-119, count 121-125 (7.5M 123, 10M 124, 24M 125), **ASTRONOMICAL 1 in 49,800,000 Telescope** 126-128 |
| 166-170 | **REBIRTH! LEVEL 10** (x11 cash) |
| 190-194 | **NIGHT TIME!** banner; 195-205 night on the ship with the reindeer; 206-211 SANTA IS COMING (night) |
| 245-283 | **the Claude app on screen: never use** |
| 285-306 | running through the plots (enemy name tags), HUH?!/RUN! 305 |
| 307-308 | **CAUGHT!** "You lost the Uncommon Present" |
| 309-343 | Santa drops on Plot 10 and 12; Evil Skeleton 327; HEY!! grab 330; RUN! chase 334-343 |
| 344 | **ESCAPED! Legendary Present secured** |
| 385 | Index; 386-397 the base |
| 397-401 | SANTA IS COMING (day); 403-420 snowboard; **412-416 Santa's sleigh "HO HO HO" overhead** |
| 427-437 | "Santa dropped a gift on Plot 1", grab + HEY!! 435, **ESCAPED! Special Present** 437 |
| 444-445 | **LUCKY! Legendary Present mutated into Gold** |
| 446-458 | Gold Legendary spinner, count 454, ABSURD 455, **UNBELIEVABLE! 1 in 40,300 Igloo Playhouse NEW** 456-458 |
| 471-477 | Treadmill shop (open on screen) |
| 481-494 | treadmill: +2K / +4K Speed popups, x2 button |
| 542-547 | Rebirth menu, **REBIRTH! LEVEL 1** (x4 cash) |
| 567-571 | Advent Calendar |
| 579-583 | **BLIZZARD!** banner (2x mutation chance, 2x presents) |
| 585-603 | plots in the blizzard, HEY!! 596, RUN! 598-603 |
| 606.2 | **ESCAPED! Uncommon Present secured** |

The chat (top left) is outside the vertical crop (x 656-1264), but the game's own big texts (ONE IN A BILLION) are wider than the crop and get cut at the sides.

## Cut

- `python make_voice_edits.py [name]`: voice edits 01-10. Voices are in `work/voice/p01..p10.mp3` and `cta_try / cta_pull / cta_run.mp3` (ElevenLabs Adam `pNInz6obpgDQGcFmaJgB`, stability 0.45, style 0.25). Captions sit at 83% of the height (`CAP_Y`), between a reveal card's name and its AWESOME button, at most 13 letters per caption.
- `python make_phonk_edits.py [name]`: phonk edits 11-20, plus the 8-beat ending. Reveal edits are `wide` and put the casual line at the top (`ly=0.06`) so it doesn't cover the card.

## The videos (2026-12-03)

| # | Name | Hook / line | Ending |
|---|---|---|---|
| 01 | voice_pov_steal | "POV: you just stole a present right in front of the guard." | run |
| 02 | voice_10_billion | "This is what a 1 in 10 billion pull looks like." | pull |
| 03 | voice_caught | "I was one second away from the safe zone." | run |
| 04 | voice_santa | "If you hear ho ho ho, drop everything." | try |
| 05 | voice_lucky | "My Legendary present just mutated to Gold." | pull |
| 06 | voice_night | "Nobody tells you this. At night, presents unwrap 5 times faster." | try |
| 07 | voice_blizzard | "When the blizzard hits, run to the plots." | run |
| 08 | voice_treadmill | "This is why everyone grinds the treadmill." | try |
| 09 | voice_number | "Watch this number." | pull |
| 10 | voice_three_things | "3 things nobody tells you about Steal a Present." | try |
| 11 | phonk_admin | "1 in 10 billion btw" | out now |
| 12 | phonk_butter | "it was just butter" | out now |
| 13 | phonk_gold_ufo | "gold toy ufo btw" | out now |
| 14 | phonk_telescope | "watch the number" | out now |
| 15 | phonk_escape | "legendary present btw" | out now |
| 16 | phonk_caught | "i was so close" | out now |
| 17 | phonk_santa | "santa dropped this btw" | out now |
| 18 | phonk_lucky | "legendary turned gold" | out now |
| 19 | phonk_blizzard | "2x presents btw" | out now |
| 20 | phonk_grind | "the grind is real" | out now |

**Honest wording:** the four big pulls (02, 09, 11-14) are `/pull` test openings, so the voice says what such a pull "looks like" instead of "I pulled". The Igloo Playhouse (05, 18) was a real unwrap. Line 03 ("one second away") is a dramatisation.

**Licence:** the voices were made on the ElevenLabs free tier, which doesn't allow commercial use and asks for attribution. Check the plan before posting them as ads.
