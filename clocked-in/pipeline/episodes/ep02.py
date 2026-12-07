"""Clocked In EP02: The Knocker-Up (Lancashire mill town, December 1899). Structure: reverse-reveal (opens on the
job's end, rewinds to the start of the shift). Outcome: replaced by a machine.
Beat keys: t narration | s scene | hour clock | cam | figs [(who,pose,x,y,scale,face)] | d diagram | ink quill lines | card | sfx"""
EP = dict(id="ep02", job="KNOCKER-UP", place="LANCASHIRE", era="1899", ledger_no="II",
          shift="Rounds: 3 AM to 6 AM", noclock=("today", "archive"),
          myth=dict(left=["“They all used", "pea shooters.”"], right=["Mostly long poles,", "often bamboo.", "Pea shooter: one famous", "Londoner, 1930s"],
                    verdict="Poles, not peas.   Pennies, not shillings."),
          wage=dict(lines=["70 houses x 3d = 210d", "= 17s 6d a week", "rent: 3s 6d", "left: 14 shillings", "lost this year: 12 houses",
                           "Today: roughly $400 a week*"],
                    foot="*a rough comparison by share of ordinary wages, not by prices", size=58),
          board=[("1", "Gong Farmer", "London, 1480s"), ("2", "Knocker-Up", "Lancashire, 1899")], board_new=1,
          next_ledger="NEXT LEDGER: THE ROMAN FULLER")

