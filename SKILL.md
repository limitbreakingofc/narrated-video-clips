---
name: narrated-video-clips
description: "Make a narrated film from a script by generating short clips and stitching them. Use when the user wants a video narrating a script from start to finish. Do not use for writing the script itself or for a single still image."
license: "MIT"
metadata:
  version: "1.0"
---

# Narrated Video Clips

Turn a finished script into one narrated film made of short generated clips.
Each clip is about 10 seconds. Generate at most 6 clips per user request,
then stitch them into a single file. A longer script continues in later
requests, part by part, without promising more than the limit allows.

## Workflow

1. **Load the story cast archive, then confirm the script.** When the
   story already exists, open its cast archive first: continuity card,
   character and narrator sheets, approved reference stills, style
   sheet, and the last scene lines. Characters created in a story
   stay the same from start to finish, across parts and sessions;
   never regenerate one from memory. If the archive is missing or
   contradicts the script, stop and say so. Then use the script the
   user gave or approved. Do not rewrite it while slicing. If there
   is no script yet, write or ask for one first; this skill starts
   after the words are settled. See
   [references/story-cast-archive.md](references/story-cast-archive.md).
2. **Slice by narration, not by paragraph.** Split the script into chunks
   that fit about 10 seconds of spoken narration each (roughly 20 to 28
   words in Portuguese or English, fewer when the scene is dense). Cut at a
   sentence or breath boundary, never mid-phrase. Number the chunks in
   order and keep the full text of each chunk verbatim.
3. **Give characters and voice their own identity, then plan
   continuity.** Fill one character sheet per recurring character
   (appearance with unmistakable marks, wardrobe that does not change,
   expression set, movement, voice and way of speaking, never list)
   and one narrator voice sheet (language, timbre, pace, register).
   Compress them into one short continuity card reused verbatim in
   every clip prompt, plus visual style, setting, mood, and target
   format (for example vertical 9:16 or horizontal 16:9, with safe
   areas away from platform UI). When the generator accepts a
   reference image, a named voice, or continuing from a previous
   clip, lock one approved reference and reuse it; when it does not,
   the verbatim card is the only anchor and that limit is stated, not
   hidden. Add a scene sheet, one line per chunk: narration, what is
   seen, camera or movement, and sound cue. The image must show what
   the sentence says while it is said. When the look is new or
   uncertain, prove it first with stills or a short preview and get
   approval at that gate before spending generation. Measure the
   style instead of only naming it (palette, line, light, camera,
   transition rhythm), break each chunk into beats of about 2 to 3
   seconds with expression and camera per beat, and bind each beat
   to the spoken word that names it. Camera is fluid and continuous:
   one motivated movement carries through beats and across chunk
   joins (approach, orbit, follow, reveal), with a named start and
   end framing per beat, the end of one beat becoming the start of
   the next. Generic cuts are forbidden: no hard cut, jump, or new
   angle inserted just to fill time or mark a new clip. When the
   scene must change, use a smooth animated transition carried by
   the camera movement, the action, or the sound, and score it: the
   music beat lands on the action and rises with the tension, it
   does not sit under the scene as decoration. Learn from a reference style with
   original characters and settings; never reuse another channel's
   assets. See
   [references/characters-and-voice.md](references/characters-and-voice.md),
   [references/production-gates.md](references/production-gates.md),
   and [references/style-and-beats.md](references/style-and-beats.md).
4. **Declare cost and assets first.** Say what generation will spend
   (requests, credits, time) before spending it, and wait for approval
   when it is paid or scarce. Prefer user-supplied or clearly licensed
   material, keep a credits list for external assets, and list exactly
   what is missing instead of silently substituting it.
5. **Generate at most 6 clips per request.** Each clip prompt carries: the
   continuity card, the chunk number and total, the exact narration text
   for that chunk, and the scene that chunk describes. Ask for film-like
   narration over the scene, in the script language, speaking the chunk
   text and nothing else. If the script needs more than 6 chunks, generate
   the first 6, deliver, and say the rest continues in the next request.
