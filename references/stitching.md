# Stitching clips into one film

Join generated clips in narration order with ffmpeg concat demuxer.
Keep the audio track; the narration lives there.

1. Put the list file in the same folder as the clips. Paths inside the
   list are resolved relative to the list file, not the working directory,
   so bare file names in the same folder are the reliable form.
2. One line per clip, in order:

   ```
   file 'clip-01.mp4'
   file 'clip-02.mp4'
   ```

3. Join without re-encoding when the clips share format:

   ```
   ffmpeg -y -f concat -safe 0 -i lista.txt -c copy filme.mp4
   ```

   If stream copy produces broken timestamps or a player refuses the
   file, re-encode instead: `-c:v libx264 -c:a aac`.
4. Verify: `ffprobe -v error -show_entries format=duration -of csv=p=0 filme.mp4`
   should report about 10 seconds per clip. A duration far below that
   means a clip is missing or truncated.
5. Regenerating one chunk: replace that clip file, rerun the same concat,
   and the film is whole again. Never re-generate good chunks to fix one.
