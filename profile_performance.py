#!/usr/bin/env python3
"""
Performance profiling script for Card Game Deck Optimizer
Profiles the main functions to identify bottlenecks
"""

import cProfile
import pstats
import io
from pstats import SortKey
import copy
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

def profile_eval_deck_basic():
    """Profile eval_deck with basic test data"""
    print("\n" + "="*80)
    print("PROFILING: eval_deck() with BASIC test data")
    print("="*80)

    deckInstr = copy.deepcopy(main.testData["basic"]["deckInstr"])
    evalDataArray = main.testData["basic"]["evalDataArray"]

    profiler = cProfile.Profile()
    profiler.enable()

    result = main.eval_deck(deckInstr, evalDataArray)

    profiler.disable()

    # Print results
    s = io.StringIO()
    stats = pstats.Stats(profiler, stream=s)
    stats.strip_dirs()
    stats.sort_stats(SortKey.CUMULATIVE)
    stats.print_stats(30)  # Top 30 functions
    print(s.getvalue())

    print(f"\nResult: {result}")
    return stats

def profile_eval_deck_advanced():
    """Profile eval_deck with advanced test data"""
    print("\n" + "="*80)
    print("PROFILING: eval_deck() with ADVANCED test data")
    print("="*80)

    deckInstr = copy.deepcopy(main.testData["advanced"]["deckInstr"])
    evalDataArray = main.testData["advanced"]["evalDataArray"]

    profiler = cProfile.Profile()
    profiler.enable()

    result = main.eval_deck(deckInstr, evalDataArray)

    profiler.disable()

    # Print results
    s = io.StringIO()
    stats = pstats.Stats(profiler, stream=s)
    stats.strip_dirs()
    stats.sort_stats(SortKey.CUMULATIVE)
    stats.print_stats(30)  # Top 30 functions
    print(s.getvalue())

    print(f"\nResult: {result}")
    return stats

def profile_eval_deck_dragonmaids():
    """Profile eval_deck with realistic Dragonmaids deck data"""
    print("\n" + "="*80)
    print("PROFILING: eval_deck() with DRAGONMAIDS test data (realistic deck)")
    print("="*80)

    deckInstr = copy.deepcopy(main.testData["2021 Dragonmaids"]["deckInstr"])
    evalDataArray = main.testData["2021 Dragonmaids"]["evalDataArray"]

    profiler = cProfile.Profile()
    profiler.enable()

    result = main.eval_deck(deckInstr, evalDataArray)

    profiler.disable()

    # Print results
    s = io.StringIO()
    stats = pstats.Stats(profiler, stream=s)
    stats.strip_dirs()
    stats.sort_stats(SortKey.CUMULATIVE)
    stats.print_stats(30)  # Top 30 functions
    print(s.getvalue())

    print(f"\nResult: {result}")
    return stats

def profile_optimize_basic():
    """Profile optimize() with basic test data - WARNING: This will take time!"""
    print("\n" + "="*80)
    print("PROFILING: optimize() with BASIC test data")
    print("WARNING: This may take several minutes!")
    print("="*80)

    deckInstr = copy.deepcopy(main.testData["basic"]["deckInstr"])
    evalDataArray = main.testData["basic"]["evalDataArray"]

    profiler = cProfile.Profile()
    profiler.enable()

    result = main.optimize(deckInstr, evalDataArray)

    profiler.disable()

    # Print results
    s = io.StringIO()
    stats = pstats.Stats(profiler, stream=s)
    stats.strip_dirs()
    stats.sort_stats(SortKey.CUMULATIVE)
    stats.print_stats(30)  # Top 30 functions
    print(s.getvalue())

    print(f"\nBest deck: {result}")
    return stats

if __name__ == "__main__":
    print("Card Game Deck Optimizer - Performance Profiling")
    print("This will profile the main functions to identify bottlenecks\n")

    # Profile eval_deck with different test cases
    profile_eval_deck_basic()
    profile_eval_deck_advanced()
    profile_eval_deck_dragonmaids()

    # Ask before running optimize (it's slow)
    print("\n" + "="*80)
    response = input("\nProfile optimize() function? This may take several minutes (y/N): ")
    if response.lower() == 'y':
        profile_optimize_basic()
    else:
        print("Skipping optimize() profiling")

    print("\n" + "="*80)
    print("PROFILING COMPLETE")
    print("="*80)