6. **Stitch in order.** Join the clips with ffmpeg concat into one MP4,
   keeping the audio track. The concat list file must live in the same
   folder as the clips, with bare file names. See
   [references/stitching.md](references/stitching.md).
7. **Verify before delivering.** Check the joined file exists, probe its
   duration (about 10 seconds per clip), and confirm the clip count.
   Then verify like a viewer: muted (image and text say the subject),
   eyes closed (narration carries the story), stills at scene
   boundaries compared against the character sheets (face, hair,
   wardrobe, marks, setting, lighting), joins listened to for voice
   jumps, narrative order (each chunk said once, in order, image
   matching the sentence), and sound (voice intelligible above music,
   no silent gap, no clipping). If a clip breaks identity or order,
   regenerate only that chunk with the same card and re-stitch; never
   deliver a film with a silent gap or a known identity jump.
8. **Deliver one film.** Present the joined file, not the loose clips,
   unless the user asks for the pieces. Say how many chunks it has and,
   when the script is longer, which part this is.

## Rules

- **A scene is a scene, not the whole story.** When the user is
  building a story scene by scene, direct only the scene given:
  it does not need to tell everything in 30 seconds, close an arc,
  or invent an ending, prophecy, or payoff the user has not given.
  End open, at the point the user stopped, and wait for how it
  continues. Compressing a whole story into the first scene is a
  defect, not efficiency.
- **Thinking is thinking, not dreaming.** A character thinking
  about something (a war, a loss, a decision) stays awake and
  present in the scene: the thought shows in face, posture, gaze,
  and what the narration says he is turning over. Do not convert
  thought into a dream, vision, flashback, or blurred montage
  unless the user asks for one.
- **Fluid continuous camera, no generic cuts.** One motivated
  camera movement carries the scene; transitions are smooth and
  animated, carried by movement, action, or sound, with the score
  beating with the action and rising in tension. A cut that could
  belong to any video belongs in none.
- **Narration is verbatim.** The voice speaks the script chunk exactly.
  Do not let the generator paraphrase, summarize, or add lines.
- **One voice, one cast.** Same narrator description and same character
  description in every prompt, word for word. Changing them mid-film
  breaks the film. Generated coherence is reduced drift, never a
  guarantee: promise a film checked scene by scene, not identical
  faces from a generator with no memory.
- **Respect the limit honestly.** About 10 seconds per clip, at most 6
  clips per request. Never promise a longer single generation or a daily
  quota you have not verified; if generation refuses, report that plainly.
- **Slice smaller when in doubt.** A chunk the narrator must rush to fit
  is too long. Cut text or split the chunk; never speed the voice up.
- **Keep the pieces.** Save script, scene sheet, proofs, clips, and the
  joined film together in one project folder so a failed or disliked
  chunk can be regenerated and re-stitched without redoing the whole
  film, and a longer piece resumes from the last finished part.
- **Archive the cast with the story, not with the skill.** Sheets,
  approved reference stills, expressions, voice, settings, and the
  continuity card live in the story's own repository or project
  folder, versioned, changed only with approval. A new character is
  archived before their first clip. Warn before any public push: a
  public repository exposes the cast for anyone to reuse, so a
  personal story defaults to a private repository or local archive,
  and publishing the skill never counts as approval to publish a
  cast.
- **Ask at gates, not everywhere.** Interrupt only where a wrong choice
  costs a render: script, style, voice, proof, paid generation, final
  cut. Show something concrete at each gate.
- **Critique in at most two rounds.** Prove cheap, fix the worst
  defect first, and let a reviewer who did not make the piece check
  identity and rhythm before full generation. Write every user
  correction back into the project sheets so it is never given twice.

## Scripts

- `scripts/slice_script.py script.txt` prints numbered chunks sized for
  about 10 seconds of narration, with word counts. Use it to plan before
  generating; adjust cuts by hand when a scene needs it.
