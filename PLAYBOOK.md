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
- Until mid-January 2027, favour whales and other sea animals, F1 and motorsport, and large natural events. Household hazards got few feed views, but some are searched for: from 15 November to 28 December 2026 the channel's top search terms were chimney fire (22 views), multi vortex tornado (16), pressure cooker blast (15) and tidal bore (12). Make a household topic only when there is clear search demand for it. These numbers are small.
- Vary the opening words of titles from day to day.
- Judge a video by average percentage viewed and engaged share, not by first-day views.

## Timely topics (Faizal's request, 29 December 2026)
Plan only 3 to 4 days ahead, on Mondays and Thursdays, around what people are curious about right now.
1. Search the web for: events with a known date in the window (sky events, launches, races, seasons, animal migrations), nature, science, space, aviation and motorsport news from the last 5 days, and trending searches in India, Indonesia, the Philippines, Malaysia, Japan and Europe. Check the date on every page: trend sites often show old lists.
2. Also read the channel's own search terms: YouTube Analytics, dimensions=insightTrafficSourceDetail, filters=insightTrafficSourceType==YT_SEARCH, sort=-views, maxResults=25.
3. Keep a topic only if it fits the channel (nature, animals, space, machines, motorsport), can be explained in 11 to 14 s, and will still make sense a month later. Explain the "why" behind the news, not the news itself.
4. Schedule it for the day of the event or 1 to 2 days before.
5. Put the exact phrase people search for in the title, the first line of the description and the tags. Mention an event only if the video is really about it.
6. Aim for about two timely topics in every three Shorts; the rest are proven evergreen ones. If nothing timely fits, use an evergreen topic.
Never use: disasters with victims while they are in the news, crime, politics, religion, celebrities, or unconfirmed claims.

### Researched topics for 1 to 4 January 2027 (check the facts again before making them)
- Fri 1 Jan: Kilauea lava fountains, Hawaii. Episode 59 on 28 December reached about 200 m and lasted about 2 hours (USGS). Angle: why lava shoots up like a fountain. Drop it if the eruption has become dangerous to people.
- Sat 2 Jan, quiz: Earth is closest to the Sun around 2 to 3 January. Angle: closest to the Sun, so why is it winter in the north?
- Sun 3 Jan: Quadrantid meteor shower, peak about 03:30 UTC on 4 January, best in the Northern Hemisphere, thin moon. Angle: these shooting stars come from asteroid 2003 EH1, probably a dead comet. "10 Seconds Before a Meteor Shower Peaks" was already used, so keep it clearly different.
- Mon 4 Jan: Dakar Rally, Saudi Arabia, 1 to 15 January. Angle: why drivers let air out of their tyres on sand. No logos, real liveries or drivers.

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
