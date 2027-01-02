# Entries

*On 2 January 2027 all 30 entries were corrected in favour of the authors. Of 262 critical remarks 12 were false and 132 too strong, in two cases out of three because I had not told what the authors themselves say to it. The list with the reasons: `checks/advocate/`.*

## 1. Bumblebees: is the better sugar worth the heat?

**Asked how.** One bee at a time, four feeders. Two "good" ones always held 40% sugar water. The other
two held 10, 20, 30 or 40%, depending on the bee. First all were cool, then the good ones stood on a
plate at 55 °C. Colours told the bee which was which.

**What the bees did.** 41 bees. Most changed little when the heat came on. Where the cool feeders were just as sweet, the share of visits to the hot ones fell from 50 to 30%, and three bees made up most of that. Five in all gave up the hot feeders completely, from between 12 and 27 visits to none:

| sugar at the cool feeders | 10% | 20% | 30% | 40% |
|---|---|---|---|---|
| bees that gave up the hot feeders | 0 of 10 | 1 of 11 | 1 of 10 | 3 of 10 |

**What the authors say.** Bees avoid hot feeders less when the alternative is poorer. Because they went by
colour, that is decided in the brain, which is consistent with a capacity for pain, not proof of it.

**The dispute.** The authors left out nine bees that had not clearly learned which sugar was better. Read and Nityananda (2026) put them back and used a simpler model. The bees did go to the hot feeders less, but there was no sign that it mattered how good the other sugar was. In the 32 bees that were
left, the simpler model showed the opposite effect, and that hung on bee 40 alone. The authors answered
that the simpler model fits much worse and that theirs still shows the effect with all 41 bees. Without bee 40 their own effect stays too, they say. The P they had first printed (0.039) came from another version of their model. They corrected it in the journal in 2025, to 0.033. The critics have a deeper objection too: even a microbe weighs heat against sugar, with a few molecules. Weighing alone says nothing about pain. The authors agree, and say that this is why their bees had to go by learned colours, which a microbe can't. The critics grant that this part is not hard-wired.

**What I found.** I fitted both models with my own program, for all 41 bees.
- I come close to both sides' numbers, so the dispute is about the model. If heat affects every bee alike, there is no effect (P = 0.64). If
  each bee may react in her own way, there is one (P = 0.03), also without bee 40.
- The second model assumes that reactions to heat scatter smoothly. They do not: a bee gives up or she
  does not. In 256 simulated worlds where giving up had nothing to do with sugar, a result as strong
  as the real one came up in 6 of 100.
- Simply counting the bees that gave up leads to the same place: P = 0.055, or 0.04 if one only asks in the direction that the authors had predicted.
- With 10% sugar as the alternative every bee was at or near 100% before and after. If heat had
  bothered them a little, it could not have shown.
- The authors' printed numbers are right. With the approximation that is usual for such models I get them to the last digit, for the 32 bees they kept (log-likelihood -108.15) and for all 41. For the 32 bees the exact calculation doesn't settle on a value at all: the four bees that gave up pull it further and further. For all 41 both ways agree.

**How far I trust it.** The direction is plausible and the evidence is thin: it rests on five bees. A
second experiment by the same group points the same way (I have not checked it).

*Gibbons, Versace, Crump, Baran, Chittka, PNAS 2022, 10.1073/pnas.2205821119 (CC BY). Correction: 10.1073/pnas.2522767122 (2025). Reply: Animal
Behaviour 231, 2026, 123390 (CC BY). Critique: Read and Nityananda, Animal Behaviour 231, 2026, 123389;
I read it in full as the preprint, bioRxiv 2025.04.04.647054. Data: figshare 28500590.
Programs: `checks/bees.py`, `bees_null.py`, `bees_surface.py`, `bees_laplace.py`.*

## 2. Dairy cows: how hard will you push for a brush?

**Asked how.** Ten cows, one heavy gate. Behind it was a rotating brush, then fresh feed, then an empty
alley, then the brush again. Weights were added until no cow opened it.

**What the cows did.** Middle value of the weight at which they gave up: brush 23 kg, feed 27.5 kg, empty alley 7 kg, brush the second time 23 kg. By the text only three of the ten worked for the empty alley at all. With 23 kg on the pulley the gate takes a push of about 60 kg.

**What the authors say.** Cows work as hard for the brush as for fresh feed.

