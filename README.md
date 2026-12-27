# Rally

A mood-based motivation app. Pick how you feel and Rally builds a playlist of pep talks, trash talk and sermons, each with a Bible verse (NASB, quoted under the Lockman Foundation's permission terms: keep the copyright notice and stay well under 1,000 verses) for that mood.

- One page: `index.html`. Talks play through YouTube's official embedded player and link to the original video. Nothing is downloaded or rehosted.
- Saved talks, wins and settings stay in the browser on the device.
- Covers are generated art with speaker initials.

## Adding talks (weekly)
1. Find new talks on YouTube. Check each one with oEmbed (`https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=ID&format=json`, or noembed.com). Skip any that error, and skip duplicates of IDs already in `index.html`.
2. Add one row per talk under the line `// weekly additions go below this line` in `index.html`:
   `["ID", "Title", "Speaker", "Channel", "c", "q", "hyped determined", "e", "YYYY-MM-DD"],`
   - kind: `f` faith, `c` everything else (keep faith to about 1 in 5)
   - length: `q` under about 12 min, `t` talk, `s` sermon, `m` under 5 min (use `m` only for a YouTube Short, found at a youtube.com/shorts/ address, so the length is certain; add 2 to 4 each week so the Under 5 minutes shelf stays fresh)
   - moods: up to 4 of badass hyped determined getitdone excited fresh challenged procrastinating stuck lowconf stressed overwhelmed anxious burntout defeated sad lost grateful
   - `e` if explicit, `''` if clean
   - date added; rows dated in the last 14 days show on the New this week shelf
3. `tools/gen-tags.py` turns a TSV of verified talks (id, title, speaker, channel) into rows with first-guess moods, length and explicit flags.