A, T, N = "ada", "tom", "nellie"
BEATS = [
# --- cold open (0:00): reverse-reveal, the end first ---
dict(t="This is the alarm on a phone, beside an empty bed. It goes off, and someone wakes up. Nobody is paid to make sure they do.",
     s="today", cam="in", sfx=["buzz"]),
dict(t="A hundred and twenty years ago, somebody was. Ada Pilling. She was paid threepence a week, per house, to stand in the street before dawn and tap on your bedroom window with a long pole until you got up.",
     s="terrace", hour=5, cam="in", figs=[(A, "tap", 840, 800, 1.25, 1)], ink=["3d a week", "per house"], sfx=["tap"]),
dict(t="This is the last Saturday of December, eighteen ninety-nine, at ten to six in the morning. Ada is tapping on the window of number fourteen. Inside, something rings. Not her. A clock. The curtain doesn't even move. Number fourteen doesn't need her anymore. It's the twelfth house she has lost this year.",
     s="terrace", cam="still", figs=[(A, "stand", 840, 800, 1.25, 1)], lit=(2,), sfx=["ring"]),
dict(t="To understand how a woman ends up losing her living to a ticking box, we have to rewind to the start of her shift. And at the very end of this ledger, I'll tell you who woke the knocker-up.",
     s="terrace", cam="out", figs=[(A, "walk", 900, 800, 1.2, -1)]),
# --- ledger ritual (0:30) ---
dict(t="Clocked in.", card="title", sfx=["book", "stamp"]),
dict(t="From the Hall of Records, I am the Night Clerk. Last time, I opened a ledger that smelled of the pit. Tonight's is cleaner, and colder. It has frost on the cover, and pencil marks where someone counted pennies twice.",
     s="archive", cam="in", figs=[("clerk", "write", 960, 800, 1.3, 1)]),
dict(t="Name: Ada Pilling. Age: fifty two. A widow. Trade: knocker-up, also called a knocker-upper. Town: a cotton town in Lancashire, where thousands of people had to be standing at a mill gate before six every morning, and almost none of them owned a clock they trusted.",
     s="archive", cam="still", figs=[("clerk", "point", 700, 800, 1.2, 1)], ink=["Ada Pilling, 52", "Knocker-up", "Lancashire, 1899"]),
# --- before the shift: tools and clothing (1:00) ---
dict(t="Half past two in the morning. Ada is awake, in a dark kitchen, in a two up, two down house that she rents for three shillings and sixpence a week. Something woke her. Hold on to that. We'll come back to it.",
     s="kitchen", hour=2, cam="panR", figs=[(A, "sit", 860, 800, 1.2, 1)], sfx=["fire"]),
dict(t="She dresses for weather, not for looks. A thick wool shawl over her head and shoulders. Two skirts. Wooden clogs with iron rims, which ring on the stones so the street can hear her coming. A knocker-up was more often an old man, or a widow like Ada, someone the mill had no use for any more.",
     s="kitchen", cam="in", figs=[(A, "stand", 900, 800, 1.25, 1)]),
dict(t="Here is her kit. A long, light pole of bamboo, with a few wires bound to the tip, so it rattles on glass instead of cracking it. A short stick for the ground floor doors. A lantern. And a little book with every address on her round and the minute each one needs waking.",
     d="kit", cam="still", sfx=["quill"]),
dict(t="Some knockers-up carried other things. A rattle. A fishing rod. In London, years later, a woman named Mary Smith became famous for shooting dried peas at windows through a tube. Ada has never seen a pea shooter in her life. She has the pole, and she has a voice.",
     s="kitchen", cam="still", figs=[(A, "stand", 820, 800, 1.2, 1)], ink=["pole", "rattle", "fishing rod", "pea shooter"]),
# --- 3 AM: first hour, first complication (3:00) ---
dict(t="Three o'clock. Ada steps out into the street. The gas lamps are still lit. Frost on the cobbles. Every house in the row is dark, and seventy two of them are paying her to change that.",
     s="terrace", hour=3, cam="in", figs=[(A, "lantern", 700, 800, 1.2, 1)], sfx=["tick", "clogs"]),
dict(t="Here is her round. It isn't drawn by street. It's drawn by time. The baker first, at three. Then the men at the gasworks and the railway yard. Then, from about half past four, the great wave: the weavers, spinners and piecers, who all have to be through the mill gate before the engine starts at six.",
     d="round", cam="still", sfx=["quill"]),
dict(t="The first complication arrives at the first house. Joe Hartley, the baker, has to have his ovens lit by four. Ada taps. Nothing. Taps again. Nothing. Now she has a choice that every knocker-up faced every morning. Wait, or walk on.",
     s="terrace", cam="in", figs=[(A, "tap", 820, 800, 1.2, 1)], sfx=["tap"]),
dict(t="Some knockers-up gave three or four taps and moved on, and if you slept through it, that was your problem. Ada has a rule. She doesn't leave a window until she sees a face. It costs her minutes she doesn't have. But a customer who oversleeps once is a customer who buys a clock.",
     s="terrace", cam="still", figs=[(A, "tap", 840, 800, 1.2, 1)], win=(2, "baker"), win_at=6.0, sfx=["tap"]),
dict(t="On the fourth rattle, a white face appears at the glass, and a hand waves. Ada waves back and walks on. That wave is the receipt.",
     s="terrace", cam="out", figs=[(A, "walk", 900, 800, 1.2, 1)], win=(2, "baker"), sfx=["clogs"]),
# --- 4 AM ---
dict(t="Four o'clock. In some places, the customers did half the work themselves. In mining villages in County Durham, houses had a slate on the outside wall, and the men chalked the time of their shift on it, so the knocker-up could read it in the dark.",
     s="terrace", hour=4, cam="panL", figs=[(A, "lantern", 900, 800, 1.2, -1)], sfx=["tick"]),
dict(t="On Ada's street, they chalk it on the door frame instead. Four fifteen. Four forty. Five ten. A street that reads like a timetable, if you know how to read it.",
     d="slates", cam="still", sfx=["quill"]),
dict(t="Ada also has competition. At the corner she meets Constable Riley on his night beat. Some policemen earned a shilling or two on the side by knocking up the houses on their patrol, and Riley has taken three of Ada's customers this year. They nod to each other. They do not talk about it.",
     s="terrace", cam="in", figs=[("bobby", "stand", 1180, 800, 1.2, -1), (A, "stand", 820, 800, 1.2, 1)]),
# --- Myth vs Ledger (5:00) ---
dict(t="Which brings us to the myth.", card="myth0", sfx=["stamp"]),
dict(t="The myth says every knocker-up shot dried peas at the windows. The ledger says that most of them used long poles, often bamboo, or sticks, or rattles. The pea shooter belongs mostly to one famous Londoner, Mary Smith, photographed in the East End around nineteen thirty.",
     card="myth", sfx=["quill"]),
dict(t="And the pay was pennies, not shillings. Twopence a week, on a sign described in Charles Dickens's magazine. Threepence a house in a small Irish town. Sixpence a week in London by the nineteen thirties. To live on it, you needed a lot of windows.",
     card="myth2"),
# --- 5 AM: the dangerous hour (8:30 in the model, the climax of the round) ---
dict(t="Five o'clock. This is the hour that decides everything. Forty houses need waking in fifty minutes, and every one of them has a mill gate that doesn't wait.",
     s="terrace", hour=5, cam="in", figs=[(A, "tap", 480, 800, 1.2, 1)], lit=(0, 2), sfx=["tick", "tap"]),
dict(t="Here's why it mattered so much. In the mills' early decades, a worker two or three minutes late could be fined a quarter of an hour's wages, and some masters locked the gate after ten minutes, so a late worker lost the morning. Oversleeping wasn't an inconvenience. It was money.",
     d="millrules", cam="still", sfx=["quill"]),
dict(t="Number thirty one: Nellie Duckworth, a weaver with four looms, and her son Tom, who is fifteen and has just been taken on as a piecer. Tom is a heavy sleeper, and this is his second week.",
     s="terrace", cam="in", figs=[(A, "tap", 840, 800, 1.2, 1)], win=(2, "nellie"), win_at=3.0, sfx=["tap"]),
dict(t="Nellie's face comes to the glass. Tom's doesn't. Ada taps the back bedroom. Nothing. The frost has made the cobbles like glass, and she has three more houses in the next street, all due at twenty past.",
     s="terrace", cam="still", figs=[(A, "tap", 1200, 800, 1.2, 1)], win=(2, "nellie"), sfx=["tap"]),
dict(t="She breaks her own rule about noise. She takes the short stick and hammers on the front door, hard enough to wake the whole row. A window opens two doors down, and a man tells her exactly what he thinks of her. Then, finally, a light upstairs at thirty one. Tom.",
     s="terrace", cam="in", figs=[(A, "knock", 940, 800, 1.2, 1)], win=(3, "tom"), win_at=9.0, lit=(4,), sfx=["knock"]),
dict(t="She runs. Not quickly. Clogs on frost, at fifty two, with a pole over your shoulder. She slips once at the corner, and catches herself on a lamp post. The next three houses get woken at twenty two minutes past. Close enough.",
     s="backs", cam="panR", figs=[(A, "run", 800, 800, 1.2, 1)], sfx=["clogs"]),
# --- 6 AM: the mill gate ---
dict(t="Five fifty five. Across the town, the mill bell starts. Six o'clock, and the engine turns over, and the bell stops, and the gate swings shut.",
     s="mill", hour=6, cam="in", figs=[(N, "walk", 700, 820, 1.1, 1), (T, "run", 400, 830, 1.0, 1)], sfx=["bell", "tick"]),
dict(t="Tom Duckworth is through it, with his cap in his hand and his boots unlaced. He'll never know how close it was. Ada does. She hears the bell from three streets away, and starts the long walk home to bed.",
     s="mill", cam="still", figs=[(T, "stand", 960, 830, 1.0, -1), (N, "stand", 760, 820, 1.1, 1)]),
# --- midday: money, food, status (6:30) ---
dict(t="One o'clock in the afternoon. Ada slept through the morning, the way knockers-up did. Saturday is payday at the mill, and the mill pays out before dinner, so Saturday afternoon is payday for Ada too. She goes door to door, collecting her pennies.",
     s="terrace_day", hour=13, cam="in", figs=[(A, "stand", 820, 800, 1.2, 1), (N, "give", 1100, 800, 1.1, -1)], sfx=["coins"]),
dict(t="Most houses give her threepence. A few, the early ones, give fourpence. In winter, knockers-up often charged more, because dark, icy mornings were harder work. Nellie Duckworth gives her sixpence and says nothing about why.",
     s="terrace_day", cam="still", figs=[(A, "stand", 820, 800, 1.2, 1), (N, "stand", 1100, 800, 1.1, -1)], sfx=["clink"]),
dict(t="Dinner is bread and dripping and a pot of tea at her own table. Then she does her accounts, in pencil, in the little book. Two more houses tell her the same thing at the door that afternoon. Very sorry, Mrs Pilling. We've got a clock now.",
     s="kitchen", cam="in", figs=[(A, "eat", 860, 800, 1.2, 1)]),
dict(t="Where did they get them? From the shop window on Market Street. Cheap American alarm clocks, stacked like loaves, a few shillings each. Mass produced. A machine that never slips on frost and never takes Christmas off.",
     s="shop", cam="in", figs=[("shopman", "point", 1450, 800, 1.15, -1), (A, "stand", 620, 800, 1.2, 1)]),
dict(t="This is what Ada is up against. A spring, a gear train, a hammer and a bell. For the price of a few weeks of her service, it is yours forever.",
     d="alarm", cam="still", sfx=["quill", "ring"]),
dict(t="And status? Everyone in the street knows Ada. The children call her the window woman. She is trusted with the most private fact about every house: what time they get up. But a knocker-up was nobody's idea of a success. One writer of the time lumped them in with the poorest of the poor.",
     s="terrace_day", cam="out", figs=[(A, "walk", 900, 800, 1.2, 1)]),
# --- payday: Wage Ledger (10:00) ---
dict(t="Here is the wage ledger.", card="wage0", sfx=["stamp"]),
dict(t="Seventy paying houses at about threepence each is two hundred and ten pence. That's seventeen shillings and sixpence a week. Take out the rent, and she has fourteen shillings to live on, for a job that starts at half past two in the morning, six days a week. Measured against ordinary wages then and now, that's very roughly four hundred dollars a week today. And every clock in that shop window takes threepence off it.",
     card="wage", sfx=["quill", "coins"]),
# --- why the job died (11:00) ---
dict(t="So why did the knocker-up disappear? Not overnight. Adjustable alarm clocks existed by the middle of the eighteen hundreds, and for decades people didn't trust them. One knocker-up, interviewed in eighteen seventy eight, said clocks were too easy to switch off before going back to sleep.",
     s="shop", cam="panR", figs=[("shopman", "stand", 1450, 800, 1.15, -1)]),
dict(t="But clocks got cheaper and better. By nineteen fourteen, a newspaper was complaining that cheap American clocks were killing the trade in London. Mills put in hooters that could be heard across a whole town. Then came electricity. The job lingered in a few northern pockets into the nineteen seventies, and then it was gone.",
     s="mill", cam="in", ink=["1914: cheap clocks", "1970s: the last ones"], sfx=["hooter"]),
dict(t="What replaced Ada? The ticking box on the mantel. Then the clock radio. Then the phone beside your bed. The knocker-up still exists. She lives in your pocket, she never slips on frost, and you hit snooze on her every morning.",
     s="today", cam="out", sfx=["buzz"]),
# --- the reveal: who woke the knocker-up ---
dict(t="Now, I promised you an answer. Who woke the knocker-up? Back to half past two this morning, in Ada's dark kitchen.",
     s="kitchen", hour=2, cam="in", figs=[(A, "slump", 860, 800, 1.2, 1)], sfx=["tick"]),
dict(t="On the mantel above the fire, there is a small tin alarm clock. Ada bought it herself, two winters ago, from the same shop window. It wakes her every night. The machine that is taking her round, one house at a time, is the machine that gets her up to walk it.",
     s="kitchen", cam="in", figs=[(A, "stand", 820, 800, 1.2, 1)], hl_clock=True, sfx=["ring"]),
dict(t="That isn't a twist I invented. One real knocker-up, William Crompton of Bolton, was photographed at seventy two, after fifty three years in the trade. The caption says he was woken every morning by an alarm clock.",
     s="archive", cam="still", figs=[("clerk", "point", 700, 800, 1.2, 1)], ink=["William Crompton", "Bolton, age 72", "woken by an alarm clock"]),
# --- verdict (12:00) ---
dict(t="The Archivist's verdict.", card="verdict0", sfx=["stamp"]),
dict(t="The knocker-up was never in danger of drowning in a pit. She was cold, underpaid, and always tired, but she was clean, and trusted, and her street needed her. That makes her job less disgusting than the gong farmer's. It also makes it sadder. The gong farmer was paid well to do what nobody wanted to do. The knocker-up was paid pennies to do what a machine would soon do better.",
     s="archive", cam="in", figs=[("clerk", "write", 960, 800, 1.3, 1)]),
dict(t="On the Worst Jobs Leaderboard, the knocker-up goes in at number two. The gong farmer keeps the top spot, for now.",
     card="board", sfx=["stamp"]),
dict(t="As for Ada, the ledger ends in the spring of nineteen hundred. Her round is down to fifty houses. The last line, in her own pencil, says: took in washing. Replaced, like so many after her, by a machine.",
     s="kitchen", cam="out", figs=[(A, "sit", 860, 800, 1.2, 1)]),
dict(t="Next ledger: a Roman fuller, who cleaned the empire's togas by stamping on them in tubs of something collected from public toilets. Would you have taken Ada's job, or the gong farmer's? Tell me in the comments, and I'll open the next ledger.",
     s="archive", cam="still", figs=[("clerk", "point", 760, 800, 1.2, 1)]),
dict(t="", card="sources"),
]

