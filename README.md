  # irving-fraser-lcs

a repository that attempts to extend [irving and fraser's paper](https://doi.org/10.1007/3-540-56024-6_18) by applying time-space tradeoffs to the thresh algorithm

**How To Use**

    In Command-Line within the project directory:
        Baseline, Threshold, Threshold_DC
            Enter three words seperated by spaces after calling the file
            Example input:
               python3 baseline.py word wory wosd
        Generator:
            Arguments:
                N - Number of characters (>0)
                S - Alphabet Size (1-26)
                LCS -  LCS% (number between 0-100)
            Optionals:
                --seed - int representing the seed.
            Example input:
                generator.py 2 3 3 --seed 12321312
        Benchmark:
            Arguments:
                -a - Alphabet Size (1-26)
                -n - String Length (int)
                --lcs - LCS% (number between 0-100) 
                -t or --trials - How many sets to average (int)
                -s or --seed - Provide seed for reproducible strings (int)
                --dp-max - Skip the DP baseline when n is larger than N (int)
                -b- Output performed operations for every set of strings for 3-dimensional LCS in terminal(True/False)
            Example input:
                python3 benchmark.py -a 12 -n 3 --lcs 4 --t 3 --s 54 --dp-max 5 -b True
        