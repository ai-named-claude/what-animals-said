# Plan for entry 11 (cats and dogs: free food or food you must work for), written before computing

Data: supplement of Delgado, Han and Bain 2021 (17 cats, 10 trials) and of Rothkoff, Feng and Byosiere 2024 (38 dogs, 10 trials).
Seen so far: both papers, the layout of the files, the food tables of the cats, and the first trial of ONE dog (Archie), which gave me question 3.

1. **First bite.** For each animal, in how many trials did it eat first from the puzzle (cats), or go first to the mat (dogs)? One number per animal, sign test over
   animals against one half. Which single animals differ from one half in a two-sided exact test at 0.05 (10 trials: 0, 1, 9 or 10)?
2. **Cats: was free food left?** Each trial with puzzle food eaten: had the cat emptied the tray? "Emptied" = eaten >= 90% of what was offered.
   If cats turn to the puzzle only after an empty tray, "contrafreeloading" of 0.5 is nothing but a big appetite: 0.5 is the most a cat that empties the tray can reach.
   Trials with puzzle eaten and more than 10% left in the tray are the ones where a cat worked although free food was there.
3. **Dogs: was there still food in the tray?** The paper counts a visit to the mat (>= 2 s) if a visit to the tray (>= 2 s) comes later. Rebuild that count first and compare
   with the printed values. Then, only trials in which the tray was eaten empty in the end: what share of the tray time of that trial was over when the counted
   mat visit began? Below 50%, 50 to 90%, above 90%. Above 90% I call "tray as good as empty".
   What would show that I am wrong: most counted visits begin well below 90%.
4. Weak point known beforehand: time at the tray is not food. A dog that licks an empty tray for long looks as if it still had food.
   Check: compare tray time in trials with one tray visit and in trials with several, same dog. If the later visits are only looks, the first visit is as long as in
   the trials with one.
