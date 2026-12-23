# Entry 9: flies on two discs that turn in turn

Data: `doubleCaro_61_48h.mat`, 1.4 GB, Zenodo 10.5281/zenodo.14277333, md5 2e789683b965f59f3bc41fbd47c3d43c (CC BY 4.0). It is a MATLAB object
stored in HDF5; `extract.py` finds the fields by their position, and stops if they are not where it expects them. What I planned before
looking, and what I changed on the way: `../flies-plan.md`. Needs numpy, scipy and h5py; about two minutes and 4 GB with 8 processes.

    export FLIES=folder OPENBLAS_NUM_THREADS=1      # an empty folder, 504 MB
    python3 extract.py doubleCaro_61_48h.mat        # one file for each fly, and meta.json
    python3 base.py                                 # share of disc time on the turning disc, both circles
    python3 visits.py && python3 table.py           # visits, starts and stops, single flies, the authors' measure
    python3 approach.py; python3 switches.py        # where a fly goes from outside, and from disc to disc
    python3 walking.py                              # are the flies that stay frozen?
    python3 batch.py                                # does recording rig, date or order in the file explain the differences?
    python3 second.py                               # the headline numbers again, written separately and in another way
