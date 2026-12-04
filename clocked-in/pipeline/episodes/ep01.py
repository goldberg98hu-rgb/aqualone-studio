"""Clocked In EP01: The Gong Farmer (London, 1480s). Structure: chronological shift. Outcome: thriving.
Beat keys: t narration | s scene | hour clock | cam | figs [(who,pose,x,y,scale,face)] | d diagram | ink quill lines | card | fill pit level | sfx"""
EP = dict(id="ep01", job="GONG FARMER", place="LONDON", era="1480s", ledger_no="I")

W, S, H = "wat", "simkin", "hob"
BEATS = [
# --- cold open (0:00) ---
dict(t="Look down at the street outside a modern London office at night. Under the pavement, a pipe carries away everything a building flushes. Nobody thinks about it.",
     s="modern", cam="in", sfx=["hum"]),
dict(t="Five hundred years ago, there was no pipe. There was a man. He worked only between nine at night and five in the morning, and he was paid two shillings for every ton he carried out of a cellar by hand.",
     s="street", hour=21, cam="in", figs=[(W, "stand", 960, 760, 1.25, 1)], ink=["2 shillings", "per TON"]),
dict(t="Tonight, that man needs this shift to pay for his daughter's future. His job is gone now. By the end of this ledger, you'll know exactly what replaced him, and why he might have been the best-paid man you'd ever refuse to shake hands with.",
     s="home", cam="out", figs=[(W, "stand", 820, 760, 1.2, 1), ("agnes", "stand", 1120, 790, 1.0, -1)]),
# --- ledger ritual (0:30) ---
dict(t="Clocked in.", card="title", sfx=["book", "stamp"]),
dict(t="From the Hall of Records, I am the Night Clerk. Every ledger on these shelves holds one shift from a job the world no longer needs. Tonight's ledger is damp at the corners, and I'm told that's not water.",
     s="archive", cam="in", figs=[("clerk", "write", 960, 800, 1.3, 1)]),
dict(t="Name: Wat Colley. Age: thirty four. Trade: gong farmer, sometimes called a gongfermor, later a nightman. City: London, in the reign of Edward the Fourth. The word gong meant a privy. Wat farmed what was underneath it.",
     s="archive", cam="still", figs=[("clerk", "point", 700, 800, 1.2, 1)], ink=["Wat Colley, 34", "Gong farmer", "London, 1480s"]),
# --- before the shift: tools and clothing (1:00) ---
dict(t="Eight forty five in the evening. Wat lives where the city lets men of his trade live: in a few set lanes, away from everyone else. Gong farmers were confined to particular areas, and the town wanted them that way.",
     s="home", hour=20, cam="panR", figs=[(W, "sit", 860, 800, 1.2, 1)], sfx=["fire"]),
dict(t="His daughter Agnes is thirteen. A silkwoman on Soper Lane has offered to take her as an apprentice. It is a real trade with a real future, clean hands and a shop counter. But Agnes needs four shillings for a gown and a bed by Lady Day. Wat has one shilling saved.",
     s="home", cam="in", figs=[("agnes", "stand", 1080, 790, 1.05, -1), (W, "sit", 820, 800, 1.2, 1)], ink=["needed: 4s", "saved: 1s"]),
dict(t="So tonight's job matters. A wool merchant on Bucklersbury, a Master Fenn, has a cesspit that has not been emptied in two years. Cesspits were usually cleared about every couple of years. This one is full.",
     s="home", cam="still", figs=[(W, "stand", 900, 790, 1.2, 1)]),
dict(t="Here is his kit. Wooden buckets, a long rope, a short spade, and a hand cart with barrels. Every tool is simple. The skill is in using them without falling in.",
     d="tools", cam="still", sfx=["quill"]),
dict(t="He takes his partner, Simkin, a grey bearded man who has done this for twenty years, and his nephew Hob, who is eleven. Crews were usually three or four men, and boys were sent into the tight spaces where an adult could not fit.",
     s="street", hour=20, cam="panL", figs=[(S, "walk", 700, 790, 1.15, 1), (W, "walk", 950, 790, 1.2, 1), (H, "walk", 1150, 820, 0.85, 1)], sfx=["steps"]),
# --- 9 PM: first hour (3:00) ---
dict(t="Nine o'clock. A bell sounds across the rooftops, and Wat's shift is allowed to begin. In London, gong farmers could only work at night, from nine in the evening to five in the morning. Their trade was the reason the night smelled the way it did.",
     s="street", hour=21, cam="in", figs=[(S, "walk", 650, 790, 1.15, 1), (W, "walk", 900, 790, 1.2, 1), (H, "walk", 1100, 820, 0.85, 1)], sfx=["bell", "tick"]),
dict(t="Here is the route Wat has planned for the night: from the merchant's house on Bucklersbury, down through the lanes toward the river, to a wharf on the Thames where the city's filth was loaded onto boats.",
     d="map", cam="still", sfx=["quill"]),
dict(t="Master Fenn's steward lets them into the back yard with his sleeve pressed over his nose. He does not come any further. The privy is a small wooden house above, and the waste falls down a wooden chute into a pit under the cellar floor.",
     s="yard", cam="in", figs=[("fenn", "point", 1250, 780, 1.1, -1), (W, "stand", 820, 790, 1.2, 1), (S, "stand", 620, 790, 1.15, 1), (H, "stand", 980, 820, 0.85, 1)]),
dict(t="Here is what they are about to open. Upper floors fed the pit through chutes. The pit itself was rarely watertight, so the liquid seeped away into the ground, and what stayed behind was the thick part. That is what Wat is paid to move.",
     d="pit", cam="still", sfx=["quill"]),
dict(t="The first complication arrives before the first bucket. When Simkin lifts the boards, the air that comes up is so foul that Hob staggers back against the wall.",
     s="pit", cam="in", fill=0.92, figs=[(S, "kneel", 640, 330, 1.0, 1), (W, "stand", 880, 330, 1.0, 1), (H, "slump", 1120, 340, 0.75, -1)], sfx=["creak"]),
dict(t="This was not just unpleasant. It was the most dangerous part of the job. The fumes from a deep pit could make a man faint, and men did suffocate. Wat makes them wait, with the boards open, before anyone goes down.",
     s="pit", cam="still", fill=0.92, figs=[(S, "stand", 640, 330, 1.0, 1), (W, "point", 880, 330, 1.0, 1), (H, "sit", 1120, 340, 0.75, -1)]),
# --- 10 PM ---
dict(t="Ten o'clock. They start. Wat stands on a plank at the edge with a spade. Simkin hauls each full bucket up on the rope. Hob carries it out to the barrels on the cart. Shovel, haul, carry. Shovel, haul, carry.",
     s="pit", hour=22, cam="in", fill=0.9, figs=[(W, "shovel", 900, 560, 1.0, 1), (S, "haul", 640, 330, 1.0, 1), (H, "carry", 1150, 340, 0.75, 1)], sfx=["tick", "shovel"]),
dict(t="It is slow. A ton is a lot of buckets. In 1281, records from Newgate Gaol show it took thirteen men five nights to empty one privy there. Wat has three people and one night.",
     s="pit", cam="out", fill=0.85, figs=[(W, "shovel", 900, 560, 1.0, 1), (S, "haul", 640, 330, 1.0, 1), (H, "carry", 1150, 340, 0.75, 1)], ink=["Newgate, 1281", "13 men, 5 nights"]),
dict(t="Here is the cart. Barrels on two wheels, pulled by hand through streets with no lamps. A full barrel could slosh. A dropped barrel was a disaster, and a fine.",
     d="cart", cam="still", sfx=["quill"]),
# --- 11 PM ---
dict(t="Eleven o'clock. The first barrels are full. Simkin and Wat push the cart out of the yard, and Hob runs ahead with a lantern. The streets are empty except for the watch, who step aside without being asked.",
     s="cart", hour=23, cam="panR", figs=[(W, "push", 900, 790, 1.2, 1), (S, "push", 680, 790, 1.15, 1), (H, "lantern", 1250, 820, 0.85, 1)], sfx=["tick", "cart"]),
dict(t="Why not just tip it into the nearest ditch? Because the city was watching. Londoners were fined for throwing waste out of their windows, and one gong farmer caught dumping where he shouldn't was made to stand in the stuff up to his neck while people looked on.",
     s="cart", cam="in", figs=[(W, "push", 900, 790, 1.2, 1), (S, "push", 680, 790, 1.15, 1)]),
# --- Myth vs Ledger (5:00) ---
dict(t="Which brings us to the myth.", card="myth0", sfx=["stamp"]),
dict(t="The myth says the gong farmer was the poorest wretch in the city, paid in scraps. The ledger says otherwise. In the late fifteenth century, the standard rate was two shillings a ton. A skilled builder in southern England earned about sixpence a day. That means one ton was worth about four days of a craftsman's wages.",
     card="myth", sfx=["quill"]),
dict(t="Gong farmers were outcasts, yes. They were not poor. People paid well for a job nobody else would touch, and some crews also kept the valuables they found in the muck.",
     card="myth2"),
# --- midnight: the wharf, money and food (6:30) ---
dict(t="Midnight. The cart reaches the river. London had dumping places on the Thames, like the Dung Wharf, where the waste was loaded onto barges.",
     s="wharf", hour=0, cam="in", figs=[(W, "push", 760, 790, 1.15, 1), (S, "stand", 560, 790, 1.1, 1)], sfx=["tick", "water"]),
dict(t="From there, the barges carried it out to the fields. Farmers bought it as fertiliser. Nothing in the medieval city was wasted, not even this.",
     d="barge", cam="still", sfx=["quill"]),
dict(t="On the way back, they eat. Bread and a lump of cheese from Simkin's bag, eaten standing up, with hands that have been wiped but not washed. Nobody comments. Simkin says the trick is to stop smelling it by the second hour. Wat says the trick is to stop thinking about the third.",
     s="street", cam="out", figs=[(S, "eat", 760, 790, 1.15, 1), (W, "eat", 1000, 790, 1.2, -1)]),
dict(t="Status, at midnight, is simple. Wat earns more in a good night than his neighbour the cooper earns in a week. And when he walks into a tavern, men pick up their cups and move to the far end of the room. Both things are true at once.",
     s="street", cam="in", figs=[(W, "stand", 960, 790, 1.25, 1)], ink=["paid well", "sat alone"]),
# --- 1 AM ---
dict(t="One o'clock. Back in the pit, the level is dropping. Below the soft layer is the old, packed layer, two years deep. Wat cuts into it with the spade, block by block.",
     s="pit", hour=1, cam="in", fill=0.6, figs=[(W, "shovel", 900, 600, 1.0, 1), (S, "haul", 640, 330, 1.0, 1), (H, "carry", 1150, 340, 0.75, 1)], sfx=["tick", "shovel"]),
dict(t="His spade strikes something hard. Not a stone. A small leather purse, sealed by the muck, and inside it, a silver ring. Somebody upstairs dropped it down the chute, maybe years ago, and never told anyone.",
     s="pit", cam="in", fill=0.58, figs=[(W, "kneel", 900, 600, 1.0, 1)], sfx=["clink"]),
dict(t="Simkin grins. By custom, he says, what the pit gives, the farmer keeps. Wat turns the ring over in his fingers and puts it in his belt pouch. He doesn't say what he plans to do with it.",
     s="pit", cam="still", fill=0.58, figs=[(W, "stand", 900, 600, 1.0, 1), (S, "point", 640, 330, 1.0, 1)]),
# --- 2 AM: the most dangerous hour (8:30) ---
dict(t="Two o'clock. Now the pit is deep enough that Wat can no longer reach the bottom from the plank. Someone has to go down on the rope. And the bottom is where the fumes are worst.",
     s="pit", hour=2, cam="in", fill=0.35, figs=[(W, "stand", 900, 330, 1.0, 1), (S, "stand", 640, 330, 1.0, 1), (H, "stand", 1120, 340, 0.75, -1)], sfx=["tick"]),
dict(t="This was the job's real risk. The records of London's coroners hold the case of Richard the Raker, who in 1326 fell through the rotten boards of a privy and drowned in the pit below. A rotten plank, a bad breath of air, a slip in the dark. That was all it took.",
     s="pit", cam="out", fill=0.35, figs=[(W, "point", 900, 330, 1.0, 1), (H, "slump", 1120, 340, 0.75, -1)], ink=["Coroners' Roll", "1326"]),
dict(t="Hob is the one who fits. Wat ties the rope under the boy's arms himself, twice, and tells Simkin that if Hob stops answering, he pulls, no matter what. Hob goes down with a small bucket. Every few seconds Wat calls his name. Every few seconds, Hob answers.",
     s="pit", cam="in", fill=0.3, figs=[(H, "hang", 900, 560, 0.75, 1), (W, "haul", 760, 330, 1.0, 1), (S, "haul", 560, 330, 1.0, 1)], sfx=["rope"]),
dict(t="Then he doesn't. Wat and Simkin heave together, and Hob comes up limp and grey, and lies on the cellar floor coughing. Thirty seconds. A minute. Then he sits up and swears like a bargeman, and Simkin laughs so hard he has to sit down too.",
     s="pit", cam="still", fill=0.3, figs=[(H, "slump", 1000, 340, 0.75, -1), (W, "kneel", 820, 330, 1.0, 1), (S, "sit", 600, 330, 1.0, 1)], sfx=["cough"]),
dict(t="Nobody goes down again. Wat finishes the bottom himself, from the rope, in short trips, breathing through a rag, coming up every few loads. It's slower. It's how you stay alive in this trade.",
     s="pit", cam="in", fill=0.15, figs=[(W, "hang", 900, 620, 1.0, 1), (S, "haul", 640, 330, 1.0, 1)], sfx=["shovel"]),
# --- 3 AM / 4 AM ---
dict(t="Three o'clock. The last barrels go to the river. Four o'clock. They scatter clean straw and sweep the yard, because a merchant who finds a mess doesn't pay the full rate.",
     s="yard", hour=3, cam="panR", figs=[(W, "sweep", 900, 790, 1.2, 1), (H, "sit", 1200, 820, 0.85, -1)], sfx=["tick", "sweep"]),
dict(t="By Simkin's count, it was very nearly three tons. Three tons out of a single merchant's house, moved by hand, by three people, in one night.",
     s="yard", hour=4, cam="in", figs=[(S, "point", 760, 790, 1.15, 1), (W, "stand", 1000, 790, 1.2, -1)], ink=["about 3 tons"], sfx=["tick"]),
# --- payday: Wage Ledger (10:00) ---
dict(t="Five o'clock. The bell. Their time is up, and the city's day is about to begin. The steward comes to the door at first light with the money counted out on a cloth.",
     s="payday", hour=5, cam="in", figs=[("fenn", "stand", 1250, 790, 1.1, -1), (W, "stand", 900, 790, 1.2, 1), (S, "stand", 680, 790, 1.15, 1), (H, "stand", 1060, 820, 0.85, 1)], sfx=["bell", "tick", "coins"]),
dict(t="Before he takes it, Wat holds out the silver ring. He says it came up from the pit and it must belong to the house. The steward stares at it, then at him, and goes inside. He comes back with an extra shilling. Master Fenn's wife, he says, had wept over that ring for a year.",
     s="payday", cam="in", figs=[(W, "give", 960, 790, 1.2, 1), ("fenn", "stand", 1250, 790, 1.1, -1)], sfx=["clink"]),
dict(t="Here is the wage ledger.", card="wage0", sfx=["stamp"]),
dict(t="Three tons at two shillings a ton is six shillings for the crew. Wat takes three, Simkin two, and Hob one. Plus the shilling for the ring. Measured against a skilled builder's wage of sixpence a day, Wat's four shillings came to eight days of a craftsman's pay, earned in one night. In today's money, measured the same way, that is roughly two thousand dollars.",
     card="wage", sfx=["quill", "coins"]),
dict(t="Add his one shilling saved, and Wat has five. Agnes needed four. She will have her gown, her bed, and a place behind a shop counter on Soper Lane.",
     s="home", hour=6, cam="in", figs=[("agnes", "cheer", 1080, 790, 1.05, -1), (W, "stand", 820, 790, 1.2, 1)], ink=["5s in hand", "4s needed"]),
# --- why the job died (11:00) ---
dict(t="So why does nobody do this job anymore? It took centuries. A flushing toilet was designed in England as early as 1596, but it stayed a curiosity for a very long time. Cesspits, and the men who emptied them, lasted into the eighteen hundreds.",
     s="sewer", cam="in"),
dict(t="Then London's waste overwhelmed the river. In the hot summer of 1858, the stench from the Thames became known as the Great Stink. Parliament finally paid for a vast network of sewers, built over the following years. Water closets spread through English homes. Once the waste flowed away by itself, the nightman had nothing left to carry.",
     s="sewer", cam="panR", ink=["1858", "The Great Stink"]),
dict(t="The job didn't vanish completely. Today, vacuum trucks still pump out septic tanks in places without sewers. The pay is decent. The hours are better. And nobody has to be lowered in on a rope.",
     s="modern", cam="out", sfx=["hum"]),
# --- verdict (12:00) ---
dict(t="The Archivist's verdict.", card="verdict0", sfx=["stamp"]),
dict(t="The gong farmer worked in the dark, breathed air that could kill him, lived where the city put him, and drank alone. He was also paid like a craftsman, worked a short night, and went home with money most of London never saw in a week. It is the worst job I have ever opened a ledger for, and the best paid worst job I may ever find.",
     s="archive", cam="in", figs=[("clerk", "write", 960, 800, 1.3, 1)]),
dict(t="It goes to the top of the Worst Jobs Leaderboard, at number one. For now. Every job after this one has to beat it.",
     card="board", sfx=["stamp"]),
dict(t="Next ledger: a Victorian knocker up, paid to wake a whole street before dawn, by shooting dried peas at their bedroom windows. Who woke the knocker up? Tell me what you think, and I'll open that ledger next.",
     s="archive", cam="still", figs=[("clerk", "point", 760, 800, 1.2, 1)]),
dict(t="", card="sources"),
]

