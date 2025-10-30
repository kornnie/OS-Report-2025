#!/usr/bin/env python3
"""
Parallel Integer Factorization Program
Student ID: 6610505314
Course: Operating Systems 2025

This program demonstrates parallel factorization using Python's multiprocessing.
It implements Trial Division algorithm with parallel processing capabilities.
"""

import multiprocessing as mp
import time
import math
import sys
from typing import List, Tuple
import os

def trial_division_range(args: Tuple[int, int, int]) -> List[int]:
    """
    Find factors of n in a given range [start, end).
    
    Args:
        args: Tuple of (n, start, end)
    
    Returns:
        List of factors found in this range
    """
    n, start, end = args
    factors = []
    
    # Adjust start to be odd if > 2
    if start == 2:
        if n % 2 == 0:
            factors.append(2)
        start = 3
    elif start % 2 == 0:
        start += 1
    
    # Check odd numbers only
    for i in range(start, min(end, int(math.sqrt(n)) + 1), 2):
        if n % i == 0:
            factors.append(i)
            # Add the complementary factor if different
            complement = n // i
            if complement != i and complement not in factors:
                factors.append(complement)
    
    return factors

def factorize_parallel(n: int, num_processes: int = 1) -> Tuple[List[int], float, dict]:
    """
    Factorize number n using parallel processing.
    
    Args:
        n: Number to factorize
        num_processes: Number of parallel processes to use
    
    Returns:
        Tuple of (factors_list, execution_time, memory_info)
    """
    start_time = time.time()
    
    # Handle special cases
    if n < 2:
        return ([], time.time() - start_time, {})
    
    if n == 2:
        return ([2], time.time() - start_time, {})
    
    # Check if n is even first
    factors = []
    if n % 2 == 0:
        factors.append(2)
        while n % 2 == 0:
            n = n // 2
    
    # If n became 1, return
    if n == 1:
        return (factors, time.time() - start_time, {})
    
    # Calculate search range
    sqrt_n = int(math.sqrt(n)) + 1
    
    if num_processes == 1:
        # Serial execution
        additional_factors = trial_division_range((n, 3, sqrt_n))
        factors.extend(additional_factors)
    else:
        # Parallel execution
        # Divide the search space among processes
        range_size = (sqrt_n - 3) // num_processes + 1
        ranges = []
        
        for i in range(num_processes):
            start = 3 + i * range_size
            end = min(3 + (i + 1) * range_size, sqrt_n)
            if start < end:
                ranges.append((n, start, end))
        
        # Create process pool and distribute work
        with mp.Pool(processes=num_processes) as pool:
            results = pool.map(trial_division_range, ranges)
        
        # Combine results
        for result in results:
            factors.extend(result)
    
    # Remove duplicates and sort
    factors = sorted(list(set(factors)))
    
    # If no factors found, n is prime
    if len(factors) == 0 or (len(factors) == 1 and factors[0] == 2):
        if n > 1:
            factors.append(n)
    
    end_time = time.time()
    execution_time = end_time - start_time
    
    # Get memory info
    process = mp.current_process()
    memory_info = {
        'rss': 0,  # Will be measured externally
        'process_count': num_processes
    }
    
    return (factors, execution_time, memory_info)

def benchmark(n: int, max_processes: int = 8, output_file: str = None):
    """
    Benchmark factorization with different numbers of processes.
    
    Args:
        n: Number to factorize
        max_processes: Maximum number of processes to test
        output_file: File to write results (optional)
    """
    print(f"\n{'='*70}")
    print(f"Benchmarking Factorization of n = {n:,}")
    print(f"{'='*70}\n")
    
    results = []
    baseline_time = None
    
    for num_proc in range(1, max_processes + 1):
        print(f"Testing with {num_proc} process(es)...", end=" ", flush=True)
        
        factors, exec_time, mem_info = factorize_parallel(n, num_proc)
        
        if num_proc == 1:
            baseline_time = exec_time
            speedup = 1.0
            efficiency = 1.0
        else:
            speedup = baseline_time / exec_time if exec_time > 0 else 0
            efficiency = speedup / num_proc
        
        results.append({
            'processes': num_proc,
            'time': exec_time,
            'speedup': speedup,
            'efficiency': efficiency,
            'factors_count': len(factors)
        })
        
        print(f"Time: {exec_time:.4f}s, Speedup: {speedup:.2f}x, Efficiency: {efficiency:.2%}")
    
    print(f"\n{'='*70}")
    print(f"First 10 factors found: {factors[:10] if len(factors) > 10 else factors}")
    print(f"Total factors: {len(factors)}")
    print(f"{'='*70}\n")
    
    # Write results to file if specified
    if output_file:
        with open(output_file, 'w') as f:
            f.write(f"n,processes,time,speedup,efficiency\n")
            for r in results:
                f.write(f"{n},{r['processes']},{r['time']:.6f},{r['speedup']:.4f},{r['efficiency']:.4f}\n")
        print(f"Results written to {output_file}")
    
    return results

