#!/usr/bin/env python3
"""
Benchmarking script for Card Game Deck Optimizer
Times different functions and test cases to measure performance
"""

import timeit
import copy
import time
from statistics import mean, stdev
import sys
import os

# Add current directory to path and load main file
sys.path.insert(0, '/home/user/Card-Game-Deck-Optimizer')

# Read and execute the main file to get its functions
with open('/home/user/Card-Game-Deck-Optimizer/main', 'r') as f:
    main_code = f.read()

# Create a module namespace
main = type(sys)('main')
exec(main_code, main.__dict__)
sys.modules['main'] = main

def benchmark_function(func, number=1, repeat=3, **kwargs):
    """
    Benchmark a function with multiple runs
    Returns timing statistics
    """
    print(f"\nBenchmarking: {func.__name__}")
    print(f"  Runs per trial: {number}")
    print(f"  Trials: {repeat}")

    # Warm up
    func(**kwargs)

    # Time it
    times = []
    for i in range(repeat):
        start = time.perf_counter()
        for _ in range(number):
            result = func(**kwargs)
        end = time.perf_counter()
        elapsed = (end - start) / number
        times.append(elapsed)
        print(f"  Trial {i+1}: {elapsed:.4f}s")

    avg = mean(times)
    std = stdev(times) if len(times) > 1 else 0

    print(f"  Average: {avg:.4f}s ± {std:.4f}s")
    return {"avg": avg, "std": std, "times": times, "result": result}

def bench_eval_deck_basic():
    """Benchmark eval_deck with basic test data"""
    deckInstr = copy.deepcopy(main.testData["basic"]["deckInstr"])
    evalDataArray = main.testData["basic"]["evalDataArray"]
    return main.eval_deck(deckInstr, evalDataArray)

def bench_eval_deck_advanced():
    """Benchmark eval_deck with advanced test data"""
    deckInstr = copy.deepcopy(main.testData["advanced"]["deckInstr"])
    evalDataArray = main.testData["advanced"]["evalDataArray"]
    return main.eval_deck(deckInstr, evalDataArray)

def bench_eval_deck_dragonmaids():
    """Benchmark eval_deck with Dragonmaids deck"""
    deckInstr = copy.deepcopy(main.testData["2021 Dragonmaids"]["deckInstr"])
    evalDataArray = main.testData["2021 Dragonmaids"]["evalDataArray"]
    return main.eval_deck(deckInstr, evalDataArray)

def bench_format_evalData():
    """Benchmark format_evalData function"""
    evalData = copy.deepcopy(main.testData["2021 Dragonmaids"]["evalDataArray"][0])
    return main.format_evalData(evalData)

def bench_deck_constr():
    """Benchmark deck_constr function"""
    deckInstr = copy.deepcopy(main.testData["2021 Dragonmaids"]["deckInstr"])
    return main.deck_constr(deckInstr)

def bench_possible_changes_to_deck():
    """Benchmark possible_changes_to_deck function"""
    deckInstr = copy.deepcopy(main.testData["advanced"]["deckInstr"])
    main.add_defaults_to_deckInstr(deckInstr)
    return main.possible_changes_to_deck(deckInstr)

def compare_hand_representations():
    """Compare different ways of representing hands (current vs optimized)"""
    print("\n" + "="*80)
    print("COMPARING: Hand representation methods")
    print("="*80)

    # Create a test hand
    from collections import Counter
    hand = {"a": 2, "b": 1, "c": 2}

    # Method 1: Current (str conversion)
    def method_str():
        return str(hand) in {}

    # Method 2: Tuple of items
    def method_tuple():
        return tuple(sorted(hand.items())) in {}

    # Method 3: Frozenset (for hashable)
    def method_frozenset():
        return frozenset(hand.items()) in {}

    print("\nString conversion:")
    t1 = timeit.timeit(method_str, number=100000)
    print(f"  100k lookups: {t1:.4f}s")

    print("\nTuple of items:")
    t2 = timeit.timeit(method_tuple, number=100000)
    print(f"  100k lookups: {t2:.4f}s")
    print(f"  Speedup: {t1/t2:.2f}x")

    print("\nFrozenset:")
    t3 = timeit.timeit(method_frozenset, number=100000)
    print(f"  100k lookups: {t3:.4f}s")
    print(f"  Speedup: {t1/t3:.2f}x")

def analyze_combination_counts():
    """Show the number of combinations for different deck configurations"""
    print("\n" + "="*80)
    print("ANALYZING: Combination counts for test data")
    print("="*80)

    import math

    for test_name, test_data in main.testData.items():
        deckInstr = copy.deepcopy(test_data["deckInstr"])
        main.add_defaults_to_deckInstr(deckInstr)

        deck_size = deckInstr["extraInfo"]["deckSize"]
        hand_size = deckInstr["extraInfo"].get("handSize", 5)
        num_combs = math.comb(deck_size, hand_size)

        print(f"\n{test_name}:")
        print(f"  Deck size: {deck_size}")
        print(f"  Hand size: {hand_size}")
        print(f"  Total combinations: {num_combs:,}")
        print(f"  Unique cards: {len([k for k in deckInstr.keys() if k != 'extraInfo'])}")

if __name__ == "__main__":
    print("="*80)
    print("Card Game Deck Optimizer - Benchmarking")
    print("="*80)

    # First, analyze what we're dealing with
    analyze_combination_counts()

    # Compare hand representation methods
    compare_hand_representations()

    print("\n" + "="*80)
    print("BENCHMARKING: Main functions")
    print("="*80)

    # Benchmark individual functions (fast)
    results = {}

    print("\n--- Fast Operations ---")
    results["deck_constr"] = benchmark_function(bench_deck_constr, number=1000, repeat=3)
    results["format_evalData"] = benchmark_function(bench_format_evalData, number=100, repeat=3)
    results["possible_changes"] = benchmark_function(bench_possible_changes_to_deck, number=100, repeat=3)

    # Benchmark eval_deck (slower)
    print("\n--- eval_deck Operations ---")
    results["eval_deck_basic"] = benchmark_function(bench_eval_deck_basic, number=10, repeat=3)
    results["eval_deck_advanced"] = benchmark_function(bench_eval_deck_advanced, number=5, repeat=3)
    results["eval_deck_dragonmaids"] = benchmark_function(bench_eval_deck_dragonmaids, number=1, repeat=3)

    # Summary
    print("\n" + "="*80)
    print("SUMMARY")
    print("="*80)

    print("\nFunction timings:")
    for name, result in results.items():
        print(f"  {name:30s}: {result['avg']:.4f}s ± {result['std']:.4f}s")

    # Estimate optimize() time
    print("\n--- Optimization Time Estimates ---")
    if "eval_deck_basic" in results:
        basic_time = results["eval_deck_basic"]["avg"]
        # Rough estimate: optimize might call eval_deck 10-100 times
        print(f"  Basic optimize (estimated): {basic_time * 20:.1f}s - {basic_time * 100:.1f}s")

    if "eval_deck_dragonmaids" in results:
        dm_time = results["eval_deck_dragonmaids"]["avg"]
        print(f"  Dragonmaids optimize (estimated): {dm_time * 20:.1f}s - {dm_time * 100:.1f}s")

    print("\n" + "="*80)
    print("BENCHMARKING COMPLETE")
    print("="*80)
