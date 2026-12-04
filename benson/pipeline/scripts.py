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

# ---- batch 2026-12-04 ----
SCRIPTS.update({
 "paper2": dict(top=(.1, .08, .06), bot=(.2, .14, .08), title="Benson folds a kilometer of paper (Part 2) #shorts", beats=[
  B("Part two. Paper beat me at fold eight. So today I brought this.", big="PART 2", expr="smug", scene="strip", folds=0),
  B("Over a kilometer of toilet paper. The same trick a student used in two thousand two.", expr="happy", scene="strip", folds=0, badge="1.2 KM"),
  B("A long strip folds in one direction, so it gets shorter, not wider.", expr="neutral", scene="strip", folds=4),
  B("Fold eight. Fold nine. Fold ten. I have been walking for an hour.", expr="worried", scene="strip", folds=10, badge="10 FOLDS"),
  B("Fold eleven. Two thousand forty eight layers. And I don't even have arms.", expr="shock", scene="strip", folds=11, shake=True),
  B("Fold twelve. It tore. Eleven folds. Britney Gallivan still wins. Follow Benson.", expr="sad", scene="strip", folds=11, tear=True, badge="11 / 12", bc=(1, .5, .4)),
 ]),
 "spin": dict(top=(.02, .04, .12), bot=(.04, .1, .2), title="What if Earth stopped spinning for one second? #shorts", beats=[
  B("What if the Earth stopped spinning? Just for one second.", big="EARTH|STOPS?", expr="shock", scene="earth"),
  B("At the equator, the ground moves about one thousand six hundred seventy kilometers an hour.", expr="neutral", scene="earth", badge="1,670 KM/H"),
  B("If the planet stops, you don't. You keep flying east at that speed.", expr="worried", scene="earth", stop=True, fling=True),
  B("So does the air. That's wind faster than any hurricane ever measured.", expr="shock", scene="earth", stop=True, fling=True, badge="WIND > HURRICANE", bc=(1, .5, .4)),
  B("Lucky for me, I float. I'd be totally fine.", expr="smug", scene="earth", stop=True),
  B("Wait. Wind pushes floating things too. See you next continent. Follow Benson.", expr="shock", scene="earth", stop=True, fling=True, slide=700),
 ]),
 "lemon": dict(top=(.12, .12, .02), bot=(.04, .08, .02), title="Benson vs a lemon: can it charge a phone? #shorts", beats=[
  B("Benson versus a lemon. Can it charge my phone?", big="BENSON|VS LEMON", expr="smug", scene="lemon"),
  B("Stick in a zinc nail and a copper coin, and the lemon becomes a battery.", expr="happy", scene="lemon", wires=True),
  B("It makes just under one volt. Not bad for fruit.", expr="happy", scene="lemon", wires=True, badge="0.9 VOLTS"),
  B("But almost no current. The phone doesn't even notice.", expr="worried", scene="lemon", wires=True, phone=True, badge="0%", bc=(1, .4, .3)),
  B("To really charge it, you'd need thousands of lemons wired together.", expr="shock", scene="lemon", many=True, badge="THOUSANDS"),
  B("Final score. Lemon, zero percent. Me, one lemonade. Follow Benson.", expr="happy", big="0% CHARGE|1 LEMONADE"),
 ]),
 "shadow": dict(top=(.35, .6, .9), bot=(.8, .85, .6), title="Benson races his own shadow #shorts", beats=[
  B("Benson versus his own shadow. Race to the flag. Go!", big="BENSON|VS SHADOW", expr="smug", scene="shadow", run=True),
  B("It's keeping up. Every. Single. Step.", expr="worried", scene="shadow", run=True),
  B("Faster! It's still there. This is cheating.", expr="shock", scene="shadow", run=True, stretch=True),
  B("Then I remembered a trick. Noon, in Hawaii.", expr="smug", scene="shadow", noon=True),
  B("Twice a year there, the sun sits straight overhead and shadows vanish. It's called Lahaina Noon.", expr="happy", scene="shadow", noon=True, vanish=True, badge="LAHAINA NOON"),
  B("No shadow, no opponent. Benson wins by default. Follow Benson.", expr="happy", scene="shadow", noon=True, gone=True, flag=True, badge="WINNER", bc=(.5, 1, .5)),
 ]),
 "bolt": dict(top=(.06, .06, .1), bot=(.12, .12, .2), title="Lightning never strikes the same place twice? #shorts", beats=[
  B("Lightning never strikes the same place twice. Let's check.", big="NEVER|TWICE?", expr="smug", scene="storm", hit=True),
  B("This is the Empire State Building in New York.", expr="neutral", scene="storm", badge="EMPIRE STATE"),
  B("It gets hit by lightning about twenty times a year.", expr="shock", scene="storm", hit=True, badge="~20 HITS A YEAR"),
  B("Lightning loves tall, pointy things. Same spot, over and over.", expr="neutral", scene="storm", hit=True),
  B("So the myth is busted. Good thing I'm floating right next to the top.", expr="smug", scene="storm", hit=True, badge="MYTH BUSTED", bc=(.5, 1, .5)),
  B("Note to self. Don't hang out by the tallest thing in a storm. Follow Benson.", expr="shock", scene="storm", hit=True, zap=True),
 ]),
})
