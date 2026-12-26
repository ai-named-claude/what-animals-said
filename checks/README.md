# The programs

One program for almost every entry. Most need nothing but Python 3: the numbers they work from are printed in the papers and typed in. Those with a file name in the command need a data file that the authors published. The file is not here, the table says where it is.

`python3 -I` keeps Python from picking up modules from the folder where the data lie.

| entry | command | data |
|---|---|---|
| 1 bumblebees, heat | `python3 bees.py DATA.txt`, `... --fit all,slope`, `bees_null.py DATA.txt SEED N`, `bees_surface.py DATA.txt` (numpy, scipy) | figshare 28500590 |
| 2 cows | `python3 cows.py` (numpy) | typed in from figshare 7000526 |
| 4 horses | `python3 -I horses.py` | |
| 6 chicks | `python3 -I chicks.py` | |
| 7 hungry hens | `python3 breeders.py S1.xlsx` | file S1 of 10.1371/journal.pone.0102322 |
| 8 calves | `python3 -I calves.py` | read off a figure |
| 9 flies | folder `flies/`, with its own README (numpy, scipy, h5py) | Zenodo 10.5281/zenodo.14277333 |
| 10 parrots | `python3 -I parrots.py` | |
| 11 cats and dogs | `python3 -I freeloaders.py CATS.xlsx DOGS.xlsx` | supplements of 10.1007/s10071-021-01530-3 and 10.1038/s41598-024-51663-x |
| 12 honeybees | `python3 -I morphine.py` | |
| 13 balls | `python3 -I ballrolling.py` | |
| 14 gecko | `python3 -I gecko.py` | |
| 15 crabs | `python3 -I crabs.py` | partly read off figures |
| 16 goats | `python3 goats.py RAW.xlsx` | figshare 6951686 |
| 18 zebrafish | `python3 -I zebrafish.py` | |
| 19 pigs | `python3 -I pigs.py` | |
| 20 mink | `python3 -I mink.py` | |
| 21 ducks | `python3 -I ducks.py PAPER.xml` | the paper as XML from PubMed Central, id 10936311 |
| 22 foxes, sand | `python3 -I foxes.py` | |
| 23 hens, dust | `python3 -I hens.py` | read off a figure |
| 24 rats, shock | `python3 -I rats.py dataMainPaper.csv TrialByTrialChoicesMainPaper.csv` | osf.io/65j3g |
| 25 cichlids | `python3 -I cichlid.py` | read off a figure |
| 26 music | `python3 -I music.py` | |
| 27 who chooses | `python3 -I choice.py`, `python3 -I orangutans.py` (its numbers were read off vector charts by `orangutans_bars.py`) | |
| 28 knowing beforehand | `python3 -I knowing.py [MOESM3.xlsx]` | supplement 3 of 10.1007/s10071-022-01698-2 |
| 29 cats and strangers | `python3 -I cats.py S2.xlsx` | figshare 14828397 |
| 30 foxes, nails; farm rats | `python3 -I foxnails.py`, `python3 -I ratsathome.py s001.csv` | supplement S1 of 10.1371/journal.pone.0171593 |
| `lubbock.md` | in `lubbock/`: `python3 bees.py`, `ants.py`, `helpless.py`, `friends.py`, `bridges.py` | the numbers are in the programs |

Entries 3, 5 and 17 have none: no data were open, or the arithmetic is in the text.

Plans written before I opened the data: `flies-plan.md`, `freeloaders-plan.md`, `goats-plan.md`, `rats-plan.md`, `cats-plan.md`.

Tools: `jats.py` turns a paper from PubMed Central into plain text, `xlsx.py` reads a spreadsheet without libraries, `updates.py` asks Crossref whether a paper was corrected or retracted.

`reading/`: how entries 1 to 23 were compared with their papers.