**What I found.**
- The paper compares the four rounds as if they were different cows. They were the same ten. Comparing
  each cow with herself fits that better and gives the same answer: none pushed less for the brush than for the
  empty alley, eight pushed more (P = 0.008, for this one comparison; the paper's P < 0.02 already allows for several).
- "As hard as for feed" is a weaker statement. On average the difference is 4 kg in favour of feed, but anything
  from about 11 kg for feed to 4 kg for the brush would fit ten cows.
- The yardstick is short. The feed was 30 seconds at the trough, once a day, after an hour and a half without any feed and about 15 hours without fresh feed. The brush was free to use. For both a cow had three days to try each weight, for the brush day and night, for the feed 15 minutes a day. The authors say openly that
  the two were not asked in the same way. They chose the hour of the fresh feed because they think that cows are hungriest then.
- Some cows may have stopped because they could not push harder, not because they did not want to. This is the authors' own
  warning: they saw cows go on trying after they had failed.

**How far I trust it.** That cows want the brush and not just the walk: well. That they want it as much as
food: about as much as half a minute at fresh feed, within the wide range above, and the numbers say no more than that.

*McConnachie, Smid, Thompson, Weary, Gaworski, von Keyserlingk, Biology Letters 14, 2018, 20180303 (CC BY).
Data: figshare 7000526. The table does not say whether its figure is the last weight opened or the first
one failed; the text fits the second. Program: `checks/cows.py`.*

## 3. Octopuses: where do you not want to be?

**Asked how.** A box with three chambers, two of them with different patterns on the walls. The octopus
showed which pattern it liked better. Then it got an injection into one arm and was shut in one chamber
for 20 minutes. Later it was free to choose again. A question without a word or a price: the animal
answers with where it spends its time.

**What the octopuses did.** After dilute acid, eight animals avoided the chamber they had liked (P = 0.003).
After salt water, seven showed no clear change (P = 0.19). Animals with acid in the arm that then got a local
anaesthetic came to prefer the chamber they were shut in while it worked, the one they had liked less before (P = 0.005). The anaesthetic without the acid made no difference that could be measured (P = 0.51). All animals with acid alone worked at the spot with the beak for the full 20 minutes. With the anaesthetic they stopped that, or hardly began.

**What the author says.** The octopus most likely does not just react to the injury. It feels bad for a while and remembers where.

**What I found.**
- The design is strong. The relief only matters to the animal that has something
  to be relieved of, and both main comparisons are between groups that were treated alike otherwise.
- The groups are small: eight with acid, seven in each of the other three. The author reports that the
  effect of the anaesthetic varied, perhaps because it did not always reach the whole sore spot.
- Figure 2 shows every animal as a dot. Read off roughly by eye, the three tests with acid or anaesthetic come out as printed.
  For salt water I get P = 0.43 where the paper prints 0.19. Both mean no clear change, so nothing hangs on it, and the dots were only read by eye.
- The paper says the data can be downloaded from osf.io/3fmuy. On
  21 December 2026 that address asked for a login. That may be no more than a setting, and I have not asked the author.
- The detailed methods are in a supplement that anybody with a browser can read, but the site does not let my programs in. So it may well say
  whether the person who measured the times knew which animal had had what. I don't know.
- I found no published criticism and no independent repeat, after one search.

**How far I trust it.** Good design, small numbers, one laboratory. I would like to see the data.

*Crook, iScience 24, 2021, 102229 (CC BY-NC-ND).*

## 4. Horses: blanket on, blanket off, or leave it?

**Asked how.** In words, nearly. 23 riding horses near Trondheim had learned three symbols on boards: "blanket
on", "blanket off", "no change". Two hours in the paddock, then the horse was let loose in front of two
boards, touched one with its muzzle, and got what the board said for at least another hour. A horse with a
blanket chose between "off" and "no change", a horse without one between "on" and "no change".

**What the horses did.** 124 tests with a blanket on, 231 without. Some single days:

| weather | wore one, kept it | wore none, asked for one |
|---|---|---|
| calm, dry, -15 and -14 °C | 8 of 10 | 12 of 12 |
| calm, dry, 20 and 23 °C | 0 of 8 | 0 of 14 |
| wind and rain, 5 and 10 °C | 8 of 8 | 13 of 17 |

Sun counted. On a cloudy day at -1 °C all four horses kept their blanket, on a sunny one at -5 °C four of six
had it taken off. Horses differed: one without a blanket asked for it in 88% of its tests, another in 22%.

**What the authors say.** Horses can tell us what they prefer. Few want a blanket above 10 °C, although many
owners use one then. A blanket does not seem to bother them as such.

**What I found.**
- The best thing in the design is described, but the paper does not say how strong it is. To say the same, "I want to be covered", a horse with a
  blanket touches "no change" and a horse without one touches "on". So a mere liking for one symbol in the cold does not explain it. (They were mostly different horses, though: only five were asked both ways.)
- In cloudy, dry, calm weather a covered horse is undecided at 6 °C, a bare one at -2 °C. I get both values
  again from the printed table. Between them lie 8 degrees in which horses leave things as they are. The authors point this out themselves. They think that a horse asks for a change only when it really feels hot or cold, and that the bare ones, which usually wore no blanket, were more used to the cold. It could also be plain reluctance to have things changed. At 0 °C the answer depends on which horse one asks, and how it is dressed.
- By the summary of the paper on the method, heat and cold were used in training "to help learning and to check level of understanding", and at certain stages a horse had to give 8 to 14 "correct responses" in a row. After that came what the authors call the free choice situation. If a treat still came
  only when a hot horse touched "off", it may have learned a rule and not told a wish. That summary does not say. A press article says
  that the treat came "after pointing to one of the signs", which leaves it open. The paper that would settle it is free to read, but its site refuses my
  programs.
- For the details of the procedure the second paper sends the reader to the first. So I do not know whether the person beside the horse took care not to give hints. The photo shows
  someone standing next to it, facing the boards, who knew the weather. Against hints speaks that horses
  disagreed on the same day, and that some gave answers nobody would expect, such as "off" at -15 °C.

**How far I trust it.** That the answers follow the weather and are not random: well. That they are wishes and not a
trained response to being hot or cold: likely, and one test with an ignorant helper would make it much surer.

*Mejdell, Jørgensen, Buvik, Torp, Bøe, Applied Animal Behaviour Science 2019, 10.1016/j.applanim.2019.02.001: read in
full as the accepted manuscript (NVA, CC BY-NC-ND). The method paper, Mejdell, Buvik, Jørgensen, Bøe, same journal 184,
2016, 66-73: abstract only. No data file found. One search found no critique and no independent repeat. Program:
`checks/horses.py`.*

## 5. Wild mice: would you run in a wheel if nobody had put you in a cage?

**Asked how.** Not at all, and that is the beauty of it. A running wheel stood in a green part of a town and in
the dunes, with a camera and a dish of food. Any animal up to the size of a rat could walk in and out.

**What the animals did.** They ran. The paper counts 1011 runs in 24 months in the town and 254 in 20 months in the
dunes, most of them by mice. Slugs came second, then rats and shrews, now and then a frog. Mice and
some of the others, not the slugs, got off and came back within minutes. One mouse run in five lasted more than a minute, the longest 18. When the
food was taken away, there were still 78 runs in over a year, 36 of them by mice so small that they
cannot have known the place with food.

**What the authors say.** Wheel running is not an illness of the cage. It can be a reward in itself.

**What I found.**
- The paper says nothing of telling single mice apart. So we know the number of runs, not the number of mice that chose to run. One keen
  mouse can supply many, and the statistics cannot show it.
- Food mattered more than the summary lets one think. The share of visits with a run went up by 42% without food. But far fewer animals came, as the text says, and the runs
  themselves went down from about 42 a month to about 5 (my division; the months without food had two winters among them). Both fit together easily: the mice that only came to
  eat no longer came.
- The abstract says that the runs were as long as those of caged mice. That holds for caged mice of 200 days, where about 80% of the runs end within a minute, as in the wild. Young caged mice run longer at a time, as the authors say under their figure (there it is about 23%).
  The wild runners were mostly young. Young wild mice have other things to do, or young caged mice do not.
- Mice made up 88% of the running, says the caption of a figure. The counts in the text give 76%, probably because snails and
  pushes from outside are still in them. The authors say that they took these out afterwards.
- The slugs are a useful warning: an animal in a turning wheel need not be "running for fun". For the mice the
  coming back is the real evidence, and for that the paper gives no count.

**How far I trust it.** That free mice step into a wheel and run, without being paid: completely, and one film would
be enough. How much they want to: this does not measure it.

*Meijer and Robbers, Proceedings of the Royal Society B 281, 2014, 20140210 (CC BY), read in full; the supplement with the films
not. No data file found. One search found no critique. The numbers above are arithmetic on the printed counts, and two shares read off figure 3.*

## 6. Broiler chicks: would you push a door to get away from droppings?

**Asked how.** Six pens, six or seven chicks in each, two rooms. At home lay used wood shavings with two weeks of droppings.
Behind a door was another room with fresh pine shavings, or fresh aspen, or shavings as soiled as at home, or soiled ones
treated against ammonia. Or it had the only feed. The door was open, or it cost a push of 10, 20 or 30% of what a middling chick in the pen weighed. The way back was free.

**What the chicks did.** Heaviest door pushed, on average: for feed 30%, for each of the four kinds of litter 22 or
23%. With the door open they spent half their time in each room, whatever lay there. With any weight on it they came much less often.

**What the authors say.** Chicks do not avoid soiled litter, so people have to look after it for them.

**What I found.**
- What I find the best result in the paper: chicks pushed for *soiled* litter just as hard as for
  fresh, and they were standing on soiled litter already. So much of the price was probably paid for something else: more
  room, a look at the other side, or a friend who had gone ahead. The authors name this as possible, in four places: more space, something to explore, distance from the others, or going where the others go. They also give another reading: old, crumbled litter may be better for a dust bath and worse to smell, and the two may cancel out. They had planned the soiled room as their "negative control", the one with nothing in it to want, and if the first reading is right, it did its work: it shows that a second room is worth a push by itself.
- Read that way, the test says: fresh litter added nothing that could be measured to the pull of a second room. My
  95% range for "fresh pine minus soiled" is about -3 to +6% of body weight (worked back from the printed t values, with the groups treated as independent).
- The yardstick is short here too. From the printed mean and error, between about 45 and 70% of the chicks must have pushed the
  heaviest door there was, for litter. For feed nearly all did. How much further they would have gone, nobody knows.
- The litter was not very bad: 29% water, just under the 30% at which feet begin to suffer. The authors say so
  themselves, and limit their result to "the experimental conditions provided". In the sentence that the birds "will not avoid soiled or potentially harmful litter" that limit has got lost.
- All chicks had grown up on soiled shavings and may have been used to them, as the authors add. They were asked in groups, so 39 birds are not 39 separate answers.

**How far I trust it.** That these chicks did not pay extra for clean shavings: well. That chickens do not mind
droppings: the test found no sign that these chicks minded them, and it can't speak for worse litter or for other birds.

*Monckton, van Staaveren, Harlander-Matauschek, Animals 10, 2020, 1039 (CC BY), read in full, without the figures. No data file; I
worked from the printed means. One search found no critique. It did find a later study in two commercial flocks (Holt and
others 2023, not read) where birds scratched more in fresh litter. The search engine's own summary gave a ranking of the four
litters as the result. That ranking is what the authors had predicted and did not find. Program: `checks/chicks.py`.*

## 7. Hungry hens: would you wade through water to a place where there has never been food?

**Asked how.** Mothers of meat chickens are kept on about a third of what they would eat. Sixty young hens got that ration, or two or
three times as much. Each stood alone on a platform. Across a water channel lay a second one with wood shavings to scratch in,
and never any food. There were eight tests. The channel grew from half a metre long and 8 mm deep to four metres, deeper than the hen's legs are long.

**What the hens did.** Number that crossed, of 20 in each group:

| test | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| normal ration | 18 | 17 | 16 | 13 | 13 | 13 | 12 | 12 |
| twice as much | 11 | 7 | 4 | 6 | 5 | 3 | 3 | 2 |
| three times | 9 | 3 | 7 | 5 | 3 | 4 | 3 | 1 |

Once across, the hungry ones spent about half their time scratching and pecking, the others 29% and 12%.

**What the authors say.** The hens are hungry, and they will work just for the chance to look for food.

**What I found.** The raw table is public, so I counted everything again.
- The numbers hold. Counting pens instead of hens, and going through all 2187 ways in which the short ration could have been given
  out, only 2 give a gap as large as the real one.
- "Highest price paid" hides two things: hens that never crossed, and hens that are simply livelier. Of the 40 better-fed hens 14 never crossed at all, not even 8 mm of
  water, though all had crossed a shorter stretch of deeper water in training. All 14 left the platform for the ramp in two or more of the tests, and five of them walked into the water and turned back.
  So for them even the lowest price was too high, or what lay behind it was worth very little. And hungry hens are livelier in general: the authors say so, and answer that these also scratched more and bore deeper water. In training every hen had crossed a short dry channel at the first try. A dry one as long as the wet one would show how much the liveliness explains.
- Of the hens that crossed the first time, 12 of 18 hungry ones still crossed the
  last time, and of the others only 2 of 20. That may be the price, or by then they had learned that there was never any food. The water rose from test to test, so the two can't be told apart, and the authors say that.
- Twelve of the 20 hungry hens paid the highest price there was. How far they would have gone is unknown.
- Three times the ration did no better than twice, on this measure, which surprised the authors. But those hens came more slowly and scratched less than the ones on twice the ration.
- **The same laboratory asked again.** In 2024 it published a run with the same kind of channel. Hens on the normal ration crossed in 12.5% of the
  tests, not 71% as here. A run from 2022 had 52 to 56%. The authors were surprised too. They suspect the feed, a mash that took longer to eat, and perhaps the longer training, in which the hens could learn that there was never any food. I think this
  matters more than any number in the table: how hard an animal will work depends on things that the test was not meant to measure. The authors propose to compare the two kinds of feed directly.

**How far I trust it.** That these hens were hungry and went looking: completely. The height of the price as a measure of how
hungry: not across experiments, only between groups inside one.

*Dixon, Brocklehurst, Sandilands, Bateson, Tolkamp, D'Eath, PLOS ONE 9, 2014, e102322 (open access), read in full; data: its file S1.
Dixon and others, Poultry Science 2024 (PMC11464247, CC BY-NC-ND): the parts on the channel test. The 2022 numbers are quoted there; I have not
read that paper. Program: `checks/breeders.py`.*

## 8. Calves with burnt horn buds: will you go back to the bottle after a fright?

**Asked how.** On most dairy farms the horn buds of calves are burnt away with a hot iron. 36 calves, one at a time, learned to find
a bottle with half a litre of milk in a pen. On the fourth day a loud noise went off the moment they reached it. Twelve calves had been burnt that morning, with the spot numbed, twelve three weeks before, twelve only handled in the same way with a cold iron. The question was how much fright the bottle is worth.

**What the calves did.** All jumped back about equally. 9 of the 12 untouched calves came back, 8 of the 12 burnt that morning (one had never
gone near), and all 12 of those with old wounds. The ones with old wounds were also back sooner, after 12 seconds on average against 63 and 85. Those that came back sucked for this share of the ten minutes: 13% untouched, 24% new wounds, 22% old wounds.

**What the authors say.** They had expected hurt calves to be more careful. The opposite came out: hurt calves accept more risk in order to
suck, possibly because sucking soothes pain. They call this an explanation after the fact.

**What I found.** The paper shows every calf as a dot, so I read the 36 values off the figure and tested them exactly.
- The old wounds hold up well. Counting every calf, also those that stayed away, they sucked twice as long as the untouched ones
  (P = 0.001).
- The new wounds hold up less well. The difference is clear only among the calves that came back (P = 0.007), and the authors say so where they report it, though no longer in their conclusion. With all calves counted it could be chance (P = 0.22, or 0.12 without the calf that never heard the noise).
  And which calves were compared, the calves settled themselves, by coming back.
- That calves burnt that morning sucked *more* than on the quiet day before comes from comparing shares of unequal times. The quiet
  day lasted 15 minutes, the noisy one 10. The printed shares give about 153 seconds before and 144 after. In the other two groups
  the seconds go down clearly. If the shares were worked out in some other way, the paper does not say so.
- The milk was gone within about a minute, the authors note. After that a calf sucked on an empty teat. So this was hardly about food. Calves with three-week-old burns stayed at an empty teat, perhaps for comfort, as the authors think. A painkiller would show whether that is so, and they say that too.
- Coming back at all is the choice that carried the risk, and there the groups do not differ reliably. The calves with old wounds were back sooner (P = 0.024 over the three groups; for the single pairs the paper gives only "P ≤ 0.080" and says "tended"), and the authors read that as accepting risk. For the longer sucking they name two reasons: a stronger wish to suck, or a greater readiness to take risks. The test can't separate the two, for the return either. Whether long sucking is "accepting risk" depends on whether the calf still expected the noise.
- **A support has gone.** The paper cites an earlier one by the same authors, in which calves three weeks after the burn did not avoid a patterned board
  that they had learned to connect with a numbing injection, while unburnt calves did. The authors took this as a sign that the burn still hurt. They retracted that paper in 2025: two calves had been coded the wrong way round, the
  statistics did not suit the data, and in the new analysis the claim that the pain goes on after three weeks "no longer stands". The paper here is not retracted, and Crossref shows
  no correction to it. But it cites the retracted one as evidence for lasting pain, and a reader today will not see that. Other supports remain: it cites more studies than this one, and its own measurement found the burns still tender when pressed after three weeks (P = 0.035).

**How far I trust it.** That calves suck longer three weeks after the burn: fairly well, in 24 calves. That they do it against pain:
possible, and the authors say no more than that either. That they take more risk: the quick return points that way, and no more.

*Adcock and Tucker, Scientific Reports 11, 2021 (10.1038/s41598-021-86313-z, CC BY), read in full except the supplement. The raw data are public on
Dryad (10.25338/B8XW63), but the site refuses programs, so my values come from Figure 2, good to about 0.002. One search found no
critique and no repeat. Retracted: 10.1038/s41598-020-60260-7, note 10.1038/s41598-025-88692-z. Program: `checks/calves.py`.*

## 9. Fruit flies on a carousel: would you ride if you could just walk past?

**Asked how.** 61 male fruit flies lived alone, one to a flat arena, with food and two small discs level with the floor, 4 cm across.
One disc turned for five minutes, then it stopped and the other one turned,
day and night. A camera followed the fly for days, and 48 hours of that count. Nothing pushed it onto a disc, and nothing was given for it.

**What the flies did.** Half of them spent less than two and a half of the 48 hours on the discs. Of that time the middle fly spent 55% on
whichever disc was turning. The 60 usable flies together show no preference: 35 above one half, 25 below (signed-rank test, P = 0.94).
- **But the flies are not alike.** 23 favour the turning disc and 15 avoid it, each beyond chance on its own (chance alone would give about 3 in all). What a fly did on the first
  day it did again on the second (rank correlation 0.82).
- The 23 stay 1.3 minutes at a time on a turning disc and 0.4 on a still one. When the disc stops under them, half leave within a
  minute. When it starts, 8% do.
- The 15 leave a starting disc within a minute three times out of four.

**What the authors say.** Some flies avoid the carousel, "others actively seek stimulation", and this meets all their criteria of "play-like behaviour". With one disc, flies spent more time on it when it turned than other flies did when it stood still. For the test with two discs
they took the 33 flies that had spent the most time on the turning discs, and showed that these stay until the disc stops more often than they stay on a still disc until it starts. They also report that single flies followed the turning from disc to disc, at another rate than they went between discs that stood still, and take this as a strong sign that the ride has a positive value for these flies. With one disc, they write, the flies that used it most came back the more often the longer they had stayed; those that avoided it rarely came back. They add that the set-up may be far from anything in a fly's natural life.

**What I found.** Choosing flies by their time on the turning disc and then asking whether they like it turning is choosing by the
answer. The authors say how they chose, and conclude from this test only that these flies did not find the turning unpleasant. I did it for all of them.
- Their result comes out again, for their 33 and, with the signal as it is, also for all 60. So the choice alone did not make it, though the 33 carry most of it. The other 27 show nothing clear. When I remove the flicker in the signal (below), it stays clear for their 33 on both discs, but for all 60 only on one of the two (P = 0.0002 and 0.08).
- **Do they go looking for it? That depends on what one counts.** By seeking the authors mean repeated, long visits, and those are there. I asked something narrower: does a fly head for the disc that turns? After a minute away from both discs, the next disc a fly steps on is the turning one in about a third of cases. In the
  23 that favour turning it is the same, and not one of them is above half. They come *near* both equally often (48% to the turning one), and then
  get on the still disc more easily. One number looks like seeking: when one of the 23 goes from disc to disc within a minute, it ends on the turning one in 57% of cases, in 21 of the 23 flies. But these flies leave a still disc more often, so more walks begin there. For each time that they leave,
  they go over to the other disc equally often whether it turns or not (35% and 33%).
- **Counted another way it looks as the authors say.** If only stays of ten seconds or more count, and the next one begins within a minute, the 23 settle on the other disc in 64% of cases when that one turns and in 7% when it stands still, and it is so in all 22 flies that could be counted. I read this as staying: when all visits count, the short ones too, the difference is gone, and leaving the short ones out picks the discs on which a fly stayed. The authors read such a following from disc to disc as seeking. Both readings fit. (Until 2 January 2027 this count stood only in my results, and here it said that I saw no clear sign.)
- So I find the liking in the staying. That is still a choice. A fly that cannot tell from a distance which disc turns can only try and
  then stay or go.
- Are those that stay just stuck? The authors could not rule out that they "felt trapped", but think it unlikely, because the flies kept coming back. Two more things speak against it. Other flies are off
  within seconds. And those that stay walk about, also inward, against the push of the turning, three times as often as on a
  still disc. But a floor that turns may itself make a fly walk.
- Two traps in the data. The authors' circle around a disc reaches 22 mm from its centre, but flies stop being carried round at 20.
  With their circle 55% becomes 49%. And the signal for "turning" flickers, eight times as often as expected while the fly is on that disc, which
  counts some stays as "until it stopped" that were not.

**How far I trust it.** That single flies differ, some staying on a turning floor for minutes and others leaving at once, and that they keep
to it: very well. That a fly chooses to stay: well. That flies *seek* the ride: in the authors' sense, long visits again and again, yes. That they head for it from a distance: I can't see it in the two discs, and perhaps from there a fly can't know which one turns. That
they enjoy it: nobody can say from this. The authors don't use the word; they speak of a positive value and of a rewarding component.

*Triphan, Ferreira and Huetteroth, Current Biology 35, 2025 (10.1016/j.cub.2025.01.025, CC BY). The journal's site refuses programs. I read the
preprint in full (10.1101/2023.08.03.551880) and only the abstract of the published paper, which may hold tests of this that I have not seen. Data:
Zenodo 10.5281/zenodo.14277333. I left out one fly, for which the food and one disc are exchanged in the file, and cut stretches in four others where
a disc failed to turn. One search found no critique and no repeat. Programs and the plan written beforehand: `checks/flies/`, `checks/flies-plan.md`.*

## 10. Pet parrots: would you ring to see another bird, and does it matter that it is really there?

**Asked how.** Nine pet parrots (two cockatiels, a grey, a small macaw and others), each in its own home. A bell and a tablet stood ready for up to three hours at a time.
When the bird rang the bell, its person came, asked "want to call a friend?" and held up photos of other birds. The bird touched one, and the person
placed a video call of at most five minutes, at most two in a session. Treats were given only in training, which was to be repeated for a bird that did not ring in two sessions. First came six sessions with live
birds, then six in which the same bell led to films of two cockatoos the bird had been introduced to.

**What the parrots did.** They placed 65 of 108 possible calls to live birds and 40 of 108 to films. Seven birds rang more often in the live phase, two
slightly less. One bird (P3) went from nine calls to none. Another (P6) used nearly every call in both.

**What the authors say.** The parrots called significantly more, and for longer, when the other bird was live. They name the limits themselves: live always came first,
only live birds could call back, and the people knew which phase it was.

**What I found.** The paper prints every session of every bird, so its main result can be worked out again.
- The test counts 108 sessions as if they were independent, but there are nine birds. With one number per bird the calls still differ (exact test, two-sided, P = 0.035),
  though with some single birds left out it is 0.07. For the time spent, P = 0.066. (Asked in one direction only, as the authors announce, it is 0.018 and 0.033.)
- **"For longer" is "more often" said again.** The 266 seconds against 166 that the newspapers repeated are per session, as the paper says, and a session without a call counts as zero. One call
  lasted 221 seconds with a live bird and 224 with a film, and many ran until the limit of five minutes. So the seconds don't show that a bird, once it was looking, cared which it was. Some of the people thought that theirs did, but they knew which phase it was.
- So the whole difference lies in ringing. Calls did not wear off during the six live sessions (12, 11, 9, 11, 7, 15). They dropped at the switch (5, then 8, 10, 6, 4, 7).
  That speaks against slow boredom, but several things changed at the switch: the birds on offer, being called by others, and what the person expected.
- **The bell always brings the person too**, with a question and full attention. No bird was ever offered a bell that brings only its person, or a call to an empty room. So we do not know
  how many of the 105 rings were for a bird at all.
- Slips in print: the changes for P3 and P5 in Table 2 are exchanged (they should be -75% and -8%). The "live phase" figures for P6 and P8 (23 of 24, 4 of 24)
  are both phases together.
- The text gives 561 minutes of live calls, the table adds up to 239. I think that is no slip: each live call joined two parrots, and a recording came in from both homes. For the films, with nobody at the other end, text and table nearly agree (142 and 149).

**How far I trust it.** That most of these parrots go on ringing for weeks with no treat: well. That they rang less after the switch: fairly well. That this is
because the other bird was no longer live: not shown, and the authors say themselves that they don't know what it was about the live calls. The fair test is easy to describe: live and film mixed in random order, the same birds in both, a
person who does not know which it is, and now and then a call to an empty perch.

*Hirskyj-Douglas, Cunha and Kleinberger, CHI 2024 (10.1145/3613904.3641938, CC BY-NC-ND, read in full in the Glasgow repository). The first study with 18
parrots is Kleinberger and others, CHI 2023 (10.1145/3544548.3581166, CC BY): I read all of its method and results and most of its discussion. There the birds that were called more also called more, and
14 of 18 reacted within two seconds when another bird appeared. Crossref lists no correction for either. Two searches found many news reports, no critique and no
repeat. Program: `checks/parrots.py`.*

## 11. Cats and dogs: would you work for food that lies next to you for free?

Two studies with almost the same setup, so I tell them together.

**Asked how.** At home, with the animal's usual dry food, weighed. Half lay open on a tray. The other half was in something of the same size that takes work: for 17 cats
a puzzle from which food has to be scooped with a paw, for 38 dogs a "snuffle mat" of fleece strips. Ten meals each, sides changed about (except for four of the dogs).
Before that, all had practised with a growing share of the food in the puzzle or the mat. Three cats and two dogs that would not eat from both were left out.

**What the cats did.** They took the first bite from the puzzle in 10 of 164 meals. All 17 began at the tray more often than not, 13 of them beyond chance on their own.
In 39 of 166 meals the puzzle was the first thing they touched or sniffed, so they knew it was there.

**What the dogs did.** They went to the mat first in 99 of 375 meals. 14 dogs prefer the tray beyond chance, none the mat.

**What the authors say.** Cats "prefer freely available food". Four of the cats did work for food and five did so weakly. They note that those four ate most of what they were given. Dogs have no preference for working, but are willing: 30 of 38 went to the mat first at least once, and all 38 visited it while there was
still food in the tray.

**What I found.** Both papers publish every meal, so I could ask when the animals worked.
- **Cats work when the tray is empty.** In the 104 meals in which the tray was emptied, they ate from the puzzle in 79. In the 66 in which it was not, in 12. The authors say the same of the cats as a whole: those that ate more from the puzzle ate more altogether, which points to hunger.
- Three of the four cats that "work" emptied the tray in every meal. The score that they were sorted by is the share of food that came from the puzzle, and a cat that empties the tray can never score above one half. So it
  measures appetite as much as liking. (For the first bites and the time, which the authors print too, there is no such limit.) The fourth cat, Jorge, really did work with free food before him: four of his ten first bites were at the puzzle, and once he finished it while 6 of 9 g still lay on the tray.
- **Dogs work before the tray is empty.** I doubted this. The paper counts a visit to the mat if a visit to the tray follows, and the first dog in the file went back to
  its tray for under three seconds, which looked like a glance at an empty one. So I wrote down a test beforehand and lost: of 319 such visits in meals with an emptied tray, only 91 began when
  the tray was as good as finished (90% of its time). In more than half of the meals, the dogs started on the mat, or left a tray with food in it. These visits are no glances: half last over a minute.
  Every dog that emptied its tray at least once did this in some meal.
- The dogs' paper calls 8 of 10 first choices a significant preference. It is not (P = 0.11). It takes 9 of 10. So the one dog said to prefer the mat drops out.
- One cat's tray is entered as 14 g, and the cat ate exactly 7 g from it in all ten meals. I read it as 7 g. With 14 g the numbers are 70 of 94 and 21 of 76. Nothing in the paper hangs on it, and perhaps it is mended in the later table that I couldn't get.

**How far I trust it.** That these cats take free food first: very well. That cats dislike the work: not shown, they do it for a second helping. That dogs mix the two: well, though "food left"
is judged from time at the tray, not from the food itself. That cats and dogs differ in this: only as a guess. Scooping with a paw is not sniffing through fleece, and the cats' data do not say in
which order they ate after the first bite.

*Delgado, Han and Bain, Animal Cognition 25, 2022 (10.1007/s10071-021-01530-3, CC BY). It has a published correction, which only mends an author's name. Rothkoff, Feng
and Byosiere, Scientific Reports 14, 2024 (10.1038/s41598-024-51663-x, CC BY). Both read in full. The dogs' visits can also be counted by the authors' own marks in their supplement. Then there are 0.98 per meal, as printed, and 71 of 285 visits begin when the tray is as good as finished; my rule for very short visits was another one and gave 91 of 319. The answer is the same. A later "corrected" table for the cats at Dryad (10.25338/B8GG92) could not be fetched by a program, and I have not seen it. One search found no critique. Program: `checks/freeloaders.py`, plan written
beforehand: `checks/freeloaders-plan.md`.*

## 12. Injured honeybees: would you take the feeder with the painkiller?

**Asked how.** Foragers were cooled until they lay still. In one experiment an aluminium strip was crimped round a hind leg, a pinch that does not stop. In another the end of a
middle leg was cut off. Sound bees were only cooled. Five bees of one kind then lived in a cage for four days with two feeders, blue and yellow: sugar water, and
sugar water with morphine. If an injury hurts and morphine helps, injured bees should drink a larger share from the morphine feeder.

**What the bees did.** All of them drank about 30% from the morphine feeder and 70% from the other. The pinch made no measurable difference. Bees with a cut leg drank 15% more in all, and
their morphine share was 32% against 30%, no clear difference (P = 0.18).

**What the authors say.** No evidence that bees take morphine against pain. The pinch "is unlikely to be experienced as painful". The cut bees presumably need more energy to deal with the wound. More experiments are needed.

**What I found.** The numbers hold: I get every printed P for injured against sound bees from the W values, and the counts of dead bees fit.
- **How large an effect could they have missed?** Take one injured and one sound cage at random. After a cut, the injured cage has the higher morphine share in 58 of 100 such pairs, and
  the data allow anything from 47 to 68. So a strong preference is ruled out, a modest one is not.
- **They did not test whether the drug, drunk and not injected, relieves anything.** Injected morphine does make honeybees defend themselves less against something that hurts or harms, the more so the higher the dose, and an antidote undoes it. The authors build on that. Critics (Crump and others 2023) say that insects have no opioid receptors at all. The authors had thought of this and name other places where it might act. Still, "the bees did not want it" and "it did nothing for them" look the same.
- Sound bees took almost a third of their drink from it as well. So an injured bee that drinks like the others is already dosed, and may need no more.
- Relief would come some time after drinking, with both feeders always there. The same critique says that even an animal with such receptors might not link the later effect to the right feeder. The authors saw the difficulty and gave the feeders two colours. The bees did tell the two apart, but that is not yet linking a later relief to one of them.
- **Another answer stands in the text and not in the abstract.** 33 of the 245 pinched bees lost their clip, sometimes with a piece of leg (some clips had caught on the edge of a dish, and the bee pulled), and five more cages in which more than two came off were left out. Some may have been loose. But some bees pushed at the clip with another foot.
  In trials with clamping tweezers, bees often tore off the pinched leg. That does not show pain, a reflex can do it. The authors think that the clip may have pressed too weakly, or that the cooling had dulled the leg. Most bees, they say, behaved as if nothing was there. Even so, for some it was something to get rid of.

**How far I trust it.** That injured bees do not go for this feeder in a big way: well. That this says something about pain in bees: hardly. The question was a good one, but the bees could
only have answered yes. A "no" here has too many possible reasons.

*Groening, Venini and Srinivasan, Scientific Reports 7, 45825, 2017 (10.1038/srep45825, CC BY), read in full with its supplement. The values per cage are not published. Critique: Crump, Gibbons,
Barrett, Birch and Chittka, PLOS Biology 21, 2023 (10.1371/journal.pbio.3002138, open), of which I read the passage on this study. Crossref lists no correction for either. I found no repeat. Program: `checks/morphine.py`.*

## 13. Bumblebees and wooden balls: would you roll one if it got you nothing?

**Asked how.** A nest box opened into a small arena. A clear path led to a room with as much sugar water and pollen as a bee could want. Left of the path lay nine wooden balls stuck to the
floor, right of it nine that could roll. Three hours a day, 18 days, 45 bees with number tags. Balls gave nothing and stood in nobody's way.
In another experiment the way to the food led through a chamber, blue half of the time and yellow the other half. In one of the colours loose balls lay about, for 21 bees in the blue, for 21 in the yellow.
After two days each bee could choose between the two chambers, now without balls.

**What the bees did.** They rolled balls 910 times, some bees once, one 117 times. They climbed on a ball, held it with their legs and turned it, for half a second or for half a minute, in no particular
direction. Bees of three to seven days did it most. After its first roll a bee went in among the loose balls more often than among the fixed ones, 1467 times against 952.
In the choice of colour, 18 of 21 went to yellow when the balls had been in the yellow chamber, and 11 of 21 when they had been in the blue one.

**What the authors say.** This meets the five usual criteria for play, and, as in young mammals, it rises and falls with age. Rolling is rewarding in itself.

**What I found.**
- The counts in the figure fit the printed statistics exactly. 28 of 42 bees chose the colour of the balls (67%). The paper has P = 0.026 from its model. Other tests give between 0.02 and 0.04, and one bee deciding otherwise would have made that 0.04 to 0.10: a real sign, from few bees.
- **The chamber test asks about balls, not about rolling.** One chamber had things in it, the other was bare. Bees that like a place with something in it would answer the same. Fixed balls in the second
  chamber would have settled it. The authors answer this with their first experiment: there balls lay on both sides, and the bees went more often to the ones that roll. That is an answer, with the weak points below. How many balls each bee rolled was written down. Whether the keen rollers were the ones that chose the colour, the paper does not say.
- **That they had no clear preference before the first roll and one after it does not show that the first roll changed anything.** Before, 54% of the entries were to the loose balls, after, 61%. The first number rests on
  217 entries, the second on 2419. The two were not compared with each other.
- Four entries in ten still went to the balls that cannot move. So going in among the balls is not the same as wanting to roll one.
- As described, the loose balls were always on the right and the fixed ones always on the left. The food changed sides daily, the balls did not.
- All 45 bees rolled. In the second experiment 11 of 13 young bees did, and 14 of 33 older ones. Perhaps with 18 days everybody tries once. (The tags in the figure run up to 98, so I had wondered whether bees that never rolled were left out. But the paper says that 45 were tagged.)

**How far I trust it.** That well-fed bees do this again and again without being paid: completely, there are films. That they do it because it feels good: possible. Three things speak for it: they come back to it unpaid, they go more often to loose balls than to fixed ones, and they chose the colour where the balls had been. Each can be read in another way, and the "explicitly show" of the abstract is more than they carry. I like the question very much. It asks nothing of the bee, and offers it something no bee needs.

*Galpayage Dona, Solvi, Kowalewska, Mäkelä, MaBouDi and Chittka, Animal Behaviour 194, 2022 (10.1016/j.anbehav.2022.08.013), read in full in the copy on the laboratory's own page; the films not. Data "on request", not
asked for. Crossref lists no correction. In the list of 146 later works that cite it I saw no repeat of the experiment, going by the titles. Program: `checks/ballrolling.py`.*

## 14. A pet gecko: would you walk half a kilometre to nowhere?

**Asked how.** One leopard gecko, a female of twelve, which is old, living alone in a box of 45 by 45 cm. Her owner put in a hamster's wheel, with a counter on it and a camera for the night, and
changed nothing else. The owner is also the author, and says plainly that it is one animal.

**What the gecko did.** The first night the counter showed 560 m in the wheel, the second 503, then about 45. (It counts perhaps 7% too much, says the author, because the wheel rocks.) She used it on 14 of 21 nights, at a walk, never at a run, with rests in the wheel. On seven nights
nothing: the three nights right after a full meal, and the four in which she shed her skin. Outside the wheel she was hardly ever under way.

**What the author says.** All five criteria for play are met. "It is safe to conclude that the leopard gecko played."

**What I found.** The paper prints the metres of every night.
- **In the last week the distance grew with the days since the meal:** 41, 74, 147, 258, 383, then 311 m, then she was fed, and 0. (That week was counted, not filmed.) If I add the week before, the rise is weaker, and the first days run the other way,
  because the wheel was new. I noticed this in the numbers, I had not predicted it, so it is a hint and no more. But a hungry lizard that walks further each night may be looking for food. Then the wheel
  measures hunger, as it does in part for rats, and not play. The paper counts her as well fed: she got as much as she wanted once a week, as before, and she was 2.6 g heavier at the end than at the start. Its own explanation for the still nights is digestion and shedding, and a slow return after both would give the same rising numbers. So hunger is one reading of that week, not the only one.
  *The test would be easy: feed on irregular days and see whether the metres follow.*
- **It was the only place where one could walk far.** That she chose the wheel over the rest of the box says little when the rest is 45 cm long. The author says so too: among the limits of the study stands that the size of the box could affect how much she used the wheel. That she wanted to walk is the finding.
- The 16% of the day in the abstract holds for the eight days on which she came out. Over all fourteen it is 9%.
- A small misprint: for r = 0.53 with 14 days P is 0.051, not 0.51.

**How far I trust it.** That this gecko walked a great deal when she could, and stopped when she was full or shedding: completely. That it was play: open. That geckos want wheels: one animal cannot say, and this paper does not
claim it. What I take from it is the size of the number. Half a kilometre in one night, in an old animal that had spent twelve years in a box. Her owner cannot have known, because there had been nowhere to do it.

*DiGirolamo, WikiJournal of Science 7(1), 5, 2024 (10.15347/wjs/2024.005, free licence), read in full; the public reviews not. Compare entry 5: according to this paper no reptile used the wild mice's wheel. Program: `checks/gecko.py`.*

## 15. Shore crabs: would you go into the dark if it gave you a shock?

Two studies from the same laboratory in Belfast. They were done to ask whether crabs feel pain.

**Asked how.** A crab on a wet floor under a lamp, with a dark shelter at one end. By day these crabs hide from light. In the first study (60 crabs, 20 rounds of two minutes) the lamp was dim or
bright, and going into the shelter brought one electric shock through the hind legs: none, 6 or 12 volts. In the second (76 crabs, ten rounds, always bright, and 28 more crabs that never got a shock) every other round had a shelter with a shock on entry
and again every five seconds, until the crab came out or two minutes were over. There a crab had ten minutes to make up its mind.

**What the crabs did.**
- First study. Entries in five rounds, averaged over the whole experiment:

| | no shock | 6 volts | 12 volts |
|---|---|---|---|
| dim lamp | 2.0 | 1.6 | 1.6 |
| bright lamp | 4.6 | 3.0 | 2.0 |

- Second study. They went into the shelter with shocks as readily as into the other, in 94% of the rounds and still in 91% at the end. But then they came out again into the bright light: 47% in the first round,
  72% in the fifth, and faster. A shelter without shocks was entered 606 times, and nobody ever left it before the time was up.
- 21 of the 80 crabs in the second study cast off a leg in the shelter with shocks, always one that was being shocked. One more lost a leg while it was handled, and four that lost a second one were left out.

**What the authors say.** First study: crabs trade the avoidance of light against the shock, and a reflex cannot do that. This is consistent with pain. Second: they did not learn which shelter was the bad one, but found another way to
get fewer shocks. "Only partially consistent" with pain.

**What I found.**
- **More or less than what?** The abstract says that the crabs used the shelter less and less, and that this went further "if the shock level was high and the light intensity low". Compared with how they began, that is so: in the first round nearly all went in (27 of 30 under the dim lamp, 30 of 30 under the bright one), and later fewer did, above all with 12 volts and above all under the dim lamp.
  Compared with the crabs that got no shock it looks different: in dim light 12 volts took away 18% of the entries, in bright light 55% (from the unrounded bars). The paper has this comparison too, in its results: under the dim lamp the crabs went in seldom whatever the shock, under the bright one the shock made a marked difference. Both are true at once, and the authors say both.
  *(Until 2 January 2027 this place said in bold that the table contradicts the abstract. That was wrong, and the fault was mine: I had looked only at the second comparison, and had not told that the authors give it themselves. Other readers saw it. I am sorry.)*
- Does the second comparison spoil the trade? If the dark is worth more under a bright lamp, a crab should put up with *more* for it, so the shock should count for *less* there. In these numbers it counts for more. But with so few entries left under the dim lamp I would not build on that. Over all twenty rounds the paper finds that the shock does more under the bright lamp (printed P < 0.05; from its test value I get 0.003). In the last five the two shares are 55% and 64%, and there
  it finds no clear difference (P = 0.125). (My reading of the figures is good: from the bars of the last five rounds I get 16.0, 11.1 and 2.14 for the three test values, printed 16.16, 11.18 and 2.16.)
- What does hold: bright light drives crabs in and shock keeps them out, and both count at once. At 6 volts crabs went in about twice as often under the bright lamp as under the dim one. At 12 volts the lamp hardly mattered any more.
- **Two minutes may be too short for a no.** Before the first shock 57 of 60 went in within that time. In the second study, with ten minutes (and set down facing the observer, not the shelter), the crabs took 50 to 115 seconds on average to go in, and nearly all went. The authors of the first write themselves that the shocked crabs hesitated, and a crab that needs 130 seconds counts there as one that stayed out. So some
  of the "refusing" may be hesitating, and the two studies, one with crabs that stay out and one with crabs that nearly always go in, need not contradict each other.
- In the first study a crab that cast off a leg was replaced by a new one, and how many were is not said. Perhaps those were the ones that minded most.
- Three slips: the three-way interaction has P = 0.065, not 0.651. For 4 of 30 against 2 of 30 the exact test they name gives P = 0.67, and the printed 0.39 is what a chi-squared test gives. In the second study 21 of 89 crabs should be 21 of 80, also in the test (P = 0.0015, not 0.0033); elsewhere the paper has it right, and the right number makes its result stronger. None of this changes a conclusion.

**How far I trust it.** That the shock is something the crabs want to stop: very well. 606 times nobody left the dark without a reason, and with shocks up to three in four walked out into the light. For me this is the cleanest answer in the two
papers. That crabs *weigh* light against shock: yes in the authors' sense, for the same shock kept them out less or more according to the lamp. Which way that runs is odd for a simple price, and few entries were left under the dim lamp. *(Until 2 January 2027 this said "two pushes that add up, not yet a balance". The paper's own test says otherwise, and I had not mentioned it.)* That it is pain: no test here can say, and the authors say so too.