TITLE = "What a Shift as a Medieval Gong Farmer Was Actually Like"
SOURCES = ["Barbara Hanawalt, Growing Up in Medieval London (1995)", "Tony Robinson, The Worst Jobs in History (2004)",
           "Emily Cockayne, Hubbub: Filth, Noise and Stench in England (2007)", "Dan Snow, Filthy Cities (BBC Two, 2011)",
           "Matt Lewis, '10 of the Worst Jobs in History', History Hit (2022)", "J. Munro, analysis of the Phelps Brown and Hopkins wage series"]

DESC_TOP = ["Five hundred years ago, someone had to empty London's cesspits by hand, and he was paid by the ton.",
            "Follow one gong farmer through a full night shift, 9 PM to 5 AM, and find out why the job disappeared."]
CHAPTERS = [(0, "Cold open"), (3, "The ledger opens"), (6, "Before the shift: tools"), (11, "9 PM: the shift begins"),
            (17, "10 PM: shovel, haul, carry"), (20, "11 PM: the cart"), (22, "Myth vs. Ledger"), (25, "Midnight: Dung Wharf"),
            (29, "1 AM: something in the pit"), (32, "2 AM: the most dangerous hour"), (37, "3 AM to 5 AM"), (41, "Wage Ledger"),
            (44, "Why the job died"), (47, "Archivist's verdict")]
FACTS = ["London's gong farmers could only work at night, from 9 PM to 5 AM.",
         "In the late 1400s the standard rate was two shillings per ton removed.",
         "A skilled builder in southern England earned about sixpence a day, so one ton paid about four days' wages.",
         "Records from Newgate Gaol in 1281 say it took 13 men five nights to empty one privy.",
         "The Great Stink of 1858 pushed Parliament to fund London's modern sewer network."]
TAGS = ["gong farmer", "medieval jobs", "worst jobs in history", "medieval London", "history documentary", "animated history",
        "Clocked In", "history of toilets", "Tudor history", "nightman"]
HASHTAGS = ["#history", "#medieval", "#ClockedIn"]
COMMENT = "Next ledger is the Victorian knocker-up. Who do you think woke the knocker-up: (A) another knocker-up, or (B) nobody, they just never slept?"
