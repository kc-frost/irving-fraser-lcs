# benchmark.py
# Tests CPU times of the baseline and threshold algorithms

import time
import argparse
import generator as gen
import baseline as b
import threshold as t

def benchmark(A: str, B: str, C: str):
    n = len(A) # assumption: len(A) == len(B) == len(C)

    # baseline testing
    base_start = time.process_time()
    b.baseline(A, B, C)
    base_end = time.process_time()

    # threshold testing
    thresh_start = time.process_time()
    alphabet = set(A) | set(B) | set(C)
    NB = t.build_occurrence_table(B, alphabet)
    NC = t.build_occurrence_table(C, alphabet)
    t.threshold(A, NB, NC)
    thresh_end = time.process_time()

    return {'n': n, 'dp': base_end-base_start, 'threshold': thresh_end-thresh_start}

def benchmark_average(alphabet_size, lcs, trials, n, seed=None):
    dp_avg = 0.0
    thresh_avg = 0.0
    for _ in range(trials):
        A, B, C = gen.generate_strings(n, alphabet_size, lcs, seed)
        results = benchmark(A, B, C)

        dp_avg += results['dp']
        thresh_avg += results['threshold']

    print(f"{'String lengths':^40}")
    print(f"{'Algorithm':<10} {n:>5}")
    print("-" * 80)

    print(f"{'DP':<10} {dp_avg/trials:>10.6f}")
    print(f"{'Threshold':<10} {thresh_avg/trials:>10.6f}")

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('-a', '--alphabet', type=int, metavar="S", choices=range(1, 27), default=4, help="Alphabet size")
    ap.add_argument('-n', type=int, default=100, help="Length of the strings")
    ap.add_argument('--lcs', type=int, metavar="PERCENT", default=90, choices=range(0, 101), help='LCS percentage between the strings')
    ap.add_argument('-t', '--trials', type=int, default=3, help="How many sets to average")
    # ap.add_argument('--w', '--num_words', help="Number of words to generate")
    ap.add_argument('-s', '--seed', type=int, default=None, help="Provide seed for reproducible strings")

    args = ap.parse_args()

    benchmark_average(args.alphabet, args.lcs, args.trials, args.n, args.seed)