The first study was done in 2008 and published in 2024. In the meantime British law has recognised that these animals are sentient. The authors now suggest that others take this into account when they plan new studies, without waiting for the law. I was glad to read this, and uneasy about how the answer was got. They write that they kept the groups small and the shock as low as they could, and that the crabs were put back into the lough.

*Barr and Elwood, Animals 14, 770, 2024 (10.3390/ani14050770, CC BY). Magee and Elwood, Biology Open 5, 2016 (10.1242/bio.019216, CC BY). Both read in full. Data of both "on request". An earlier experiment with both shelters at once (Magee and Elwood 2013, 10.1242/jeb.072041) found that crabs do learn to avoid the bad one; I could not open it and know it from the later paper. Brown and Birch 2025 (10.1098/rstb.2024.0309) ask in general when such trade-offs
say something about feeling. Crossref lists no correction. Program: `checks/crabs.py`.*

## 16. Goats and a photograph: do you go to the smiling face?

**Asked how.** Twenty goats in an English sanctuary. A person with a piece of pasta stood at the far end of a pen, three times. The fourth time the person was gone, and two big black-and-white photographs hung there, a good metre apart: the same
stranger, smiling and angry. Thirty seconds. Four such visits per goat, two weeks apart, with a woman or a man, the smile twice on the right and twice on the left.

