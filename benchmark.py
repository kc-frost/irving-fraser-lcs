# benchmark.py
# Tests CPU times of the baseline and threshold algorithms

import time
import argparse
import generator as gen
import baseline as b
import threshold as t
import threshold_dc as tdc
import traceback as tb

def run_threshold(A: str, B: str, C: str):
    # table building is included so the timing stays fair
    alphabet = set(A) | set(B) | set(C)
    NB = t.build_occurrence_table(B, alphabet)
    NC = t.build_occurrence_table(C, alphabet)
    return t.threshold(A, NB, NC)

# name -> function, so adding another algorithm later is one line
ALGORITHMS = {
    'DP': b.baseline,
    'Threshold': run_threshold,
    'Thresh+D&C': tdc.lcs_string,

}

def benchmark(A: str, B: str, C: str):
    results = {}
    for name, func in ALGORITHMS.items():
        start = time.process_time()
        func(A, B, C)
        results[name] = time.process_time() - start

    return results

def benchmark_average(alphabet_size, lcs, trials, n, seed=None, dp_max=None):
    # DP gets very slow and memory hungry as n grows, so it can be skipped above a size limit
    skip = {'DP'} if dp_max is not None and n > dp_max else set()
    totals = {name: 0.0 for name in ALGORITHMS if name not in skip}
    totals = {name: 0.0 for name in ALGORITHMS}

    for trial in range(trials):
        # each trial now gets its own seed (base seed + trial num.), so that the trials
        # differ from one another but a rerun with the same base seed gives the same strings
        trial_seed = None if seed is None else seed + trial
        A, B, C = gen.generate_strings(n, alphabet_size, lcs, trial_seed)
        results = benchmark(A, B, C)


        # add this trial's times to the running totals
        for name in ALGORITHMS:
            totals[name] += results[name]
        if (args.b):
            tb.traceback(A,B,C)

    print(f"{'String lengths':^40}")
    print(f"{'Algorithm':<10} {n:>5}")
    print("-" * 80)

    for name in ALGORITHMS:
        if name in skip:
            print(f"{name:<12} {'skipped':>10}")
        else:
            print(f"{name:<12} {totals[name]/trials:>10.6f}")

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('-a', '--alphabet', type=int, metavar="S", choices=range(1, 27), default=4, help="Alphabet size")
    ap.add_argument('-n', type=int, default=100, help="Length of the strings")
    ap.add_argument('--lcs', type=int, metavar="PERCENT", default=90, choices=range(0, 101), help='LCS percentage between the strings')
    ap.add_argument('-t', '--trials', type=int, default=3, help="How many sets to average")
    # ap.add_argument('--w', '--num_words', help="Number of words to generate")
    ap.add_argument('-s', '--seed', type=int, default=None, help="Provide seed for reproducible strings")
    ap.add_argument('--dp-max', type=int, default=None, metavar="N", help="Skip the DP baseline when n is larger than N")
    ap.add_argument('-b', default=False,help="Output performed operations for every set of strings for 3-dimensional LCS in terminal")

    args = ap.parse_args()

    benchmark_average(args.alphabet, args.lcs, args.trials, args.n, args.seed)