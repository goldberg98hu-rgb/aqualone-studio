B = lambda say, **k: dict(say=say, **k)
SCRIPTS = {
 "venus": dict(top=(.03, .03, .12), bot=(.12, .05, .2), title="A day on Venus is longer than its year #shorts", beats=[
  B("Benson here. Quick one. A day on Venus is longer than its year.", big="VENUS|DAY > YEAR", expr="shock", scene="venus"),
  B("Venus spins so slowly, one full turn takes about two hundred forty three Earth days.", expr="happy", scene="venus", spin=.4, badge="243 DAYS"),
  B("But it circles the sun in only two hundred twenty five.", expr="smug", scene="venus", spin=.4, badge="225 DAYS"),
  B("So the planet finishes its year before it finishes one spin.", expr="shock", scene="venus", spin=1.2, badge="YEAR < DAY"),
  B("It also spins backwards. The sun rises in the west.", expr="smug", scene="venus", spin=-1.2, badge="BACKWARDS"),
  B("Follow Benson. I do one weird fact a day.", expr="happy", big="FOLLOW|BENSON"),
 ]),
 "goldfish": dict(top=(.02, .08, .18), bot=(.03, .2, .3), title="Goldfish do NOT have a 3 second memory #shorts", beats=[
  B("Goldfish have a three second memory. Let's test that.", big="3 SECOND|MEMORY?", expr="smug", scene="goldfish"),
  B("Scientists rang a bell right before feeding a group of goldfish.", expr="neutral", scene="goldfish", bell=True),
  B("Then they stopped. Weeks later, they rang it again.", expr="neutral", scene="goldfish", bell=True),
  B("The fish swam straight to the feeding spot.", expr="shock", scene="goldfish", badge="THEY REMEMBERED"),
  B("Goldfish can remember things for months. Some studies say longer.", expr="happy", scene="goldfish", badge="MONTHS", bc=(.5, 1, .5)),
  B("The three second thing is a myth. Follow Benson for more.", expr="smug", big="MYTH|BUSTED"),
 ]),
 "banana": dict(top=(.04, .1, .06), bot=(.02, .06, .12), title="Benson vs a banana #shorts", beats=[
  B("Fun fact. A banana is slightly radioactive.", big="RADIOACTIVE|BANANA", expr="shock", scene="banana", rings=True),
  B("It has potassium forty, a natural radioactive isotope.", expr="neutral", scene="banana", rings=True),
  B("One banana gives you about point one micro sieverts.", expr="neutral", scene="banana", rings=True, badge="0.1 µSv"),
  B("A dental x-ray is around five. Fifty bananas.", expr="smug", scene="banana", badge="50 BANANAS"),
  B("So I ate a banana. I am now technically more radioactive.", expr="happy", scene="banana", badge="+0.0000001%"),
  B("Do not worry. You are fine. Follow Benson.", expr="smug", big="BANANA|SAFE"),
 ]),
 "tunnel": dict(top=(.1, .04, .04), bot=(.04, .04, .12), title="What if you fell through the Earth? #shorts", beats=[
  B("What if you dug a tunnel straight through the Earth?", big="THROUGH|THE EARTH", expr="shock", scene="tunnel", fall=False),
  B("Ignoring the lava and the pressure, you would just fall.", expr="worried", scene="tunnel", fall=True),
  B("You speed up until the center, then slow down on the other side.", expr="neutral", scene="tunnel", fall=True),
  B("The trip takes about forty two minutes.", expr="happy", scene="tunnel", fall=True, badge="42 MINUTES"),
  B("You stop right at the other side. Then you fall back again.", expr="smug", scene="tunnel", fall=True),
  B("Reality says you would melt first. Follow Benson.", expr="worried", big="YOU'D|MELT"),
 ]),
 "million": dict(top=(.05, .03, .15), bot=(.02, .1, .2), title="Benson counts to a million #shorts", beats=[
  B("Benson will now count to one million.", big="ONE|MILLION", expr="smug", scene="count", n="1"),
  B("One. Two. Three. One number per second.", expr="neutral", scene="count", n="3", bar=.00001, barlabel="0%"),
  B("No sleep. No breaks. Every single second.", expr="worried", scene="count", n="86,400", bar=.086, barlabel="1 DAY = 8.6%"),
  B("It would take nearly twelve days.", expr="shock", scene="count", n="11.6", bar=1.0, barlabel="11.6 DAYS", badge="DAYS"),
  B("I got to four and got bored. Follow Benson.", expr="happy", big="GOT TO|FOUR"),
 ]),
}