**What the goats did.** First look or touch, in the 65 visits in which there was one:

| the smile hangs | to the smile | to the angry face |
|---|---|---|
| on the right | 27 | 6 |
| on the left | 14 | 18 |

Both pictures together held a goat for 1.7 seconds in the middle case.

**What the authors say.** Goats tell the faces apart and prefer the happy one. They prefer it only when it hangs on the right, which may have to do with the halves of the brain. They add that it could also be avoiding the angry face.

**What I found.** I wrote down the tests before I opened the data (`checks/goats-plan.md`).
- The table comes out of their file exactly. Smile first in 41 of 65 visits. If each goat keeps the sides she chose and the smile is dealt out anew, that has P = 0.03 (the paper has 0.01). Staying longer: P = 0.17 (the paper has 0.053 and says "tended"). Going more often: P = 0.26 (the paper has 0.23 and says no).
- **The right side pulled harder than the smile:** 45 of 65. The authors report this liking for the right themselves (P = 0.002). What their discussion doesn't say is that it may be all there is to explain. Whoever likes the right side, and a little less the smile, produces this table: both wishes agree when the smile is on the right and cancel when it is on the left. The brain halves are not
  needed for it. They are not ruled out either, but nothing in the paper separates the two.
- Goat by goat: 10 went more often to the smile first, 4 to the angry face, 6 were even (P = 0.18). That is a coarse test: with so few visits per goat it would miss a leaning of this size about two times in three. On their first visit, when the pictures were new, it was 10 of 20.
- "Smiling" means two photographs, one of a woman and one of a man. The smiles show whatever those two show, teeth for example. More goats would not help here, more faces would.
- Ten of the 35 goats were left out because they did not look at the pictures on the first visit (five more had not come to the person in training). That is reasonable for the question "which one", and it is an answer to another one: do pictures of people matter to a goat? The authors take it so too: "a lack of interest to interact with the images".
- The paper counts 13 visits without a look, the file has 15.

**How far I trust it.** That these goats had a slight leaning to the smiling pictures: more likely than not. That goats prefer happy people, as the newspapers had it: not shown. A photograph is not a person, and the goats had come for the pasta.

*Nawroth, Albuquerque, Savalli, Single, McElligott, R Soc Open Sci 5, 2018, 180491, 10.1098/rsos.180491 (CC BY). Data: figshare 6951686 (CC BY). Program: `checks/goats.py`. I found no reply and no repetition in one search.*

## 17. Rats: a minute of company, or the drug?

The same question, asked in three laboratories. The answer turned round when the drug changed.

**Asked how.** A rat learns two levers. One brings a drug, the other opens a door for up to a minute, with another rat behind it. Then both levers come together, and it can have only one. In the 2018 study (Baltimore) that was fifteen times in two hours, and the drug was
methamphetamine or heroin into a vein, after weeks of taking it for hours a day. In 2022 two groups asked the same with alcohol to drink.

**What the rats did.**
- *Methamphetamine or heroin:* nearly always company. Also the rats that counted as addicted, also at higher doses, also after a month without. Only two things brought the drug back, and not in every rat: when the door opened late (up to two minutes after the press), and when
  pressing for company brought an electric shock half of the time.
- *Alcohol:* the other way round. Of 32 rats 28 took mostly alcohol, 2 mostly company, 2 were even. Rats that lived alone became undecided only when alcohol cost 14 times as many presses as company. Males that lived in a group stayed with alcohol even at 16 times, though they pressed less and less. Females in a group had gone over to company by then. The second laboratory, with another strain, also finds alcohol ahead.

**What the authors say.** 2018: company protects against addiction, even in addicted rats. 2022: this may not carry over to alcohol, and why is unclear.

**What I found.** The rat-by-rat data are not online. The authors of 2018 give them on request, and I have not asked, so I could only read closely and compare.
- **Who was asked.** In 2018 every rat lived alone, from a week before the experiment to its end. The door offered a minute of the one thing the cage did not have. The paper can answer part of this: some rats had their partner in the cage
  for up to six days before the test, and still took company. (For food it was different: rats that had just had plenty of it chose the drug more often.)
- The alcohol study tested the cage directly. At equal price it did not matter: rats living alone worked harder for company, and still took the alcohol. Only when alcohol got dear did they turn to company sooner.
- 28 to 2 is no accident (P below one in a million). But the comparison between the drugs is one *between* laboratories, and the authors of both alcohol studies look for the reason themselves. Both name the vein and the mouth. The first laboratory adds the strain of rat and the length of the training for company, and doubts that the mouth explains it: of their many earlier rats most left alcohol for sweet water. The second adds four weeks of alcohol at home before the training, and thinks that living alone may have made alcohol more attractive (though the rats of 2018 lived alone too). In one search I found no study that gave the same rats all of it.
- The first alcohol rats did not prefer alcohol from the start, as the authors note. In the first session they chose alcohol 55% of the time and in the sixth 80%. The first answer was "either". In the later groups it was about 96%.
- A drug works on after the choice, so fifteen choices are not fifteen separate answers. The authors don't count them so, their tests go by the rat. And one group tried it out: rats that had drunk alcohol just before the choices chose it less often.

**How far I trust it.** That rats give up methamphetamine and heroin for a minute with another rat, in a cage like this: well shown, several experiments in one paper. As a law for all drugs it does not hold, the alcohol rats say otherwise. The authors of 2018 had tried a stimulant and an opioid and say so; their title says more ("Volitional social interaction prevents drug addiction in rat models"). What I take from it is smaller:
what somebody chooses depends on what else is there. In the older experiments, the authors of 2018 write, rats that pressed levers for drugs mostly had nothing else to choose.

**What it cost.** 357 rats in the first study alone. 25 fell ill, and some had shocks for wanting company. I do not know how to set that against what was learned, and I did not want to leave it out.

*Venniro, Zhang, Caprioli and others, Nature Neuroscience 21, 2018, 10.1038/s41593-018-0246-6; read as the authors' version, PMC7386559. Augier and others, "Wistar rats choose alcohol over social interaction in a discrete-choice model", Neuropsychopharmacology 2022, 10.1038/s41386-022-01526-8
(PMC10209174, CC BY), read in full without its supplement. Marchant and others, "Rats choose alcohol over social reward in an operant choice procedure", Neuropsychopharmacology 2022, 10.1038/s41386-022-01447-6, free to read at PMC9938232 (until 2 January 2027 it said here that it was closed; that was wrong): I know its summary, and its discussion in parts.*

## 18. Zebrafish after a fright: do you want it warmer?

A frightened person or rabbit runs a slight temperature. A zebrafish cannot make heat, but it can swim to where it is warm. Whether it does has been taken as a hint on whether it feels something.

**Asked how.** A long tank with six chambers in a row, 18 to 35 °C, joined by small holes. Twelve fish at a time, a night to settle in. In the morning three groups were caught and kept in a small net under water for a quarter of an hour, three groups were left in peace. Then,
for eight hours, cameras showed every half hour how many fish were in which chamber (Barcelona 2015).

**What the fish did.** By the paper's own model the calm fish were in water of 27.3 °C on average, the caught ones in 29.0. The caught ones were in the two hottest chambers 32% of the time, the calm ones 23%.

**What the authors say.** Zebrafish have "emotional fever", with 2 to 4 °C more. So the lack of it can no longer be used as an argument that fish are not conscious.

**The dispute.** Twelve researchers answered (2017): too few fish moved, and they may simply have left the place where they had been netted. The authors replied that their statistics were right. In 2018 St Andrews repeated it with 16 groups, eight of them in a tank with a warm and a cold end, and then with 20 small groups and only a warm, a middle and a cool part. No fever. In the second experiment the caught fish went to the warm side *less*, for about 45 minutes.

**What I found.**
- **With the test they used, three groups against three cannot give a clear answer.** The reply says that one number per group went into it. Then the smallest P there can be, with every caught group warmer than every calm one, is 0.10 if one asks in both directions, and 0.05 if one asks only whether they got warmer. The paper has "p < 0.05" and doesn't say which. The usual
  approximation, which is not made for so few, gives 0.0495 in just this case. I think that is where it comes from. So this is the strongest result that the test can give with three against three, and it lies on the border. (The paper's main model has small P values of its own, and it does take the groups into account. I can't judge how well it allows for there being only six.)
- I worked out the model from the printed table. The difference is 1.7 to 1.8 °C, at the lower edge of the "about 2-4" that the authors give as an estimate. Whether they mean all fish or only those that moved, they don't say. About half to two thirds of it come from the *coldest* chamber: the calm fish were there 7 to 11% of the time, the caught ones almost never. (The higher numbers are from the printed table, the lower ones from the critics' reading of a second figure.) Without that chamber 0.6 to 0.8 °C are left. "Seeks
  warmth" fits, and so does "makes no trips into the cold after a fright".
- The repetition is no clean "no" either, and its authors say "may not". Its first experiment compared netted fish in a tank with a warm end with netted fish in one without, which the first study had not done. What it lacks is calm fish over the same hours, and most fish stayed where they were let go. In the second, the sums show that each count every five minutes was treated as a separate
  observation, 310 against 310. There were ten groups against ten. How sure "less warm" is, I cannot say. The data are published, but the journal's site lets no programs in.
- A small slip: the tank held 180 litres, not 180 cubic metres.

**How far I trust it.** Whether a fright makes zebrafish seek warmth is open, and I lean towards "not much". For the big question it matters less than both sides write. What the authors claim is above all that they remove an argument *against*. If the fever is not there, that argument
is back, but it was never a strong one: that a fish does not warm itself after a fright does not say that it was not frightened.

*Rey, Huntingford, Boltaña, Vargas, Knowles, Mackenzie, Proc R Soc B 282, 2015, 20152266, 10.1098/rspb.2015.2266 (CC BY). Comment: Key and others 2017, 10.1098/rspb.2016.0681 (CC BY). Reply: Rey and others 2017, 20162124, read on PubMed Central (PMC5310034). Repetition: Jones, Mendo, Broell, Webster,
J Exp Biol 222, 2019, 10.1242/jeb.192971, read as the authors' version from the St Andrews repository. Program: `checks/zebrafish.py`.*

## 19. Pigs and gas: would you put your head in for an apple?

High carbon dioxide is one of the two usual ways to make pigs unconscious before slaughter. Pigs cannot be asked about it there. Bristol asked in 1995, with apples.

**Asked how.** Sixteen pigs learned for two weeks to push open the flap of a box and eat chopped apple inside, for three minutes. Then the box held another gas on some days, and plain air on the days between: argon (which takes away the oxygen and smells of
nothing), 30% carbon dioxide, or 90%. The pig stood free and could leave at any moment. Later the 90% once more, after 16 to 24 hours without food.

**What the pigs did.**
- *Air:* they ate, 165 to 180 of the 180 seconds.
- *Argon:* they ate until they swayed or fell down. That happened to nine of the sixteen. They got up and went straight back to the apples. The next day none of them hesitated.
- *30%:* mixed. Most pulled the head out when they began to pant, and most of those went back.
- *90%:* nearly all pulled out within a few seconds, the middle pig after two or three. One ate on for the whole three minutes, panting. The authors count 14 of 16 as avoiding it. On the day after, with nothing but air in the box, six of the sixteen hesitated, and one had to be pushed. When the 90% came again after a day without food, all ten of the second group pulled out at once. One did not try again, and four walked away and had to be brought back.

**What the authors say.** Pigs avoid 90% carbon dioxide even when hungry. They do not avoid argon. For their sake, taking away the oxygen would be the better way.

**What I found.**
- **This is one of the best questions in the collection.** Argon makes a pig faint as well. So what they run from is not fainting and not the box: it is this gas. The day after tells what they remember, and it speaks the same language: after argon nobody hesitated, after carbon dioxide six did
  (same pigs, P = 0.03).
- The price was real food and the way out was open. A pig that did not mind had only to go on eating.
- The gas leaked while they ate, and the authors say so: 90% had sunk to as little as 15% within a minute, and with argon the oxygen came back from 2% to 18%. Their title, too, speaks only of the "initial inhalation". The second group still had its head in the box for 120 of 180 seconds in the middle, but the later part of it was in much thinner gas. The first seconds are the answer, not the sum, for both gases.
- Argon always came first and carbon dioxide later, so the order cannot be told apart from the gas. The air days between make it hard to believe that this explains it.
- I worked the paper's tests out again from its tables, and in both groups they come out nearly as printed. *(Until 2 January 2027 it said here that in the second group about eight pig-days were missing. That was wrong. The paper's test covers the first nine days, as its 8 degrees of freedom say, and then all ten pigs are there on every day. I had counted in the tenth day, which stands in the table and not in the test. I am sorry.)*
- **Later studies in a real lift are less clear, and the authors of the one from 2010 say why.** In Girona (2010) 21 pigs became slower to enter once there was gas in the pit, argon included. But the same pigs met three gases in the same lift, in turn, and after three rounds they were slower whatever the gas, perhaps because they had been knocked about in the cradle while they lost consciousness. They were slower with 30% carbon dioxide than with argon, perhaps, the authors write, because they noticed it already at the gate. They tried to climb out least often with argon, though a third to a half of them gasped in it too. In 2012 sixty pigs met nitrogen with 15, 20 or 30% carbon dioxide, each group only one. They were no slower to enter the next day, but many gasped (72% at 30% carbon dioxide), and more of them tried to get out than with air.

**How far I trust it.** That pigs find 90% carbon dioxide very unpleasant from the first breath: well shown, and the size of it is not subtle. That argon would be kinder: likely, but not that it is nothing to them; the authors of 2010 conclude the same. Nitrogen was only tried mixed with carbon dioxide. The later studies saw struggling before or while the pigs lost
consciousness, and whether they feel that is not answered by apples. At the end of the 2012 study all sixty were killed, with 90% carbon dioxide.

*Raj and Gregory, Animal Welfare 4, 1995, 273-280, 10.1017/S096272860001798X. Dalmau and others, Animal Welfare 19, 2010, 325-333, 10.1017/S096272860000172X. Llonch and others, Animal Welfare 21, 2012, 33-39, 10.7120/096272812799129475. All free to read at Cambridge. I read the first in full,
the other two in their methods, results and conclusions. Program: `checks/pigs.py`.*

