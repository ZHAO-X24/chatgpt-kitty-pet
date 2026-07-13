# Black Kitty Codex Pet Design

## Goal

Create and install a custom Codex desktop pet named `Black Kitty`. The pet is a
black-furred, bow-wearing cartoon cat rendered in the low-resolution retro pixel
sticker style of the user-provided reference image.

## Visual Direction

- Character: black cat with a rounded head, triangular ears, no visible mouth,
  warm-white oval eyes, a small yellow nose, and pale whiskers.
- Outfit: red bow on the cat's left ear and a red-and-white striped dress.
- Style: compact pixel art, slightly uneven dark outline, limited color palette,
  and subtle vintage print texture. The character must remain legible at normal
  Codex pet sizes.
- Silhouette: broad head, small body, short arms and legs. The bow, ears, face,
  dress, and feet remain in consistent positions across frames.
- Background: fully transparent. The compact bed, laptop, and completion
  sparkles are allowed only in their assigned animation states. No sticker
  backing, text, watermark, cast shadow, or full room scenery is included.
- Palette: charcoal and near-black fur, warm-white facial accents, crimson red,
  off-white stripes, muted yellow nose, and a dark outline.

The reference image is used only for its retro pixel sticker treatment and
general visual language. The new sprite artwork is created independently.

## Sprite Contract

The deliverable uses the Codex sprite version 2 layout supported by the locally
installed app (`26.707.61608`, build `5200`):

- Grid: 8 columns by 11 rows, with 192 by 208 pixel cells and a final sheet
  size of 1536 by 2288 pixels.
- Every cell has identical dimensions and a transparent background.
- The character is aligned to the same baseline and optical center in every
  frame, except for intentional jump displacement.
- Positions after the final used frame in shorter animation rows remain fully
  transparent, as required by the v2 animation contract.

Rows, in order:

1. Idle: six subtle breathing/blinking frames.
2. Running right: eight-frame right-facing walk/run loop.
3. Running left: eight-frame mirrored left-facing loop, with the bow remaining
   anatomically attached to the same ear rather than being blindly mirrored.
4. Waving: four-frame wave sequence.
5. Jumping: five-frame crouch, rise, peak, fall, and land sequence.
6. Failed: eight-frame disappointed sequence with lowered ears and posture.
7. Waiting: six-frame attentive waiting sequence.
8. Running: six-frame focused working animation, using small arm and head motion.
9. Review/completed: six-frame pleased completion animation.
10. Looking up: eight direction-aware poses.
11. Looking down: eight direction-aware poses.

## State-Synchronized Props And Actions

The pet uses Codex's existing animation states rather than a separate timer or
application modification. This keeps the behavior synchronized with the real
task lifecycle:

- `idle`: Black Kitty sleeps in a compact pink bed. A pink pillow and patterned
  pink blanket frame the face while the character breathes gently, shifts an
  ear, and briefly opens or closes her eyes. The scene uses a three-quarter view
  from the front-left: the wider foot of the bed points toward the lower-left,
  the headboard recedes toward the upper-right, and the character lies slightly
  turned on the pillow. The bed is a self-contained prop near the cell baseline;
  no bedroom wall, window, lamp, nightstand, or other room background is
  included.
- `running`: Black Kitty works at a small silver laptop. Her paws alternate over
  the hidden keyboard and her head leans toward the hidden screen. This also
  uses a front-left three-quarter view: the character sits toward the
  upper-right behind the laptop while the silver back shell faces the viewer in
  the lower-left foreground. The user sees no screen content, visible keyboard,
  or brand logo. Books, shelves, walls, windows, logos, and room scenery from the
  visual reference are omitted.
- `jumping`: completion is expressed as five readable phases: crouch, takeoff,
  peak, landing, and settle. Two primary gold cross-shaped pixel sparkles appear
  at the peak, accompanied by a few smaller glints, then disappear during the
  landing. The effect remains inside the cell and does not obscure the face,
  bow, or silhouette.
- `review`: uses the same five-phase sparkle celebration, followed by a stable
  settled frame. This ensures the completed-output state visibly jumps even
  when Codex selects `review` rather than the separate `jumping` state.

All props and effects use hard pixel edges, the established limited palette,
and fully transparent surroundings. They must remain recognizable at the
minimum supported pet size.

## Package

The installed package lives in `~/.codex/pets/black-kitty/` and contains:

- A Codex-compatible pet manifest with the display name `Black Kitty`, a short
  description, sprite version `2`, and a relative reference to the sprite image.
- A lossless or visually lossless transparent sprite sheet accepted by the
  current Codex custom-pet loader.
- A preview image when required by the loader contract.

The public package also includes a concise installation guide, a preview,
source generator, and a distributable ZIP. It identifies the artwork as an
unofficial fan-made custom pet and does not claim affiliation with OpenAI,
ChatGPT, Sanrio, or Hello Kitty.

Installation must not modify `/Applications/ChatGPT.app` or any bundled Codex
resources. Existing pets and user settings remain untouched.

## Implementation Approach

Use a constrained master character design and construct each animation frame
from the same proportions and palette. Raster generation may be used for the
initial visual concept, but the final grid is normalized and assembled locally
to guarantee exact cell dimensions, transparency, alignment, and stable visual
identity. Pixel edges use nearest-neighbor scaling; no smoothing is introduced.

## Validation

The work is complete when all of the following pass:

- The manifest parses and the sprite file opens successfully.
- The image has transparency and the exact 8-by-11 grid geometry.
- All used cells contain valid, bounded artwork without clipping or cross-cell
  bleed, and all contractually unused tail cells are fully transparent.
- Contact-sheet review confirms consistent proportions, palette, bow placement,
  dress pattern, baseline, and outline weight.
- Animated previews for all eleven states show no layout jumps or unintended
  flicker.
- Playback review confirms that idle reads as sleeping in bed, running reads as
  typing on a laptop, and jumping reads as the five-phase sparkle celebration.
- Codex `Settings > Pets` discovers `Black Kitty` after refresh.
- Selecting the pet displays it in the floating overlay at minimum, default,
  and maximum supported sizes without blur, clipping, or unreadable features.
- Existing bundled pets still load normally.

## Non-goals

- Modifying the Codex application bundle.
- Adding sound, dialogue, multiple outfits, or alternate color themes.
- Reproducing any individual composition from the reference sheet.
- Reproducing the bedroom or office backgrounds from the action references.
- Modifying Codex event timing or adding behavior outside the supported sprite
  state contract.
