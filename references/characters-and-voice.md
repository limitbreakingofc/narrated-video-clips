# Characters and voice with their own identity

A narrated film made of short generated clips stays coherent only if
every clip is generated from the same cast and the same voice. Treat
character and voice as reusable production assets, defined once,
approved once, and reused verbatim. Never reinvent them per clip.

## Character sheet (one per character)

Fill one sheet per recurring character before generating anything.
Keep it in the project folder and reuse it across videos.

- **Name and role**: who they are in the story, in one line.
- **Appearance**: age range, build, face shape, skin tone, hair (color,
  length, style), eyes, and two or three unmistakable marks (scar,
  glasses, tattoo, missing tooth). Marks are what the viewer recognizes
  in a two-second shot; generic beauty is not identity.
- **Wardrobe**: the default outfit, colors, and what never changes
  (the red jacket, the bare feet). Wardrobe changes only when the
  script says so, and the change is written into the scene sheet.
- **Expressions**: the small set the character actually uses (neutral,
  anger, grief, joy, fear), each in one phrase. A character who can
  make every face reads as a different person each clip.
- **Movement and posture**: how they stand, walk, gesture. One line
  that survives a change of camera.
- **Voice**: language and accent, age and timbre, pace, volume, and
  verbal habits (short sentences, formal words, slang level). If the
  character speaks, their lines follow this; if a narrator speaks
  about them, the narrator has their own sheet.
- **Never list**: what this character never looks like, wears, or says.
  Negative anchors prevent the most common drift.

## Narrator voice sheet

The narrator is a character too. Define once: language, age range,
timbre, pace (words per minute range, not a single number), emotional
register (grave, warm, ironic), and how they handle names, numbers,
and pauses. The same description goes into every clip prompt, word for
word. Changing adjectives mid-film changes the voice.

## Continuity card per film

Before generating, compress the sheets into one short card reused in
every prompt: cast (one line each), narrator voice (one line), visual
style, setting, lighting, mood, and format with safe areas. The card
is identical in every clip; only the scene line changes. If a detail
is not on the card, the generator will invent it, and it will invent
it differently each time.

## Reference material, when the tool allows it

- If the generator accepts a reference image, generate or choose one
  approved still per character first, get it approved at the proof
  gate, and pass that same still with every clip that character is in.
- If it accepts a voice sample or a named voice, lock one and reuse
  it; record which one in the project folder.
- If it accepts continuing from a previous clip, chain clips that
  share a scene and start fresh only at act breaks.
- When none of that exists, the verbatim card is the only anchor.
  Say so honestly instead of promising identity the tool cannot hold.

## Scene-by-scene coherence check

After stitching, verify continuity scene by scene, not just overall:

1. Extract a still at each scene boundary and compare against the
   character sheets: face, hair, wardrobe, marks, setting, lighting.
2. Listen across every join: same voice, same pace, no accent or
   volume jump, narration verbatim and in order.
3. Check narrative order: each clip says its chunk and only its chunk,
   the image shows what the sentence says while it is said, and no
   cause appears after its effect.
4. A clip that breaks identity or order is regenerated alone, with the
   same card, and re-stitched. Never regenerate the whole film for
   one broken scene, and never deliver a known identity jump hoping
   nobody notices.

## Honest limits of generated coherence

Short-clip generators do not remember the previous clip unless the
tool explicitly carries a reference. Faces drift, wardrobe changes
shade, voices shift age, and hands and text break. The sheets, card,
references, and per-scene check reduce drift; they do not eliminate
it. Promise a coherent film checked scene by scene, never identical
characters guaranteed by the generator.
