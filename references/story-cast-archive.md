# Story cast archive: characters from start to finish

When a story is created with the user, the characters created in it
stay the same from the first scene to the last, across parts and
across sessions. That only works if their reference lives somewhere
durable and is loaded before any new clip of that story is
generated. Memory of the conversation is not that place. The cast
archive is.

## Where it lives

The archive belongs to the story project, not to this skill. The
skill is generic and shared; a story's cast is personal production
material. Keep one archive per story in the story's own repository
or project folder, separate from the skill repository:

```text
<story-repo>/
  README.md                story title, premise, status, parts list
  script/
    part-01.md             approved script, verbatim, versioned
    part-02.md
  cast/
    continuity-card.md     the verbatim card used in every prompt
    narrator.md            narrator voice sheet
    <character>/
      sheet.md             character sheet (see characters-and-voice)
      reference.png        approved still, the identity anchor
      expressions/         approved still per expression in the set
      voice.md             voice description, sample notes, locked voice
      wardrobe.md          default outfit and approved changes
  settings/
    <setting>/
      sheet.md             place, light, palette, recurring props
      reference.png        approved still of the setting
  style/
    style-sheet.md         palette, line, light, camera, transition rhythm
    proof.png              approved style proof frame
  scenes/
    part-01-scenes.md      one line per chunk: narration, image,
                           camera, sound; beats when needed
  clips/                   generated chunks, numbered, never renamed
  film/                    stitched parts and the full film
  CHANGELOG.md             every approved change to cast or script
```

Small files (sheets, card, script, scene lines) belong in Git.
Large media (clips, film) may stay local or in release assets; the
approved reference stills are small enough to version and are the
whole point of the archive, so they go in.

## Load before generating

Before generating any new clip of an existing story, in any
session:

1. Open the archive. Read the continuity card, the sheets of every
   character in the new part, the narrator sheet, the style sheet,
   and the last scene lines of the previous part.
2. Use the approved reference stills as reference input when the
   generator accepts them, and the locked voice when it accepts a
   named voice or sample.
3. Put the continuity card in every prompt word for word. Only the
   scene line changes.
4. If the archive is missing, incomplete, or contradicts the
   script, stop and say so. Never regenerate a character from
   memory and call it the same character.

A new character who appears mid-story gets a sheet and an approved
still before their first clip, joins the continuity card, and is
added to the archive in the same part they debut. Nobody appears
unarchived.

## Change only with approval, versioned

- A character's face, marks, wardrobe default, voice, or expression
  set changes only when the user approves the change. The approved
  new still replaces `reference.png`, the old one stays in Git
  history, and `CHANGELOG.md` records what changed and when.
- Script changes after approval are new versions, not silent edits:
  the part file changes, the changelog says why, and already
  generated clips that no longer match are listed for regeneration.
- User corrections during production are written back into the
  sheets before the next part, so a correction is never given
  twice.

## Privacy: public repo exposes the cast

A public repository makes sheets, reference stills, scripts, and
style proofs visible to anyone, who can reuse the characters.
Before creating or pushing a story archive, say this plainly and
let the user choose:

- **Private repository** (default recommendation for a personal
  story): same structure, same versioning, cast stays theirs.
- **Public repository**: fine when the user wants to share the
  process or the cast, with eyes open.
- **Local only**: archive in the project folder, no remote; still
  loaded before generating, but no off-machine backup.

Never publish a personal story's cast as a public asset without
explicit approval for that story. Approval to publish the skill is
not approval to publish a cast.

## Resume rule

A story resumes from the archive, not from recollection: last
finished part, next script part, same cast, same card, same voice.
If the user returns after days or in a new session, the first act
is loading the archive and stating where the story stands.
