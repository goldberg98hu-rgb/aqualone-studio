"""Writes LastStickman_EPxx_upload.txt with title, description, tags, pinned comment, settings."""
import sys, importlib, json
EP = sys.argv[1]; M = importlib.import_module(EP); n = int(EP[2:])
DESC = {
 2: "Every hour, at exactly nine o'clock, the whole city resets. Same coffee. Same bus. Same crash. Everyone repeats the hour except you. Change anything they can see, and every person in the city turns on you. Then you meet the only other person who remembers.",
 3: "You wake up and the ocean is gone. Miles of sand to the horizon. The whole town walks out to explore the shipwrecks. Then, at night, something with red eyes climbs out of the deep trench, and runs straight past you toward the town.",
 4: "At noon, gravity switches off for ten seconds. The next day, twenty. Then forty. It keeps doubling. By day eight, everything that isn't tied down will float away forever. And the people who drifted too high are coming back down with red eyes.",
 5: "You wake up on a train with ninety-nine strangers. No ticket. No memory of boarding. The doors won't open. Every twelve minutes you pass the same red barn. And every twelve minutes, the conductor takes one more car.",
 6: "You signed up for a sixty-day cryosleep trial. You wake up a thousand years later in a city swallowed by forest. Everyone you knew is gone. And the machines that kept you asleep want you back in your pod.",
 7: "At 3:33 AM, every reflection on Earth stopped copying us. For three seconds. The next night, six. Then people started touching their mirrors and switching places. Yours has only one target. You.",
 8: "The sun didn't rise. Not for one day. For thirty. Two thousand survivors hide in a football stadium under the floodlights, because the things in the dark won't step into the light. But every night, there are more of them outside the fence.",
10: "A collapse traps six miners a thousand feet underground. The lamps are dying. And down the dark end of the tunnel, red eyes keep appearing. Every time they show up, somebody gets sick. The old miners have a story about them. The truth is worse.",
 11: "At exactly three o'clock, every phone on Earth rings at once. The caller ID shows your own number. Everyone who answers goes silent, walks into the street, and stands around the old radio tower, listening. Rule one: never touch their phones. Rule two: never, ever answer.",
 12: "At six in the morning, every person on Earth falls asleep. Except you and one kid. Nobody wakes up. And at night, the sleepers stand up with red eyes, and they only move when you blink.",
 13: "A storm sinks your ship. You wash up on a tiny island with a kid and the captain. Then the stars move. The island is moving, ninety miles a night, and it runs from the first ship you see. On night four, it opens its eyes.",
 14: "It snows for a hundred days straight. The town goes silent, because something under the snow hunts by sound. A plane will land six miles away on day one hundred. You have to get there without making a sound. And Pip has a cough.",
 15: "A theme park closed for twenty years. You sneak in with Pip to film it. At midnight every ride turns back on, the mascots wake up with red eyes, and the gate has a new sign: the park closes when the last guest rides.",
 16: "Your car breaks down on a shortcut through the desert with Pip in the passenger seat. Then the mirages start. A gas station. A lake. Then people with red eyes on the dunes, calling you deeper in. And everyone who followed the voices left footprints that never came back.",
 17: "A machine at a physics lab misfires, and every person in the city shrinks to one inch tall. You have twelve hours to climb a four-foot desk, which is now a skyscraper, and flip two switches the size of your body. The lab cat just woke up.",
 18: "You're the maintenance tech on the first lunar base. One night, every light on Earth goes out at once, and the radio goes silent. The oxygen recycler fails. Then the base's maintenance robots turn their eyes red and lock everyone in their rooms.",
 19: "One morning, your town is gone from every map, every GPS, every phone. Every road out leads back in. Then the edge of the world starts moving closer, and tall red-eyed figures step out of the white to erase whatever nobody remembers.",
 20: "You wake up in Pompeii, two thousand years ago, one day before Vesuvius erupts. The mountain is covered in vineyards. Nobody believes it is a volcano. You have until one in the afternoon tomorrow to get a whole street out through the gate, and the only person who listens is a baker with 81 loaves of bread.",
 9: "You get in the elevator on the hundredth floor and press lobby. It stops on ninety-seven and the doors open onto a beach. Every floor is a different world. The elevator only goes down. And some floors have things that want to get on.",
}
TITLES = {
 2: ['The City Resets Every Hour. Only You Remember.', 'Stuck in the Same Hour Forever', 'What If Every Hour Reset Except You?'],
 3: ['The Ocean Vanished Overnight', 'The Ocean Is Gone. Something Was Under It.', 'What If the Ocean Disappeared?'],
 4: ['Gravity Shuts Off. Every Day Twice as Long.', 'Gravity Is Turning Off for Good', 'What If Gravity Kept Switching Off?'],
 5: ['100 Strangers. One Train. It Never Stops.', 'Trapped on a Train That Never Stops', 'What If You Woke Up on an Endless Train?'],
 6: ['I Woke Up 1,000 Years Too Late', '1,000 Years Asleep. Something Kept Me There.', 'What If You Woke Up in the Year 3026?'],
 7: ['At 3:33 AM, Reflections Stopped Copying Us', 'My Reflection Stopped Copying Me', 'What If Mirrors Stopped Copying You?'],
 8: ['30 Days Without the Sun', "The Sun Didn't Rise. Something Else Did.", 'What If the Sun Never Came Back?'],
 9: ['The Elevator Only Goes Down', 'Every Floor Is a Different World', 'What If an Elevator Took You Anywhere?'],
 10: ['Trapped 1,000 Feet Underground', '1,000 Feet Down. Red Eyes in the Dark.', 'What If You Were Trapped in a Mine?'],
 11: ['Every Phone on Earth Rang at Once', "Don't Answer This Call", 'What If Every Phone Rang at the Same Time?'],
 12: ['Everyone on Earth Fell Asleep But Me', "Don't Blink. Don't Sleep.", 'What If Everyone Fell Asleep Except You?'],
 13: ['I Was Stranded on an Island That Moves', 'The Island Opened Its Eyes', 'What If the Island You Were Stranded On Was Alive?'],
 14: ['It Snowed for 100 Days Straight', 'Something Under the Snow Can Hear You', 'What If It Never Stopped Snowing?'],
 15: ['The Abandoned Theme Park Turned Back On', 'We Found a Golden Ticket in a Dead Theme Park', 'What If an Abandoned Theme Park Came Back to Life?'],
 16: ['Lost in the Desert. The Mirages Followed Us.', 'Two Trucks Came. One Was a Mirage.', 'What If the Mirages Could Talk?'],
 17: ['Everyone Shrank to One Inch Tall', 'The Cat Is Now the Size of a House', 'What If You Were One Inch Tall?'],
 19: ['My Town Was Erased From Every Map', 'Every Road Out of Town Leads Back In', 'What If Your Town Disappeared From Every Map?'],
 20: ['I Woke Up in Pompeii the Day Before', 'Nobody in Pompeii Believed Me', 'What If You Woke Up in Pompeii the Day Before?'],
 18: ['Stranded on the Moon When Earth Went Dark', 'Every Light on Earth Went Out', 'What If Earth Went Silent While You Were on the Moon?'],
}
titles = TITLES.get(n, [M.TITLE])
desc = DESC.get(n, "")
tags = "stickman animation, what if, survival story, stickman story, animated horror, dark animation, last stickman, what if animation, stickman survival, animated story"
txt = f"""TITLE (use this one):
{titles[0]}

BACKUP TITLES (swap in after 48 h if click-through is low):
{chr(10).join("- " + x for x in titles[1:])}

PLAYLIST: LAST STICKMAN | Episode {n}

DESCRIPTION:
{desc}

How long would YOU survive?

LAST STICKMAN is an animated what-if survival series. New impossible scenario every episode.
Subscribe so you don't miss the next one.

#stickman #whatif #animation #survival #laststickman

TAGS:
{tags}

PINNED COMMENT:
Be honest. What would you have done differently? And whose voice is on that radio? 👀

UPLOAD SETTINGS:
- Audience: No, it's not made for kids (dark survival themes, violence).
- Altered or synthetic content: No (fully animated, clearly unrealistic).
- Chapters: turn OFF "Allow automatic chapters" (story video, chapters let people skip the setup).
- End screen: link to the previous/next LAST STICKMAN episode + subscribe button (last 20 seconds are an end card).
- Thumbnail: LastStickman_EP{n:02d}_thumbnail.jpg. Use Test & Compare with a second thumbnail later if you have one.
- Category: Film & Animation.
- Music and sound effects: all original, synthesized in-house for this episode (no third-party tracks), so there is no Content ID risk. Keep this file as the rights record.
- After 48 hours: check click-through rate and how many viewers are still watching at 0:30. Low CTR: swap to a backup title or test a second thumbnail.
"""
open(f"LastStickman_EP{n:02d}_upload.txt", "w").write(txt); print("ok", n)