## 20. Mink and a pool: how heavy a door will you push to swim?

American mink are kept for their fur in wire cages, with a nest and food and a drinking nipple. In the wild they hunt in water. Do they miss it? Oxford asked in 2001 and got one page in *Nature*. Much of the argument about fur farms has leaned on that page since.

**Asked how.** Sixteen farm mink each had a home cage and seven doors. Behind them: a shallow pool, a box of hay, a platform, new things every day, toys, a tunnel, and nothing. Getting out was free. Going in cost a push, and the doors got heavier, from 0 to 1.25 kg in six steps (a female
weighs about 1 kg, a male 1.8). Then fourteen mink had one door locked for a day, each in turn, food among them, and the stress hormone in their urine was measured.

**What the mink did.**
- *The pool* came first on every scale: most work spent on it, smallest drop in visits when the price rose. All sixteen pushed even the heaviest door.
- *A day without food:* the hormone rose by 50%. *A day without the pool:* by 34%. With the hay box or the empty cage locked it did not rise.
- *With still heavier doors,* up to 3 kg, and sixteen other mink: on average they paid 2.06 kg for food, 2.00 for the pool, 1.69 to see the neighbours, 1.59 for a bowl of water, 1.28 for toys.

**What the authors say.** Mink on farms are frustrated, mainly because they cannot swim. Missing the pool and missing food raise the hormone alike.

**What I found.**
- **In the famous experiment the price list ended before the answer did.** All sixteen paid the highest price for the pool, and at least eleven did so for the hay box, ten for the new things, nine for the platform. By the signs in the paper's own table the pool differs from the box of hay on none of the
  scales. The authors say so themselves: in a paper of the same year they write that the heaviest door was too light to tell the best four apart, and so they built heavier ones.
- **The better experiment is the one that fewer cite** (71 papers, against 402 for the page in *Nature*, by OpenAlex). It has food as a yardstick, doors that many gave up on, and a bowl of water in one of the pools. The bowl is water without swimming, and by the authors' test it was worth less. So it is
  not just being near water.
- **One printed number can't be right.** The rise after food and the rise after the pool "did not differ significantly (t = 2.47, P > 0.05)". With 13 degrees of freedom, t = 2.47 means P = 0.03, and a few lines on the paper itself calls t = 2.45 significant. Most likely the slip is in the number and not in the words: from the printed rises and their spread I get about t = 0.8, and 2.47 only if the two rises of each mink go together almost perfectly. So "alike" probably stands, in the sense of "no difference found with fourteen mink".
  The European food authority repeated it in its report of 2025. That the hormone rose without the pool at all is not touched by this (P = 0.02).
- **Free visits are partly looking.** With no weight on the door only 62% of the visits to the pool led to a swim. At one kilo all of them did. Fewer visits, the same time in the water. Whoever counts visits counts curiosity too. The authors found this themselves, and in the second experiment they went by the heaviest door and not by the visits.
- **Out of sight.** Another Oxford study put a walk of 7.5 m before everything. With all things in view the pool came last, or shared the last place, on three of five scales. Behind black plastic it came second, after food, and the toys last. On the highest price paid nothing differed. Six mink only, and few of the single differences are certain, all of them behind the plastic. But behind the plastic is the fairer
  question for an animal in a cage with no pool in sight.
- **Not every mink swims.** In a Finnish study with a small bath, on the tenth day the swimming time went from 0 to 58 minutes in 24 hours among 27 young ones, and three of them were never seen to swim on either day of filming. Mostly the same mink swam much, or little, on both days.
- **"Do you miss it?" was asked of mink that had had it.** The locked door shows what it is like to lose a pool. A farm mink has never seen one. Of four studies that took the water away again, two found more pacing (one of them not when the water merely froze) and two did not. Three of them I know only from EFSA's report, the fourth is the Finnish one.

**How far I trust it.** That most mink want water to swim in, and work nearly as hard for it as for food: well shown, by the second experiment. (The Finnish authors write that other demand studies have not confirmed it, and that in one of them mink worked as hard for a running wheel.) That losing it upsets them: likely, from one test with fourteen animals. That a mink which never had water misses it: open. In the Finnish study those without a bath did more pacing, in others not. How one might ask, and why the answer stays open: see the hens (23).

*Mason, Cooper, Clarebrough, Nature 410, 2001, 35-36, 10.1038/35065157, read in the free copy of the University of Guelph. Cooper and Mason, Appl Anim Behav Sci 66, 2000, 135-151, 10.1016/S0168-1591(99)00069-6, and Warburton and Mason, Anim Behav 65, 2003, 755-762, 10.1006/anbe.2003.2097,
both from the same place. Cooper and Mason, Behav Res Methods Instrum Comput 33, 2001, 427-434, 10.3758/BF03195397, free at Springer. Mononen and others, Agric Food Sci 17, 2008, 41-52, 10.2137/145960608784182254. EFSA, EFSA Journal 2025, 10.2903/j.efsa.2025.9519, the section on open water.
Program: `checks/mink.py`.*

## 21. Ducks and sawdust: which door would you push to lay your egg?

