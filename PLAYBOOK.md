# How the "10 Seconds" videos are made

## Files
- `engine/lib.py`: drawing, captions, sound and rendering helpers. `engine/animals.py`: reusable drawings.
- `week1/source/*.py`: seven finished examples. Read `snail.py` (quiz), `flood.py`, `whale.py`, `f1.py` and `ocean.py` (long video) before writing new ones.
- `past_titles.txt`: every topic already used. Add each new title to it.
- `schedule.json`: what goes out and when. The daily posting tasks read it from the `videos` branch.

## Set-up
Clone the repository, check out the `videos` branch and always push to that branch.
`pip install --break-system-packages cairocffi numpy pillow` if missing. ffmpeg and the fonts Poppins and Anton are needed.
Copy `engine/*.py` next to the new scripts in `weekN/source/`.
`python3 name.py sheet` draws a contact sheet. `python3 name.py render` makes the finished mp4 with sound.

## Formats
- **Quiz ("10 Seconds to Answer")**: 1080x1920, 12 to 14 s. Question and options readable in the first frame, a 10-second countdown with ticks, then a quick drawn answer with a one-line reason. Something on screen must keep moving or changing during the countdown.
- **"10 Seconds Before ..."**: 1080x1920, 11 to 14 s. The moment is named in the first frame, a visible 10-second countdown builds to the event, the event happens on screen, then one clear reason why.
- **Long video**: 1920x1080, 3 min 5 s to 5 min, one continuous idea, plus a 1280x720 PNG thumbnail.

## Length and topics (29 December 2026, after a channel review)
These limits replace any longer length used in week 1.
- Most Shorts with over 1,000 views ran about 11 s and were watched 105 to 150% on average (replays). Keep every Short to 11 to 14 s and make the last frame run into the first so it loops. Examples: `week1/source/whale2.py` and `f1b.py`.
- Until mid-January 2027, favour whales and other sea animals, F1 and motorsport, and large natural events. Avoid household hazards (heaters, AC units, lifts, escalators), which got very few views.
- Vary the opening words of titles from day to day.
- Judge a video by average percentage viewed and engaged share, not by first-day views.

## Quality rules
- Every fact needs two reliable sources found by a web search in that run. Where estimates differ, say so. No invented numbers.
- Each video gets its own palette, layout and structure. Never swap only the words in an old script.
- Works with the sound off. Captions at most two short lines, 70 px or larger.
- Keep text between y=200 and y=1540 and away from the right edge below y=900, where the app's buttons sit.
- No real people, brand logos, liveries or known characters. No active disasters, gore or tragedy anniversaries.
- Look at the contact sheet and fix overlaps, clipping, unreadable text and empty screens before rendering. After rendering, check frames from the mp4, its length and its loudness (mean near -14 dB, peak under -1 dB).

Examples of the right kind of opening: `week1/source/flood2.py` and `snail2.py`.
Faizal has decided to stay on this channel, so do not suggest moving to a new one again unless he asks.

## Titles, descriptions and hashtags
- Title in English, under 100 characters, ending in `#Shorts` for vertical videos.
- Description: two or three plain sentences, one question for the comments, a subscribe line, the sources, then as many hashtags as truly describe the video (usually 30 to 45), never more than 58. Leave out #viral, #trending and any place, language or topic that is not in the video: YouTube can remove videos for unrelated hashtags.
- `tags`: 10 to 14 hidden keyword phrases that people really type, under 480 characters in total, including common misspellings and one or two in the target language. Pick them from the channel's own search terms and from YouTube search.
- Put the phrase people search for in the title and in the first line of the description.

## The first second
Across all Shorts up to 25 December 2026, only about 34% of feed views became engaged views, so most people swiped straight away. Frame one must show the most striking picture of the video with movement and at most six words. No fade-in, no logo, no slow build. Compare the engaged share (engagedViews / views) for each video every week.
- One translated title and short description for the target region.

## schedule.json entry
`date`, `slot` ("early" = the main daily Short from either series, "late" = long video or an extra Short), `approved`, `region`, `youtube_id` (null for new videos), `video_url` (raw link on the `videos` branch), `title`, `description`, `tags`, `language_code`, `localized_title`, `localized_description`, and `thumbnail_url` for long videos.

## Release check (replaces approval by Faizal)
On 26 December 2026 Faizal gave standing permission in chat to publish on the "10 Seconds" channel without approving each video. `approved` may be set to `true` only when every line below is true for that video. Otherwise leave it `false` and tell him why.
1. Every fact on screen and in the text is confirmed by two reliable sources opened in that run.
2. The topic is not in `past_titles.txt`, and the look and structure differ from the last three videos.
3. Frames taken from the finished mp4 at the start, every scene change and the end show no overlap, clipping, typo or blank screen.
4. Frame one is the most striking picture, with six words at most.
5. Length, sound level, title length, hashtag count and the public file link have been checked by script.
6. Nothing needs his judgment: no real people, brands, politics, religion, medical advice, current disasters, tragedies or paid promotion. If it does, ask him first.
If he says stop, pause or no to a video, set it to `false` at once.

## Housekeeping
Keep each mp4 under 40 MB. Remove mp4 files from `weekN` folders once all of that week's videos are public.

## First batch only
Week 1 started a day early, so the batch made on 31 December 2026 also needs one early-slot quiz for 2027-01-01. Make that one first, because it posts the next day.

## Voice
Faizal does not want to use his own voice (26 December 2026). Do not ask him for recordings. Videos must work fully with captions, music and sound effects. Use a narrator only if he supplies the audio file himself.