# ---- batch 2026-12-03 ----
SCRIPTS.update({
 "mars": dict(top=(.35, .14, .1), bot=(.12, .04, .05), title="Can Benson survive Mars with no space suit? #shorts", beats=[
  B("Can I survive on Mars with no space suit? Let's find out.", big="MARS|NO SUIT?", expr="smug", scene="mars"),
  B("The air here is less than one percent as thick as Earth's.", expr="worried", scene="mars", badge="<1% AIR"),
  B("So the water on your tongue starts to boil, even though it's freezing.", expr="shock", scene="mars", read="-60°C", bubbles=True),
  B("About fifteen seconds in, you pass out.", expr="worried", scene="mars", timer=15),
  B("Final score. Benson, fifteen seconds. Mars, forever.", expr="sad", scene="mars", badge="MARS WINS", bc=(1, .4, .3)),
  B("Next time I'm bringing a suit. Follow Benson.", expr="happy", big="BRING|A SUIT"),
 ]),
 "octopus": dict(top=(.02, .1, .2), bot=(.01, .03, .12), title="An octopus heart stops when it swims #shorts", beats=[
  B("An octopus has three hearts. Watch what happens when it swims.", big="THREE|HEARTS", expr="shock", scene="octo", hearts=3),
  B("Two hearts push blood through the gills. One pumps it to the body.", expr="neutral", scene="octo", hearts=3),
  B("And its blood is blue, because it uses copper instead of iron.", expr="happy", scene="octo", hearts=3, blue=True, badge="BLUE BLOOD"),
  B("Here's the twist. When it swims, the body heart stops beating.", expr="shock", scene="octo", hearts=3, stop=True, swim=True, badge="HEART OFF", bc=(1, .4, .4)),
  B("That's why octopuses would rather crawl. Swimming wears them out.", expr="smug", scene="octo", hearts=3, badge="CRAWL > SWIM"),
  B("Three hearts, and it still skips cardio. Relatable. Follow Benson.", expr="smug", big="SKIPS|CARDIO"),
 ]),
 "paper": dict(top=(.08, .07, .12), bot=(.15, .1, .06), title="Benson tries to fold paper 8 times (Part 1) #shorts", beats=[
  B("Everyone says paper can't be folded more than seven times. I'm doing eight.", big="8 FOLDS?", expr="smug", scene="paper", folds=0),
  B("Fold one. Fold two. Fold three. Eight layers already.", expr="happy", scene="paper", folds=3),
  B("Every fold doubles it. Fold six is sixty four layers thick.", expr="neutral", scene="paper", folds=6),
  B("Fold seven. One hundred twenty eight layers. It barely bends.", expr="worried", scene="paper", folds=7),
  B("Fold eight. It won't go. But in two thousand two, a student folded paper twelve times.", expr="shock", scene="paper", folds=7, shake=True, badge="12 FOLDS?!"),
  B("She used a strip over a kilometer long. Tomorrow, I get one. Part two.", expr="smug", big="PART 2|TOMORROW"),
 ]),
 "hum": dict(top=(.1, .05, .16), bot=(.04, .02, .08), title="Try to hum while pinching your nose #shorts", beats=[
  B("Try this right now. Pinch your nose and hum.", big="PINCH +|HUM", expr="smug", scene="hum", notes=True),
  B("Go on. I'll wait.", expr="neutral", scene="hum", pinch=True),
  B("You can't. A closed mouth hum pushes air out through your nose.", expr="happy", scene="hum", notes=True, arrows=True),
  B("Block the nose, and the air has nowhere to go. The hum dies.", expr="worried", scene="hum", pinch=True, badge="NO AIR = NO HUM"),
  B("Now watch me do it. Easy. Not even trying.", expr="smug", scene="hum", notes=True, nonose=True),
  B("Because I don't have a nose. Rules are for faces. Follow Benson.", expr="happy", big="NO NOSE|NO RULES"),
 ]),
 "floor": dict(top=(.12, .08, .04), bot=(.05, .03, .02), title="The 5 second rule is a lie (science says) #shorts", beats=[
  B("Five second rule! I dropped my cookie. One, two...", big="5 SECOND|RULE", expr="shock", scene="floor", drop=True),
  B("Bad news. Scientists at Rutgers tested this in twenty sixteen.", expr="worried", scene="floor", clock="0.0s"),
  B("Bacteria can jump onto food in less than one second.", expr="shock", scene="floor", germs=True, badge="< 1 SECOND", bc=(.5, 1, .4)),
  B("Wet food picks up the most. Watermelon was the worst.", expr="worried", scene="floor", germs=True, melon=True, badge="WATERMELON = WORST"),
  B("And carpet? It passed on the fewest germs of all.", expr="happy", scene="floor", carpet=True, badge="CARPET = FEWEST"),
  B("So the real rule is, drop it on the carpet. Wait. That's not the lesson.", expr="smug", big="DROP IT ON|THE CARPET?"),
 ]),
})