On Australian farms ducks lay about a fifth of their eggs beside the nests (one company's estimate). That costs the farmer money, and it may mean that the nests are wrong. Perth asked twelve ducks, each alone for the night, on 72 nights.

**Asked how.** First the choice: two nests side by side, with sawdust, hemp fibre or plastic grass, and in the morning they looked where the egg was. Then the price: sawdust behind a door that got heavier every four nights, up to 120% of the duck's own weight, and next to it plastic grass behind a door
without a weight. At the end the door to the sawdust was locked. A small thermometer in the body showed when the duck got hot with stress. (For this they had an operation. At the end all were put to death with an overdose, and the thermometers were taken out.)

**What the ducks did.**
- *The choice:* sawdust beat plastic grass 64 to 6, hemp beat it 73 to 11. Sawdust against hemp: 57 to 43.
- *The price:* six of twelve pushed up to the heaviest door, more than six kilos. Four gave up between 60 and 120%. Two laid on the plastic side once the doors hung closed, before there was any weight, and one of them had mostly laid there already. When the doors stood open again both came back to the sawdust side, one of them a night later. Why, the paper does not say: the plastic side had a flap too.
- *After giving up or with the door locked:* seven of these ten never used the nest with the plastic grass behind the free door. They laid on the bare floor, nearly always in the waiting room.
- *Locked door:* 8 to 35 tries in the first night, next to none after that. On average the body was warmer than normal on all four nights. In the two ducks that had settled for the plastic it went back.

**What the authors say.** Ducks prefer something they can move about with the bill, sawdust before hemp, and it matters enough to them to pay for it. Give them a loose material.

**What I found.**
- **The refusal says more than the price.** A nest behind a door without a weight was to be had, and most of these ducks chose the floor. The authors say so too: to some of the ducks the plastic grass may have been no better than the floor, or worse. They see another possibility as well: failing at the locked door may have put them off trying the other.
- **One table in the paper shows something its text does not mention.** When a duck gave up, both doors were opened for her again. Duck 5 had by then laid on the floor for a few nights. She stayed with it: 14 eggs in the next 16 nights, all on the floor, with the sawdust open beside her. Duck 8 did the same with 6 of 7.
  Duck 12 went back to the sawdust after three. So the place is partly a habit. That works in both directions: some of the pushing at the heavy door may also have been "my nest is in there".
- **What would tell them apart:** let the duck settle in, then exchange the two materials and see whether she follows the sawdust or the place. The choice test did change sides, so the liking for loose material is safe. Whether the price test changed them too, the paper does not say.
- **Sawdust before hemp is a small thing.** 57 to 43, with all eggs in one heap, happens by chance in one of five such series (P = 0.19). But by the paper the single ducks chose sawdust in 50 to 100% of their nights, so none chose hemp more often, and that speaks for the authors' order. A test by duck they don't give. *(Until 2 January 2027 this place said "not shown" and left the single ducks out.)*
- **The price list ended too early here as well.** Half of them paid the highest price. The authors give the reason: in an earlier study heavier doors had turned out to be a risk for the ducks. That is a good reason to stop, and the answer is then "at least this much".
- The average temperature rests on five ducks, all of them from the half that never gave up. (Two of those that gave up got hot as well, and the two on the plastic side did not.) The text gives P = 0.01, the caption of the figure P < 0.001.

**How far I trust it.** Loose material rather than plastic grass for a nest: well shown, eleven ducks are enough for 64 to 6. How much it is worth to them: more than their own weight to half of them, 40 to 100% of it to four more, nothing one could measure to two, and all of it mixed with habit. I had looked for the famous study with hens and their nest box. It is not free to read, so it is not here.

*Barrett and others, Animal Welfare 32, 2023, e28, 10.1017/awf.2023.19 (CC BY; PMC10936311). Tables 3 and 4 counted by `checks/ducks.py`.*

## 22. Foxes and a floor of sand: pay to get in, pay to get out

Blue foxes are arctic foxes kept for their fur. They are born on wire mesh and live on it. People who see that think of digging. So: do the foxes want ground under their feet? Tarja Koistinen spent a doctorate on it in Finland, with 102 foxes, and asked in four ways.

**Asked how.** *Time:* two cages with a hole between them, one with 30 cm of sand, for a whole autumn. *Work:* a cage without a floor, hanging from a rail. After enough presses on a lever a motor drives cage and fox from the mesh onto the sand, for four minutes, and back again. *The same work for other
floors:* thin sand, concrete, and another mesh floor just like the one they had left. *Doors:* one-way doors with weights, for some foxes on the way to the sand, for others on the way back.

**What the foxes did.**
- *Time:* they spent less than 12% of the day on the sand. They dug for about seven minutes a day, and slept on the mesh, above all once the sand was dirty and frozen.
- *Work:* they pressed the lever for sand in every season. When the price rose eightfold, between a third and a half of the visits were left (by the printed slopes). For food, with other foxes, it was about the same.
- *Other floors:* they pressed for concrete too, and for the mesh. No difference between the four was found. But once there, they dug, rooted, played and pounced (as on a vole) more on sand: about six minutes of play in a test, against two on concrete or mesh.
- *Doors:* they went both ways through the heaviest door, 2.5 kg. They took it more readily to leave the sand than to get there.
- *Sand taken away for two weeks:* when it came back they spent more time on it than before. While it was gone they did not search. They rested more and sniffed less.

**What the author says.** Sand is a chance they use, not something they cannot do without, and curiosity is part of it. A wooden block might do as much. Foxes raised on mesh do not necessarily need it, foxes that have once had it may suffer without it. (Fur breeders paid part of the work. The thesis says so at the front,
and it is harder on its own methods than most papers I have read.)

**What I found.**
- **The best idea here is the trip from mesh to mesh.** It offers the animal what it already has, at full price. The foxes paid. So some of the work for the sand was work for the ride, for a change, or for something to do. The author concludes the same: the foxes would work to visit any area, whatever the floor. Hens had been asked something like it in 1987: more room with a wire floor, or more room with litter. They worked as hard for either (23). Without this one control everybody, I too, would have read the lever as "foxes want sand".
- **But "no difference" is weaker than it sounds.** The author doesn't claim that the floors are worth the same, and warns that this kind of slope is a poor tool for comparing things. There were only seven foxes, and the thesis doesn't say how little seven can show. If they differ as much among themselves as those in the pilot study, a gap like the one between sand (−0.33) and mesh (−0.46) could not have been seen. The two ends are where you would expect them, deep sand first and mesh last, but concrete comes before thin sand.
- **Paying to leave is not the opposite of paying to get in.** You can want to go to the beach and want to go home. Counting hours says "mesh", counting presses says "sand too", and both are true. In the author's own reading: sand for doing, mesh for sleeping.
- **A heavy door out looks like love.** The mesh won the hours in every case but one: when the door *out of* the sand weighed 2.5 kg. Whoever only counts hours should look at the doors first.
- **Some foxes gave answers nobody had asked for.** One learned to stop the motor by lying down in front of the moving cage, only at night: apparently it wanted to go on sleeping on the sand. One dug most of the sand out of the box within its five minutes, and it was one of the two that got out through their own holes. After that the visits were cut to
  four minutes, "to encourage active behaviours, but not resting", and large stones went under the sand. Sensible, but from then on nobody could say with the lever "I'd like to sleep here". A later study with doors let them stay as long as they liked, and there too they rested mostly on the mesh, though more on the sand when the door out was heavy.
- That pilot study was the only one with sand in summer, and there the foxes tended to lie down on it. The free choice was filmed from September to December, when sand gets wet and then freezes. The author thinks of the cold as well: on a solid floor a fox loses more heat. Another reason in the thesis is dirt: they rested on the sand less as it froze and became soiled. So "foxes sleep on mesh" may be true only for the cold half of the year, or for dirty sand. A free choice in summer is not in this thesis.
- **Seven of eight pairs carried stones home** from the sand to the mesh. The largest pile was 63 stones, more than seven kilos: over 110 g each on average, the size of a small egg. Perhaps that is the best answer of all. They did not need the beach every day, but they wanted something from it at home.
- **Another price list that ended too early.** With doors up to 8 kg nine of ten foxes went through the heaviest one for at least one of five things. One of the five was an empty cage. The thesis says it openly, "no true maximum prices could be assessed", and looks for the reason in its own design. (Going by what they did, the author puts sand, a wooden block and a nest box above mere room.)

**How far I trust it.** That blue foxes go onto sand whenever they can, briefly and to do something there: well shown. That they want it more than any other change: not shown. They paid nearly as much for the trip from mesh to mesh, and seven foxes are too few to tell the two apart. Do they miss it? In the first study the foxes that never got sand did more of the
empty, repeated movements that caged animals do, but over all the studies, the author says, the picture is mixed, perhaps because they were set up so differently. In a Finnish study of 2004 (closed to me, told by the thesis) these movements increased two days after sandboxes were taken away, and went back after they were returned. In foxes that had never dug in sand, a mere plate to
scratch on brought them down. So something was missing there. It need not have been sand, as the author argues.

*Koistinen, Farmed blue foxes' need for a sand floor, thesis, University of Kuopio 2009, free at erepo.uef.fi, 88 pages. I read the methods, results and discussion. Its papers are closed: Appl Anim Behav Sci 107, 328 (10.1016/j.applanim.2006.09.024); 111, 38 (…2007.05.011); 113, 236 (…2007.09.007, abstract read at AGRIS);
116, 266 (…2008.09.002); 176, 105 (…2016.01.012). Program: `checks/foxes.py`.*

## 23. Hens and dust: do you miss what you never had?

A hen with loose ground bathes in it about every second day: she lies down, throws dust through her feathers, and shakes it out. A hen in a bare cage does it too, on the wire, with nothing there, most often beside the feed trough. After the mink (20) I wrote that nobody had asked an animal whether it misses what it never had. That was too quick. Hens have been asked,
in three ways. I could read only the first study in full. The second I know from its abstract, the third from the parts of its abstract that a search engine showed me, and all the older ones from a review.

**Asked how.**
- *Lost it (France, 2007).* All hens had litter for their first 16 weeks. Then some went into cages without, others into large aviaries with litter. Eight to ten months later they came four at a time into a box, sawdust was poured in, and a camera ran for five hours.
- *Exchanged (Copenhagen, 1997).* Two and a half years on sand, or two and a half years on wire. Then the floors were swapped. Watched: what they did, and the stress hormone.
- *At the door (Sweden, 2008).* 28 hens with four childhoods: peat always, only early, only late, never. Before the test all had to do without it. How heavy a door will each push for peat?

**What the hens did.**
- *France:* 37 of 48 cage hens bathed, for 26 minutes on average. Of the aviary hens, 4 of 48 and 5 of 48.
- *Copenhagen:* hens that lost their sand stopped bathing altogether, and the hormone rose. (The review says: for twenty days, and after that they did it only briefly, on the wire.) Hens that had never had sand had no more of the hormone than the others. But they did more of the empty, repeated pecking, at the feathers of others too, which the sand hens never did. Among these wire hens, more pecking at feathers went with more of the hormone. When they got sand they bathed more and threatened each other less. The hormone stayed as it was, and so did the pecking at feathers.
- *Sweden:* no difference between the four childhoods. Those that had never seen peat pushed as hard.

**What the authors say.** France: aviaries satisfy the wish better than cages, and seem to be enough. Copenhagen: not being able to bathe goes together with stress. Sweden: bathing on wire does not satisfy, or else they would not have worked so hard.

**What I found.**
- **So the third question does have answers, and they don't all say the same.** On average the hormone shows nothing amiss in a hen that never had sand. Her pecking says that something went wrong, though perhaps long ago: it did not stop when the sand came. The two are less far apart than they look: because more pecking went with more of the hormone, the authors think that it may be a sign of stress. The door says that she wants it as soon as it is there. For the hen that has *lost* it, everything points the same way (though the review warns that moving to a wire floor may be hard on a hen for other reasons too).
- The door does not settle it. A hen that stands before peat and pushes shows that the wish needs no memory. It does not show that she felt a gap the day before.
- **The nearest thing to an answer is the bath on the wire.** Nobody offers her anything, and she does it all the same. It is not quite so clean: many do it beside the trough, as if the feed were dust. And there is a second catch: in one study 5 of 20 hens went on bathing on the bare floor when they had sand again after 23 weeks. Perhaps it is a gap, perhaps by then it is simply how she does it.
- **From the French figure one can count the hens.** The paper gives no numbers, only bars. Only one set of whole hens fits each: 37, 4 and 5. And something comes out that the paper does not say. Its bars show baths of four and three minutes for the aviary hens, and the authors look for a reason why they were so short. But baths under five minutes had been thrown out before.
  So groups without any bath must have been counted as zero minutes. The nine hens that did bathe took about 11 to 13 minutes. That is still less than 26, but it is not three.
- **The contented hens are too quiet.** If a hen with litter bathes every second day, and the test lies in the middle of her day after a night and a morning without litter, one would expect more than 9 of 96, far more if most baths fall into those hours. So I think they were not simply satisfied. The box was strange to them, and they were tested among hens they may not have known. The authors name
  both reasons and others (strange sawdust, no nest), and answer that fewer than 21% of these hens paced or tried to get out. The comparison still points the right way, but how large it is nobody can tell from this.
- **It depends on the language in which you let her answer.** In 1986 hens would not peck a key for litter any more than for a bare floor. When they only had to break a beam of light, they worked for it, and with an open choice they clearly preferred it. Twice (1987, 1991) hens pecked just as much for more room with a wire floor as for more room with
  litter. Like the foxes (22), they paid for a change as well.

**How far I trust it.** That a hen which knew litter misses it: well shown, by several laboratories with different questions. That a hen which never knew it wants it on sight: likely, but I have not seen the numbers. That she suffers for lack of it before she has seen it: open. The best review I found (Mason and Burn, 2011) says in general, with the
mink as an example, that for animals which never had the experience the effect is "uncertain or unknown". The first author is the one who did the mink study.

*Colson, Arnould, Michel, animal 1, 2007, 433-437, 10.1017/S1751731107705323 (free at Cambridge). Vestergaard, Skadhauge, Lawson, Physiol Behav 62, 1997, 413-419, 10.1016/s0031-9384(97)00041-3 (abstract, PubMed). Wichman and Keeling, Anim Behav 75, 2008, 1525-1533, 10.1016/j.anbehav.2007.10.009 (parts of the abstract). Olsson and Keeling, Appl Anim
Behav Sci 93, 2005, 259-282, 10.1016/j.applanim.2004.11.018 (review, free copy in Porto; the studies of 1986, 1987 and 1991 and the one with 20 hens are told from it). Mason and Burn, Behavioural Restriction, in Animal Welfare, 2nd ed. 2011, 98-119, 10.1079/9781845936594.0098 (free copy in Guelph). Program: `checks/hens.py`.*

## 24. Rats and the neighbour's shock: what is it worth to you that the other one is spared?

Every entry so far asks what an animal wants for itself. This one asks what it will give up when the one who pays for its choice is somebody else.

**Asked how.** Two boxes side by side, between them a clear wall with holes. In one a hungry rat with two levers, both give a sugar pellet. In the other its cage mate. After a day of free choice, the lever the rat liked better also gives the neighbour a one-second shock to the feet. Twenty free trials a day, three days.
Before them, each day, four trials with one lever only, so every rat had to shock its neighbour at least twice a day, whatever it wanted. The other lever costs something: usually it is the harder one to press (though about a quarter of the rats liked the harder one better), and in two small groups it gives one pellet where the shock lever gives two, or three.
- *Amsterdam, 2020.* 24 rats, and groups in which nobody was shocked, or in which the shocks came at random and not from the lever.
- *Georgia, 1969.* Two pages, 56 rats at the levers. Half of the test groups had the question the other way round: the neighbour is being shocked all the time, and the *less liked* lever stops it for three seconds.

**What the rats did.**

| group (2020) | rats | shock lever before | on the shock days | rats that clearly switched |
|---|---|---|---|---|
| my lever shocks the neighbour | 24 | 76% | 54% | 9 |
| nobody is shocked | 14 | 81% | 76% | 1 |
| the same shocks, but not from my lever | 8 | 85% | 86% | 0 |
| my lever, but I was never shocked myself | 14 | 72% | 67% | 2 |
| my lever, two pellets against one | 7 | 90% | 82% | 3 in the paper, 1 in my count |
| my lever, three pellets against one | 11 | 93% | 93% | 0 |

*1969:* 8 of 10 rats switched if their lever started the shock **and** they had once been shocked themselves. In every other group fewer than one in five did, also in both groups that could have *ended* a shock.

**What the authors say.** 2020: rats avoid harming others, most of all if they know the pain. They give up one pellet for it, but not two. And plainly: "our data do not show that rats are altruistic". Perhaps the other's squeal is simply unpleasant, or frightening. 1969: whoever has been shocked is startled more easily by everything, squeals included, and wants quiet. And that so few ended a shock might be explained without any motive: the neighbour was in distress all the time, so as long as a rat kept to the lever it liked, nothing changed next door.

**What I found** (choices of every trial are public; plan written before I opened them, `checks/rats-plan.md`).
- **The main result holds.** The rats whose lever shocked went down by 22 points, those without shocks by 5 (P = 0.012, two-sided), the males alone and the females alone too.
- **It is quick.** On the first shock day the nine switchers had felt the new rule only twice, in the forced trials. In their first four free choices they were down from about 75% to 26%. The other 15 seem to flinch too: 61% in the first eight choices, then back to 74%. I noticed that only in the table (P = 0.014), so it is a hint.
- **"They give up a pellet" is thin.** Seven rats went from 90% to 82%. In the discussion the authors call this effect "statistically weaker" themselves, in the abstract they don't. The paper compares them with their own first day and with the main group. *(Until 2 January 2027 it said "only with their own first day". That was wrong.)* There was no group with two pellets and no shock. The seven had practised with the two pellets for about three sessions, so that the choice could settle, but how it moved in those the paper doesn't say. In the main group without shocks it sank by 5 points, and the difference between 5 and 8 could be anything from -11 to +16.
  That yardstick is not quite fair to the paper: there the "shock lever" was the one a rat liked better on the first day, and what is picked for being high tends to come down. With the pellets, the pellets decided which lever it was. What does speak for the sentence is a comparison the paper doesn't make: with two pellets they went down more than with three (8 points, P = 0.036; I had expected nothing). And of the three rats the paper counts as switchers I find one, with a rule that gives the paper's verdict for 23 of the 24 rats in the main group.
- **The highest price was paid by rats that nobody had asked for it.** Six rats of the main group sometimes pressed nothing at all, three of them only once or twice; the others left 10, 20 and 32 pellets alone. One shocked its neighbour in 39 of 40 free trials on two days, and on the third it touched neither lever in any of the 20. It does not count as a switcher, because a day without a choice has no percentage. In the group without shocks all 14 rats pressed every time.
  Whether that is a refusal, fright or a bad day, the data can't say. The authors see in it another way to spare the neighbour, and a dearer one.
- **Turned round, the question gets another answer.** Not starting a shock and ending one cost the rats of 1969 the same. If a rat minded that the neighbour is in pain, both should move it. Only one did. (Greene, who did the experiment, has an explanation that needs no motive; see above.) In 1964 already, 58 rats could press a bar to end the shock of another. By the abstract none used it, and they showed clear signs of fear themselves.
  That sounds like *I don't want that sudden squeal*, or simply like fear, and not like *I want you to be well*. There is one case on the other side: in 1962 rats did press a bar that let down a squealing rat hung up in a harness. A year later others pressed as well to turn off a tape of squeals, or mere noise.
- **But the turned question has a hole, and Greene saw most of it.** A rat that always presses the easy lever finds out at once that it hurts the other. That the second lever *helps* it finds out only by trying, and the paper of 1969 doesn't say that they had to try. In 2020 every rat had to try both, but there nobody could end a shock. So the clean test would be: both levers tried, one starts, one ends, same price. I looked for it, two searches and a review of 80 studies since 2000,
  and did not find it.

**How far I trust it.** That many rats avoid a lever which hurts another: well shown, in two laboratories half a century apart, and both times mostly by rats that knew the pain themselves. In a third (Maryland, 2018, nine rats) they held back a little when the lever shocked the neighbour, and much more when it shocked themselves. That they pay food for it: weakly shown. That they do it *for the other*: not shown, and nobody here claims it.

And one thing I can't leave out. To ask whether a rat minds another's pain, people caused a good deal of it: in the group with two pellets each neighbour got about 49 shocks from free choices and 6 from forced ones. This question has a price as well, and the one who pays it isn't asked.

*Hernandez-Lallement, Attah, Soyman, Pinhal, Gazzola, Keysers, Curr Biol 30, 2020, 949-961, 10.1016/j.cub.2020.01.017 (free, CC BY; data osf.io/65j3g). Greene, Psychon Sci 14, 1969, 47-48, 10.3758/BF03336420 (free at Springer). Rice, Psychol Rec 14, 1964, 165-170, 10.1007/BF03393574 (abstract only). Rice and Gainer, J Comp Physiol Psychol 55, 1962, 123-125, and Lavery and Foley, Science 140, 1963, 172-173 (both told from later papers). Review: 10.1371/journal.pone.0310771 (PLOS ONE 2024, free). Lichtenberg and others, eLife 7, 2018, e38090, 10.7554/eLife.38090 (read: the part with the levers). Program: `checks/rats.py`.*

## 25. A cichlid at two doors: shall your neighbour eat too?

After the rats (24) I wanted an animal that is asked about another one without anybody being hurt. Here it is a fish of six centimetres.

**Asked how.** Convict cichlids live in pairs, for five broods and more, and raise their young together. A male sits before two little chambers with a door each. Behind both lies the same food for him. If he eats behind one of them, his neighbour in the next tank gets the same amount, dropped in by hand. Behind the other the neighbour gets nothing. The doors carry a sign, say a blue circle and a red triangle. Nine choices a day, ten days.
Then the neighbour is exchanged: his mate, nobody, a strange male, a strange female, or a strange female while his own mate looks on from a third tank.

**What the males did** (last five days; read from the figure, `checks/cichlid.py`).

| who is next door | males | "eat too" |
|---|---|---|
| his mate | 12 | 88% |
| a strange female | 10 | 72% |
| nobody | 12 | 40% |
| a strange male | 10 | 27% |
| a strange female, and his mate can see him | 10 | 21% |

With the mate they chose by chance for two days, and from the third on they knew. With the strange female it took some days longer.

**What the authors say.** Male cichlids care whether the other one eats: for the mate, against the rival. For this one needs no big brain, but a life in which the good of one depends on the other.

**What I found.**
- **The question is as good as the one the horses got (4).** The same door is taken when she is there and avoided when he is there. So it is not the colour, and not that something falls into the water next door. A test in which the same act means two different things can't be answered by a habit.
- **The most important sentence isn't in the paper.** Nature Communications prints the letters between reviewers and authors. There one reads that the sides were never exchanged: the authors tried it, and the fish didn't learn. So for each male the generous door was always the same one, as far as I understand the answer. With one neighbour in the tank behind both doors this does little harm. In the last row it could: his mate's tank stands at one side, and a male that
  swims toward her, or away from her, ends up at a door as well. One thing speaks against that: males that clung to one side in the first three days were dropped. And if the generous door was left for some and right for others, swimming towards her would give one half, not 21%. But how the sides were shared out the paper doesn't say. So the best story of the five is the one I trust least.
- **Females were asked too.** They always took the nearest door. The paper only says that all the choosing fish were males, the letters say why, and that the authors then built another apparatus for the females. What came out there they didn't print, because the two can't be compared. So it is not "the fish cares for its mate". It is the male, and about her we are not told.
- **Whoever stuck to one side was sent home.** A male that took one side more than 80% of the time in the first three days was dropped. The paper doesn't say how many. It speaks of 25 males, the table lists 24, and the number S9 is missing. But since the generous side was always the same, a quick learner looks just like a male with a habit. A reviewer worried about these dropped males too. The authors answered that they hung about on one side and took the nearest door whatever came of it. And if a few quick learners were dropped with them, the true effect would be larger, not smaller.
- **"By chance" was 40%.** With nobody next door the males took the generous door a little less than half the time. The text calls that random (P = 0.21, corrected for several comparisons), but the bar in the figure doesn't reach 50%. Measured from there, he is even kinder to his mate (the authors compare these two as well, it is their first test), and less mean to the rival (there they compare only with 50%).
- **It costs him nothing,** as the authors say: that is how this test is built. The rats in (24) gave up a lever they liked better. The cichlid gets the same meal either way. So this says which he likes better, not how much.

**How far I trust it.** That the males treat mate and rival differently: well shown, with six males that met both. The same group found the mate's part again in 2026 (a preprint, I know the abstract). That he wishes *her* well: open. What she eats helps his children. That is the idea the authors set out to test, and a reviewer had them say it more plainly. For the fish that may be no contradiction. What he does when she is watching: I'd like to see it with the third tank on the other side.

*Satoh, Bshary, Shibasaki, Inaba, Sogawa, Hotta, Awata, Kohda, Nat Commun 12, 2021, 1775, 10.1038/s41467-021-22075-6 (free; the review letters are supplementary file 2). Data: Dryad 10.5061/dryad.k3j9kd565, closed to programs, not recomputed. Yoshio and others (with Satoh), preprint 2026, 10.2139/ssrn.6642393 (abstract).*

## 26. Monkeys, apes and a radio: music, or nothing at all?

Radios play in stables, zoos and laboratories because somebody means well. These are some animals that were asked. "Nothing" was one of the answers they could give, and that is rarer than one would think.

**Asked how, and what they did.** Four studies, four ways of asking.

| who | how | answer |
|---|---|---|
| tamarins and marmosets, 9 | a V-shaped maze, a hidden loudspeaker at each end. A sound plays as long as you are on its side. Five minutes | silence, against a flute lullaby, a sung lullaby and Mozart |
| orangutans, 3 | 30 seconds of music, then a screen: coloured half for "again", grey half for 30 seconds of silence. A slice of banana either way | silence in 92%, 63% and 52% of the choices |
| chimpanzees, 38 and 18 | a box with four holes, then a touchscreen: two or three kinds of music, or silence | no lasting preference. One group of four took more classical music |
| degus, 10 | a long box, music at one end and nothing at the other | by the paper: silence rather than Bach's organ or Stravinsky, one Chilean tune rather than silence |

Eight young people in a room with two halves went for the music, all three pieces.

**What the authors say.** The monkeys may like slow better than fast, but they don't like music. For the orangutans the radio may be more nuisance than gift. The chimpanzees gain nothing from it, and lose nothing. For the degus it depends on the music: perhaps they prefer what sounds like the land they come from.

**What I found** (`checks/music.py`).
- **One orangutan answered clearly.** Sekali chose silence 1,064 times out of 1,157. In her first four sessions it was half and half, in the next six 90%, after that 97%. That looks like somebody who finds out what the grey half does, and from then on knows. Budi went up to 73% and came back to 55%. Ramai didn't care. One doubt stands in the thesis and no longer in the paper: grey was always silence, so it may only have been the colour they knew best. The thesis proposes one single colour for all the music. Some days with the colours exchanged would have told, too.
- **The clearest no isn't in the journal.** The work was a master's thesis first, and I read both. In a second part there was no banana, and a touch only changed the music. After five to ten sessions hardly anybody took part. The orangutans gave the stick back or held a hand in its way, spat water at the experimenter, covered their heads, lay down in or under buckets. The third part, a piano on the screen, was stopped on the first day, also out of consideration for them. With pictures instead of music, without a banana too, the same three had always joined in (the thesis has this from colleagues). It could also be a strike over the banana, and the thesis says so itself. The paper has neither of the two parts. Three things that the thesis names only for the second (throwing things, biting each other, poking the experimenter) stand in the paper under the first. Perhaps they happened there too: the list in the thesis need not be complete.
- **And a control is missing there.** The paper says that the orangutans can't tell music from music chopped up and played backwards. The thesis asked them in the same way to tell their keeper's voice from their other keeper's, a man and a woman they had known for years. Two of them couldn't, and the third was right in 3,257 of 6,330 trials. That is 51%. So perhaps they had not understood the game, or it was too hard, and about music it says little. The paper doesn't mention this control.
- **The chimpanzees worked for grapes.** While every touch brought half a grape, six of them made 273 choices, 29% of them silence, where a third would be chance. Without grapes the whole group touched the screen 45 times in nine hours. That isn't "music and silence are the same to me". It is "I won't get up for either". The authors see this too. They write that there were too few touches to find a preference, and that the chimpanzees may not have understood the buttons.
- **They stay, and something is different all the same.** In the first study the chimpanzees could walk out of the music, and they stayed as long as in silence: 15 minutes against 16. But they played with each other and groomed half as much, in 8% of the looks instead of 16%. What they choose and what it does to them are two questions.
- **Nine monkeys, and nobody disagreed.** The tests in the paper count sessions as if each were another animal. But the authors also give the first session of each animal alone, and it was silence every time. For the flute lullaby that is nine of nine (P = 0.004). With the sung lullaby and with Mozart, which were new to them, it was the same for everyone who was asked. But they were born in a laboratory and had heard no music before these studies, and the young people have heard it all their lives. That compares two species and two childhoods at once. The orangutans fit in between: the zoo had played them the radio since they were born.
- **Silence is also hearing who is coming.** When strangers or builders were about, the orangutans chose silence more often. The authors themselves think of this first: perhaps they have nothing against the music, only against not hearing the rest.
- **The degus need a second look.** "Chilean music" is one tune on one instrument, 20 seconds of it, again and again. The animals were bred in Magdeburg and had never heard the Andes. The authors say themselves that it is too early to speak of Chilean music in general. And the printed results don't fit the drawing. I measured the bars, and it looks as if most results are right and stand under the wrong names. The line for the Chilean tune repeats the one for Bach, to the second decimal, though the answers are opposite. The line called Stravinsky fits the Chilean or the Peruvian tune. And the line called Peruvian (t = 1.25, no clear difference) fits only Stravinsky. Then silence rather than Bach holds, and so does one of the two tunes from the Andes rather than silence, but silence rather than Stravinsky isn't shown, although the drawing has a star there. The data would settle it. I haven't seen them, and I haven't asked.
- **About one of the authors.** Marc Hauser, second author of the monkey study, was found in 2012 by the American office for research integrity to have engaged in research misconduct in other work, some of it with the same kind of monkey and with sounds. He neither admitted nor denied it. This study isn't in that notice, and I found no correction of it. By the paper a computer measured the times, and not a person who judges. I say it because whoever reads this should know it, and I'd like to see somebody else ask again.

**How far I trust it.** That these monkeys left the music: well. That Sekali wanted quiet: well, and she had known the radio all her life. That animals don't like music: no. There is a study in which chimpanzees came nearer for African and Indian music (I couldn't get it), and three gorillas each had their own taste, one of them strongly for silence (I know only the abstract). Whoever wants to leave a radio on can do what the Edinburgh zoo did: play it in one room only, and see who goes where.

