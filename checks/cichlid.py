"""cichlid.py : entry 25. Reads the five dots of Figure 4 (logit scale) from their pixel heights in the 992 x 743 picture and turns them into percentages. Nothing to download.
Heights by eye from the picture, good to about 2 pixels (0.02 on the scale). Also: who did what, from supplementary table S6."""
import math
Y2, Y0, Ym2 = 69, 284, 496; val = lambda y: 2*(Y0-y)/(Y0-Y2) if y < Y0 else -2*(y-Y0)/(Ym2-Y0); pc = lambda v: 100/(1+math.exp(-v))
DOT = {"empty tank": (326, 292, 362), "mate": (66, 48, 116), "rival male": (389, 328, 439), "new female, alone": (185, 118, 257), "new female, mate in view": (425, 374, 442)}
for k, (y, hi, lo) in DOT.items(): print("%-26s %3.0f%%   interval %3.0f%% to %3.0f%%" % (k, pc(val(y)), pc(val(lo)), pc(val(hi))))
S6 = {"I1": "mrc", "I2": "c", "I3": "mbar", "I4": "bc", "I5": "cm", "I6": "a", "I7": "c", "I8": "c", "M1": "m", "S1": "mc", "S2": "m", "S3": "mcrba", "S4": "amrb", "S5": "armc", "S6": "cmr", "S7": "m", "S8": "m", "S10": "acbr",
      "S11": "brca", "S12": "rba", "S13": "ba", "S14": "r", "S15": "ab", "S16": "b"}   # m mate, c empty, r rival, a new female alone, b new female with the mate in view
print(len(S6), "males in the table;", {k: sum(k in v for v in S6.values()) for k in "mcrab"}, "experiments", sum(map(len, S6.values())))
print("both kinds of new female:", sum("a" in v and "b" in v for v in S6.values()), "; mate and rival:", sum("m" in v and "r" in v for v in S6.values()), "; mate and empty:", sum("m" in v and "c" in v for v in S6.values()))
