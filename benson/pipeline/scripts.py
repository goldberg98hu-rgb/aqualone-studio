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