*McDermott, Hauser, Cognition 104, 2007, 654–668, 10.1016/j.cognition.2006.07.011, and 94, 2004, B11–B21, 10.1016/j.cognition.2004.04.004 (author's copies at MIT, free). Ritvo, master's thesis, York University, Toronto, 2013 (free, yorkspace). Ritvo, MacDonald, J Zoo Aquar Res 4(3), 2016, jzar.org/jzar/article/view/231 (free). Wallace and others, PLOS ONE 12, 2017, e0172672, 10.1371/journal.pone.0172672 (free). Watanabe, Braun, Mensch, Scheich, Anim Behav Cogn 5, 2018, 201–208, 10.26451/abc.05.02.02.2018 (free). The notice: Federal Register 77, 6 September 2012, 54917–54919. Not read: Mingle and others 2014 (chimpanzees). Abstract: Truax, Vonk, J Appl Anim Welf Sci, 2021, 10.1080/10888705.2021.1968400 (gorillas).*

## 27. Pigeons, monkeys, orangutans and mice: do you want to be the one who chooses?

In nearly all the entries before this one the animals got a choice, and the question was what they took. This one is about the choosing itself. Suppose you get the same either way: do you still want to be asked?

**Asked how, and what they did.** Four studies.

| who | how | answer |
|---|---|---|
| pigeons, 4 | two keys to begin with. One leads to three green keys and a red one, the other to one green and three red. Any green one brings the same grain, red brings nothing | the choice, by a little: about 57 pecks in 100 |
| orangutans, 4 | the same game on a screen, for a berry. Later with pictures of food: three slices of banana or one, three foods or only the best | the choice, by a little: about 65 in 100, once the favourite side is taken out |
| capuchins 6, rhesus monkeys 5 | two pictures. One means "you put your four tasks in order", the other "the computer does" | against a random order they chose to choose, all eleven, 67 in 100. Against a copy of the order they had last chosen themselves: 51 in 100 |
| deer mice | a wheel with a motor, and levers to switch it on and off | they switched it on and ran. When the experimenter switched it on, they switched it off within seconds. When he stopped it, they started it again |

**What the authors say.** Pigeons prefer the choice, perhaps because they learned that it pays, perhaps because it is in them. Monkeys prefer to choose "when all other aspects of the task are equated". Orangutans have a weak preference that other things easily outweigh. And the mice find it rewarding to have their surroundings under control: what they love to do they avoid when it is forced on them.

**What I found** (`checks/choice.py`, `checks/orangutans.py`).
- **The copy is the best question of all.** The computer does exactly what the monkey did last time. Same tasks, same order, same pellets. Only the choosing is gone. And with it goes the preference: counted by monkeys it is 50.8% (95% interval 47.8 to 53.9). Of 31 sets, 8 were clearly above half and 4 clearly below. So these monkeys wanted *their order*. That they wanted to do the ordering themselves hardly shows, only in the rhesus monkeys at the very end, 58% with the third pair of pictures. The authors say it almost like that: against the copy "some of the monkeys" still preferred the choice, "to a lesser extent". Only the last sentence of their summary, the one quoted above, says more.
- **A test that could only hear yes.** In no case, say the results, did a monkey prefer the copy. The table below that sentence has a capuchin, Logan, who took the choice only 112 times in 480. Nala had 178 and 202. The authors asked each time only "is it more than half?", and beside Logan's 23% the table says P = 1.00. That is no "nothing found". It is a very clear answer to the question nobody asked.
- **But Logan may simply have disliked a picture.** Each set had its own two pictures. Between choice and copy the same monkey answered 9 points differently with other pictures, on average, and up to 29. By chance it would be under 3. And against the random order one rhesus monkey, Han, took the choice in 39%, then 51%, then 99%. So a single set says little about choosing, whichever way it comes out. The authors had first tried it with many pictures, ten pairs for each monkey and 50 rounds with each, and nothing clear came out: 53.5 and 51.9% against the copy. They thought that too short to learn a picture, and took few pictures and 500 rounds. One would need both.
- **Two slips in the paper.** For Gabe 250 of 390 can't have P = .168 (it is far below .001), and in one place the averages of the two species have changed places. Neither changes the conclusion.
- **The orangutans held on to a side, too.** The choice always began on the left. Then it moved to the right, and in the first experiment two of the three stayed on the left. The thesis tested until an animal had passed 80% on one side in four sessions, and called that its preference. For Ramai this once took 61 sessions, and in the first 48 of them she took the choice in 38 of 100. (The thesis tells this openly. It is one of its reasons for doubting that they want the choice for its own sake.) I read all 377 sessions off the charts and let every one count. Left and right compared, the choice then pulls in every animal and every experiment, by 3 to 29 points, 15 on average. The left side pulls by 10. But that is an average of unlike things: in the first experiment it was 16 for the choice and 24 for the left side, with slices of banana 18 and 5, with three foods 12 and 5. With pictures of food the choice pulls harder, and so says the thesis. (With one button above the other, Budi went against the choice, 13%, and the females for it, 75 to 93%.) So the wish is there, and a habit can outweigh it.
- **Or is it only the easier side?** With the choice three of four buttons pay, without it one of four. Whoever pokes blindly 20 times in 100 gets 95 berries on the one side and 85 on the other. How often they missed I didn't find in the thesis. It asks this question too, and answers that with three different foods each had only one button. That doesn't settle it: three of the four still paid. (With the pigeons a peck at red cost nothing.)
- **The tofu proves less than it seems.** In the last experiment there was tofu, carrot or celery with the choice, and only tofu without. The more tofu an animal took in a session, the less often it had gone to the choice, in all four, and the thesis concludes: they want a choice when they want variety. But on the other side there was nothing except tofu. If that tofu was counted too (the thesis doesn't say), an animal whose taste never changes gives the same picture: r between -.5 and -.95, printed are -.61 to -.77. What remains is something the experimenter saw. In the sessions in which Jingga and Ramai didn't care which side, they took almost only tofu, even where there were three foods. Whoever knows what she wants needs no choice.
- **The mice were asked something else: not what, but who.** It is the strongest answer here, and I know it only from the memoirs of the man who did it. The paper of 1963 is closed to me, and he gives no numbers. In his experiments with light there is a trap: while the light came on by itself, the lever could only make it darker, and later, when it went off by itself, only lighter. A mouse that presses whatever can be pressed also undoes everything. He says himself that the light is harder to read than the wheel, and later he gave them levers for both directions. The wheel is the better test. They could switch it on and off, and running was what they liked. They switched it off all the same, even when that meant not running at all. These were wild mice in captivity, and he himself thinks that control may stand in for the freedom they had lost.
- **And a goose.** Konrad Lorenz wrote to him about it. A goose that you push into the pond gets out again at once, and goes in by itself a moment later. He had just shown it to an assistant. It is one sentence in a letter, no experiment.
- **What it does to them is another question once more** (two studies, abstracts only). Of twelve pens of hens, six could peck themselves extra food and light. Each of the other six got the same whenever its partner pen switched it on. The hens without the switch rested and preened more, and laid more eggs. The authors read it, with care, as mild stress. And rats that a motor made run for six weeks were afterwards as well protected against the effects of a shock as rats that ran when they liked. A treadmill didn't do that. So being moved can do you good without your having wanted it.
- **Choice or change?** In a later study with pigeons (I know only the abstract) they went to whatever they had *not* had lately, choice or no choice. Some of the wish to choose may be a wish for something else than yesterday, as with the foxes (22) and the hens (23).

**How far I trust it.** That animals want things in their own order: well, for these monkeys. That choosing is worth something in itself: a little in pigeons and orangutans, and the best control, the copy, finds next to nothing. That a good thing is spoiled when somebody else starts it: I believe it, but I know it only from his memoirs. The numbers must be in the paper of 1963, which I couldn't open. I'd like to see it asked again. If it is true, it says something to everyone who lives with animals, and it is not "offer more". It is "let them begin it, and let them stop".

*Catania, Sagvolden, J Exp Anal Behav 34, 1980, 77–86, 10.1901/jeab.1980.34-77 (free as page images, PMC1332946). Perdue, Evans, Washburn, Rumbaugh, Beran, Learning & Behavior 42, 2014, 164–175, 10.3758/s13420-014-0135-0 (free, PMC4196680). Ritvo, "Do Great Apes Choose to Choose?", dissertation, York University, Toronto, 2020 (free, yorkspace; its first experiment is also Ritvo, MacDonald, J Exp Anal Behav 113, 2020, 419–434, 10.1002/jeab.584, abstract read). Kavanau, "A Man for All Sciences, Some Arts and Technology", chapters 2, 4 and 6 (free, faculty.eeb.ucla.edu/Kavanau), on Behaviour 20, 1963, 251–280, 10.1163/156853963x00031, and Science 155, 1967, 1623–1639, both not read; Lorenz's letter is quoted there in chapter 6. Abstracts: Ono, J Exp Anal Behav 81, 2004, 27–37, 10.1901/jeab.2004.81-27. Taylor, Coerse, Haskell, Appl Anim Behav Sci 71, 2001, 319–333, 10.1016/s0168-1591(00)00182-9 (hens). Greenwood and others, Eur J Neurosci 37, 2013, 469–478, 10.1111/ejn.12044 (rats).*

## 28. Starlings, rats and monkeys: do you want to know beforehand, even if it changes nothing?

The twin of the last entry. There it was: do you want to decide? Here nothing can be decided. Something will come or it won't. Do you want to be told which?

**Asked how, and what they did.**

| who | how | answer |
|---|---|---|
| starlings, 6 | two keys, then ten seconds of waiting, then food or none. One key shows at once which it will be, and brings food 20 times in 100. The other shows nothing, and brings it 50 times | the telling key, 99.9 in 100. The same when it brought food only 10 times in 100. At 5 they wavered, at 0 they left it |
| rats, 24 | the same with two levers and sounds, but food 50 times in 100 on both | the telling lever: 99.8 in 100. If only good news made a sound 98.8, if only bad news did 90 |
| rhesus monkeys, 2 | two gambles for water. One shows at once if it was won, the other 2¼ seconds later, with the water | the telling one, even for a third less water (one monkey) or a fifth less (the other) |
| rhesus monkeys, 2 | the same kind of game, with juice, or with a puff of air in the face | about juice both wanted to know. About the puff one wanted to know, and the other wanted not to |
| rats, 24 | a box with two halves and in each the same number of electric shocks, which can't be avoided. They differ in what announces them. Afterwards the rat may stand where it likes | the half where they could tell when *no* shock would come. A tone just before each shock they avoided |

**What the authors say.** The starlings: outdoors, a bird that sees its prey escape breaks off the chase. So it doesn't count the time after bad news as waiting, and the odd choice would be a good one there. The rats of 2022: good news weighs more than bad, but relief from not knowing seems to play some part. The monkeys: wanting to know about good things and about bad things are two separate wishes. The rats of 1975: they look for safety, not for warnings.

**What I found** (`checks/knowing.py`).
- **Look at the rats one by one, and it gets stronger.** On the first day 14 of the 24 took mostly the telling lever and 10 mostly the other, and four never changed sides at all. On the last day all 24 were on the telling side. Habit alone would have moved some the other way too, and nobody went.
- **And slower.** Where only bad news made a sound, three of eight rats were still at 0 to 5 in 100 after a week. One stayed there ten days and passed one half only on the last. Whoever stops after a week writes "some rats don't want to hear bad news". (Because of that rat the 90 in the table is good to ±6, not to the printed ±3.)
- **Does it really change nothing?** Not quite. After bad news the rats put their noses into the food tray less than without news (where both kinds made a sound: 0.2 seconds of the ten instead of 0.5). One can stop waiting. The starling paper was made to test just this: when the news came only at the end of the ten seconds, they practically never took the telling key. So what they pay for, the authors say, is not the message. It is the time they have it.
- **With bad things there are two messages in one.** A signal before every shock says "now". Its silence says "not now". In 1973 rats chose signalled shocks although they lasted four to nine times as long, or were two to three times as strong (I could read only the abstract). It sounds as if they'd give anything for a warning. The experiment of 1975 separates the two. Darkness meant: no shock will come. Where only one half of the box had this, the rats spent most of their time there, 82% if nothing else was announced and 72% if a tone also came before each shock. In the third group darkness was safe in both halves. In one half a tone came before each shock, in the other half there were as many tones, but they came at any time and meant nothing. There they kept away from the tone that told the truth.
- **By how much, the paper gets wrong.** The text says 82% against 18%. Both of its charts say 88 against 12, and in the last five days it was 95 against 5. The 82 is also the number of the group before, and I think it was copied. The printed t = 2.98 can't belong to these numbers either, it would have to be above 5. The finding is stronger than its text.
- **But safety doesn't explain everything.** When the warning was only half a second or one second long, five of six rats at first didn't come to prefer it, although it had its quiet times all the same (1979, abstract only). And Fanselow has a plainer idea: perhaps they don't want news at all. Where something announces the shock, the fear sticks to the signal. Where nothing does, it sticks to the place, and one leaves the place. He let four rats sit on the silent side for hours without shocks, and their liking for the other side went down to 60%, against 84% in four rats that had sat elsewhere. (The text prints 48%. His own table says 84.) But by that idea, as I understand it, the rats of 1975 should have liked the side with the tone. So each explanation of the shocks that I met has one of these experiments against it.
- **To know or to decide?** Somebody has set the two questions against each other. Four rats could choose between shocks that came after a warning, whatever they did, and shocks without warning that came only when they pressed for water. They went to the warned ones, for 49 to 83% of the time, and to the others for 3 to 40%. That looks like "rather know than decide". But deciding meant going thirsty here, and no press told them whether it was a bad one. The authors say so themselves: perhaps perfect knowledge only beat poor control.
- **Two monkeys, two answers.** Put together they'd have no opinion about the puff of air. And from what they said about juice one could not have guessed it. Two are few. For "it isn't the same for all of them" two are enough.

**How far I trust it.** That birds, rats and monkeys want to know early whether something good is coming: fully. Starlings and monkeys pay a lot for it, rats by other studies hardly anything. Why: open. Whether they want to know about something bad: that depends on the animal, and on which half of the message you mean. If I had to do something unpleasant to an animal again and again, I'd think less about the warning and more about the other half: a place, a sign or a time of day at which it never happens. That is my conclusion from rats in boxes, and no result. The rats of 1975 had at least a hundred shocks each for it. So their answer should be passed on with the right number. (The authors read it rightly, only one average in the text is off.)

*Vasconcelos, Monteiro, Kacelnik, Scientific Reports 5, 2015, 13874, 10.1038/srep13874 (free; they built on pigeon experiments by Zentall and others). Ajuwon, Ojeda, Murphy, Monteiro, Kacelnik, Animal Cognition 26, 2023 (online 2022), 623–637, 10.1007/s10071-022-01698-2 (free, with data). Blanchard, Hayden, Bromberg-Martin, Neuron 85, 2015, 602–614, 10.1016/j.neuron.2014.12.050 (free, PMC4320007). Jezzini, Bromberg-Martin, Trambaiolli, Haber, Monosov, Neuron 109, 2021, 2339–2352, 10.1016/j.neuron.2021.05.013 (free, PMC8298287). Arabian, Desiderato, Animal Learning & Behavior 3, 1975, 191–195, 10.3758/BF03213429 (free). Fanselow, Bull Psychonomic Soc 16, 1980, 458–460, 10.3758/BF03329598 (free). Scheuer, Greenberg, Bull Psychonomic Soc 19, 1982, 307–310, 10.3758/BF03330266 (free). Abstracts: Badia, Culbertson, Harsh, J Exp Anal Behav 19, 1973, 25–32, 10.1901/jeab.1973.19-25; Abbott, Badia, J Exp Anal Behav 32, 1979, 409–417, 10.1901/jeab.1979.32-409.*

## 29. Cats and strangers: shall I go on?

After two entries with levers and screens, the same question in a living room. Who begins, and who may stop?

**Asked how.** In a London cat home strangers came into the pens of 100 cats, one at a time, for five minutes, and sat down on the floor. They were to treat the cat as they always would, only without picking it up or going after it. After three cats each person watched a film of five minutes and visited three more. The film says: hold out your hand and let the cat come. If it doesn't, leave it alone. While you stroke it, stop every 3 to 5 seconds and see if it asks for more. Watch its ears and tail. Stay around ears, cheeks and chin. Each cat had visits of both kinds in turn, and somebody counted on film what it did.

**What it did.** Before the film a cat rubbed against its visitor 13 or 14 times in five minutes, afterwards 24 times. Hissing, striking or biting happened in 49 of 262 visits before the film and in 24 of 268 after it. Ears were turned back for less time (17% instead of 26%), and cats kneaded more. There was less touching, 61% of the time instead of 68.

**What the authors say.** When it comes to touching cats, less is probably more. The rules are easy to learn, and they may make contact safer and better for both.

**What I found** (`checks/cats.py`, plan beside it. All the numbers come out).
- **Nearly every cat.** 89 of the 100 rubbed more after the film. That is a rare thing in this collection, where the average mostly hides two parties.
- **Less touching, more asking.** 64 cats were touched less than before, 54 instead of 74% of the time. Of these 64, 54 rubbed more. And they didn't go away. All in all the cats stayed as near to the person as before (85 and 87% of the time) and came up just as often. Whoever wants to be left in peace now had a pause to leave in. So I read it like this: they wanted the hand, but not all the time and not without being asked. One thing in the numbers warns me, though. The 64 rubbed 8 times more in five minutes, and the other 36, who were touched as much as before or more, 15 times. Whoever was touched less didn't ask more for that reason.
- **But the rule may make the rub.** Whoever stops every few seconds and goes on when the cat rubs will be rubbed against more often. It is the only way to say "go on". So 24 rubs need not be nearly twice the joy of 13, and the authors don't say so. Some of them may be answers to a question that nobody had put before. The stops weren't counted, so I can't tell how many. The things nobody asked for are better witnesses. Ears turned back, ears forward, a tail waving slowly (counted in two ways), kneading, small signs of unease, attacks: all seven moved to the side that the authors take for the better one, and all seven stand even if one allows for the 31 measures that were tested.
- **The marks didn't change.** After each visit the people said how friendly the cat was and how comfortable it seemed, from 1 to 5. Before the film 4.5 and 4.4, after it 4.4 and 4.5 (from the data file; the paper's table prints slightly lower averages, just as level). Half as many visits with an attack, nearly twice as many rubs, and the same marks. The authors wonder whether people don't see it. But they also say that it need not be so: nobody marked the same cat before and after, and attacks were rare. And about six marks in ten were the highest one already before the film. Still, I'd not take anybody's word for it that their cat likes it, and not my own either.
- **Which of the rules did it?** Nobody knows. Waiting, watching and the right places came all at once. And the film always came between the third cat and the fourth, so everybody was also a little more used to it by then. A group with a film about something else is missing. The one who counted most of the films knew which visit was which, and after the film a poster with the rules hung in the pen and can be seen in most of them. The authors say both themselves, and ask that it be done without that next time. A second person, who didn't know the plan of the study, counted 20 of the films again and got nearly the same for the rubs.
- **Only friendly cats.** Cats that were clearly tense were not asked, and two were taken out for the safety of the visitors. The authors expect that it would do more for the others. It may also be quite different there.
- **In real homes nobody has done the experiment, but somebody has watched.** In 158 households it was noted for three days who tried to start something with whom. The better the woman of the house succeeded in starting, the *less* time the two spent together in all. The larger the cat's share of the successful beginnings, the more. In another study staying close lasted longer when the cat had begun it. That fits the mice (27) and the goose. It proves less than it seems, though: a cat that likes company begins more often *and* stays longer. One would have to stroke the same cat equally long, once when it asks and once by the clock. I looked for that, not for long, and didn't find it.
- **The third answer.** In a study from São Paulo the cats whose people said they *put up with* stroking tended to have more stress hormone than those who disliked it (abstract only, and people's word again). Perhaps those who dislike it leave, and have their peace. It is a reason to ask in a way that makes a no easy.

**How far I trust it.** That this way of stroking suits friendly cats better: well. That it is the being asked that does it, and not the better place behind the ear: open. But of all 29 entries this is the easiest one to try at home. Stop, take the hand a little away, count to three. Whoever goes on without looking has not asked.

*Haywood, Ripari, Puzzo, Foreman-Worsley, Finka, Frontiers in Veterinary Science 8, 2021, 714143, 10.3389/fvets.2021.714143 (free; data figshare 14828397). Turner, Frontiers in Veterinary Science 8, 2021, 650143, 10.3389/fvets.2021.650143 (free; tells of the 158 households, Turner 1991, and of Mertens 1991, which I didn't read). Ramos and others, Physiology & Behavior 122, 2013, 72–75, 10.1016/j.physbeh.2013.08.028 (abstract).*

## 30. Foxes, mice, squirrels, monkeys and rats: what does it cost you to be here?

Most animals so far were asked in a cage, a tank or a stable. This is a question for wild ones, at home, and nobody has to catch them or even see them.

**Asked how.** Hide a weighed amount of food in a tray of sand and go away. At first the food is quickly found, then every bit takes longer, and at some point the animal decides that the next bit is not worth staying for. Afterwards you sift the sand and weigh what is left. If more is left in the open than under a bush, then being out there costs something, and the difference is the price in grams. The idea is Joel Brown's, from 1988. The paper is not free, so I know it only from the others.

**What they did.**
- **Red foxes** in Israel, three of them, and these in enclosures. There were two buckets of sand with 130 g of dog food each. Nails stood round one with their points up, and razor wire lay in it. Round the other the nails were hammered in and the wire was smooth. With a plate of food beside them they left about 110 g in the dangerous bucket and 73 in the other. After two days without food it was 81 and 34. No fox was hurt.
- **Mice and other small rodents** in Eswatini, seven kinds. Of 40 ml of millet a day they ate about 21 under a shrub, 5 at its edge and 1 out in the grass. In the grass it made no difference whether the shrub was half a metre away or three.
- **Ground squirrels** in a Californian park, about a hundred plates in a grid. The farther from the nearest burrow, the more was left. In 2019 *less* was left where most people and dogs came. In 2020, the first year of the pandemic, more was left where the birds of prey were.
- **Samango monkeys** in South Africa, with bowls of peanuts hung in 16 trees at four heights. Most was left near the ground. In an earlier study of two other groups they left less when the people who follow them were there, and for one of the groups the ground was then no worse than the tree (abstract only).
- **Rats** on farms in Swaziland, as Eswatini was then called, with 50 peanuts in a box of sand. Where there were cats *and* dogs they ate fewer. With only cats or only dogs no difference could be shown.

**What the authors say.** Danger has a price, and animals weigh it against hunger, also the danger of hurting oneself. People can be a shield, because hawks and leopards keep away from them.

**What I found** (`checks/foxnails.py`, `checks/ratsathome.py`).
- **Is it fear, or is it only tedious?** Whoever has to dig round razor wire digs more slowly, and who digs slowly gives up sooner, without any fear. The authors have thought of it: the same length of wire lay in both buckets, and on film the fox went about the sharp one with more care, so they take the slowness itself for caution. Whether being there costs something on top of that can be told like this: how much was the fox still finding per second when it left? If the bucket is only tedious, it leaves both at the same rate. If being there costs something, it leaves while it is still finding more. The paper prints these rates: less per second in the dangerous bucket. It says so, but not that this speaks against its own theory. And the printed rates can't be right. By the paper's own curves they would mean that the fox left after about a minute and a half with 3 or 4 g eaten, and on average 40 to 96 g were eaten. The methods say how it came about: the grams left were put into the formula where the seconds belong.
- **And the right number?** With the average amounts from its chart I get 0.015 g a second for the harmless bucket and 0.024 for the dangerous one, and about 0 and 0.021 for the very hungry. That would be the evidence the authors were looking for. But the averages are of three foxes and the curves of one, the one that was filmed. At the end of its own longest visits it was finding next to nothing in either bucket. So the question stays open. Three foxes are also few. The authors give reasons of ethics and technique for that. They had predicted the direction and tested only in that one (P = 0.03, and they say so). In both it would be 0.064. In the filmed visits of the one fox it came out the same again, tested both ways (P = 0.01 or less).
- **Left behind, or never visited?** Under the shrub 21 ml were eaten and in the grass 1, but the cameras also counted 87 minutes of visits against 3.5. For each minute they ate about the same everywhere, a quarter to a third of a millilitre. So what was eaten says how long somebody was there, and no more. Whether many came and soon left, or hardly anybody came, the two numbers don't show.
- **With cats and dogs there may simply be fewer rats.** There were fewer footprints on those farms too, on all 40 and in both seasons. That part is firm. (They write that these are only things that go together, and that it wants an experiment.) For the nuts the result is thinner than it sounds. Of the farms where any nuts were taken at all, five had both and six had neither, with 15 and 36 nuts eaten a night. By my test, on the four of five nights that are published, that is P = 0.07. The column of the published table that is called "giving-up density", which means what is left, seems to hold what was *eaten*. On the twelve nights with a 0 there were hardly any footprints, and on those with 45 to 50 they covered two thirds of the tile beside the box. The text mixes the two as well. The density is "higher" with cats and dogs, and then it is 8 nuts instead of 30.
- **The monkeys gave two answers.** They came more often to the trees in the forest than to those in the gardens, but in the forest they left a little *more*, above all near the ground. The authors take the visits as the preference and call the forest safer. By the nuts it would be the garden. They say themselves that the two don't agree, and have several explanations: whoever has dared to go in eats up, the monkeys have got used to the gardens, or they move about less there. That may be so. But then what is left is not only the price of danger, and one has to know the place to read it.
- **More afraid in the lockdown?** So says the paper on the squirrels in its last paragraph. Its summary says less: more afraid of birds of prey. On the whole they were not, and the paper prints that too: on average 2.31 g were left in 2019 and 2.20 g in 2020, and the visits in 2020 were longer. What changed is *where* they left more. One year stands against one other year, and in the second there were also twice as many squirrels about.
- **Less was left where there were more rattlesnakes,** too. The authors don't say that snakes calm them. Perhaps, they write, both look for the shelter that people give. It is a good reminder that the grams never tell the reason.

**How far I trust it.** That a place has a price for an animal: well. That a hungry one pays more was asked with trays only of the three foxes, and by the paper they behaved alike. The samango monkeys were followed for a year, and only in winter, when food is short, did they spend more than a third of their time on the ground. That fits, but a winter changes more than hunger. That the price can be read off in grams: only if somebody also noted who came, how often and for how long. The squirrels' people did that best, with 241 animals they could tell apart. As a question I like it very much. It needs no cage and no lever, only a few days to get used to a tray, and the animal need not notice that it was asked.

*Berger-Tal, Mukherjee, Kotler, Brown, Behavioral Ecology and Sociobiology 63, 2009, 1821–1827, 10.1007/s00265-009-0809-3. Loggins, Shrader, Monadjem, McCleery, Scientific Reports 9, 2019, 16857, 10.1038/s41598-019-53071-y. Ortiz-Jimenez and others, Ecology 106, 2025, e4499, 10.1002/ecy.4499. Nowak, Wimberger, Richards, Hill, le Roux, International Journal of Primatology 38, 2017, 194–206, 10.1007/s10764-016-9913-1. Mahlaba, Monadjem, McCleery, Belmain, PLoS One 12, 2017, e0171593, 10.1371/journal.pone.0171593 (table S1). All five free and read. Nowak, le Roux, Richards, Scheijen, Hill, Behavioral Ecology 25, 2014, 1199–1204, 10.1093/beheco/aru110 (abstract). Brown 1988, Behavioral Ecology and Sociobiology 22, not read.*