def calculate_amdahl_params(results: List[dict]) -> Tuple[float, float]:
    """
    Calculate parallel and serial fractions using Amdahl's Law.
    Based on measured speedup data.
    
    Amdahl's Law: Speedup = 1 / (s + p/n)
    where s = serial fraction, p = parallel fraction, n = number of processors
    """
    if len(results) < 2:
        return 0.0, 1.0
    
    # Use speedup data to estimate fractions
    # From 1 process to 2 processes
    s_2 = results[1]['speedup'] if len(results) > 1 else 1.0
    
    # Solve for s (serial fraction): Speedup(2) = 1 / (s + p/2)
    # where p = 1 - s
    # Speedup(2) = 1 / (s + (1-s)/2) = 1 / ((2s + 1 - s)/2) = 2 / (s + 1)
    # s + 1 = 2 / Speedup(2)
    # s = 2/Speedup(2) - 1
    
    serial_fraction = max(0.0, min(1.0, 2.0/s_2 - 1.0))
    parallel_fraction = 1.0 - serial_fraction
    
    return serial_fraction, parallel_fraction

def main():
    """Main function to run benchmarks."""
    
    # Test cases with different sizes
    test_cases = [
        (100007, "small number (6 digits)"),
        (10000019, "medium number (8 digits)"),
        (1000000007, "large number (10 digits)"),
        (999999999989, "very large number (12 digits)"),
    ]
    
    max_proc = min(8, mp.cpu_count())
    
    print(f"System Information:")
    print(f"  CPU Count: {mp.cpu_count()}")
    print(f"  Testing up to {max_proc} processes")
    print(f"  Algorithm: Trial Division with Parallel Range Splitting\n")
    
    all_results = {}
    
    for n, description in test_cases:
        print(f"\n\nTest Case: {description}")
        results = benchmark(n, max_proc, f"results_{n}.csv")
        all_results[n] = results
        
        # Calculate Amdahl parameters
        serial, parallel = calculate_amdahl_params(results)
        print(f"\nAmdahl's Law Analysis:")
        print(f"  Serial Fraction (s): {serial:.2%}")
        print(f"  Parallel Fraction (p): {parallel:.2%}")
        print(f"  Theoretical Max Speedup: {1/serial:.2f}x" if serial > 0 else "  Theoretical Max Speedup: Infinite")
        
        time.sleep(1)  # Brief pause between tests
    
    print("\n" + "="*70)
    print("All benchmarks completed!")
    print("="*70)

if __name__ == "__main__":
    # Ensure proper multiprocessing behavior on all platforms
    mp.set_start_method('spawn', force=True)
    
    if len(sys.argv) > 1:
        # Custom number to factorize
        try:
            n = int(sys.argv[1])
            max_proc = int(sys.argv[2]) if len(sys.argv) > 2 else mp.cpu_count()
            results = benchmark(n, max_proc, f"results_{n}.csv")

            serial, parallel = calculate_amdahl_params(results)
            print(f"\nAmdahl's Law Analysis:")
            print(f"  Serial Fraction (s): {serial:.2%}")
            print(f"  Parallel Fraction (p): {parallel:.2%}")
            print(f"  Theoretical Max Speedup: {1/serial:.2f}x" if serial > 0 else "  Theoretical Max Speedup: Infinite")
            print("\n" + "="*70)
            
        except ValueError:
            print("Usage: python parallel.py [number] [max_processes]")
            sys.exit(1)
    else:
        # Run full benchmark suite
        main()