TITLE = "A Day as a Victorian Knocker-Up: The Human Alarm Clock"
SOURCES = ["Arunima Datta, 'Knocker Ups', Journal of Victorian Culture (2020)", "Akanksha Singh, 'Who and What Was a Knocker-Upper?', JSTOR Daily (2023)",
           "Sue Wilkes, 'King Cotton's Timetable' (2015)", "Atlas Obscura, 'Remembering the Knocker-Ups' (on Mary Smith, John Topham photographs)",
           "Snopes, 'Who Were the Knocker-Uppers?' (Huron Expositor, 1878; BBC)", "Wikipedia, 'Knocker-up' (Ferryhill wake-up slates)"]

DESC_TOP = ["Before alarm clocks, mill towns paid a person a few pennies a week to tap on their bedroom window before dawn.",
            "Follow one knocker-up through a full round, 3 AM to 6 AM, and find out who woke the knocker-up, and what replaced her."]
CHAPTERS = [(0, "Cold open: the last window"), (4, "The ledger opens"), (7, "2:30 AM: the kit"), (11, "3 AM: the round begins"),
            (16, "4 AM: chalk and competition"), (19, "Myth vs. Ledger"), (22, "5 AM: the hour that decides everything"),
            (28, "6 AM: the mill gate"), (30, "Payday and the clock shop"), (37, "Wage Ledger"), (39, "Why the job died"),
            (42, "Who woke the knocker-up?"), (45, "Archivist's verdict")]
FACTS = ["Most knockers-up used long poles, often bamboo; London's Mary Smith (1930s) is the famous pea-shooter user.",
         "Typical pay was a few pence per house per week: 2d in one Dickens-era advertisement, 3d in Louth, 6d for Mary Smith in London.",
         "In early Lancashire mills, being two or three minutes late could cost fifteen minutes' wages, and some gates were locked after ten minutes.",
         "Miners in Ferryhill, County Durham chalked their shift times on 'wake-up slates' outside their houses.",
         "Bolton knocker-up William Crompton, 72, was himself woken by an alarm clock (Hulton Archive caption)."]
TAGS = ["knocker up", "knocker upper", "victorian jobs", "worst jobs in history", "human alarm clock", "history documentary",
        "animated history", "Clocked In", "industrial revolution", "Lancashire history"]
HASHTAGS = ["#history", "#victorian", "#ClockedIn"]
COMMENT = "Next ledger is the Roman fuller. Quick vote: would you rather take (A) the knocker-up's job, or (B) the gong farmer's?"
