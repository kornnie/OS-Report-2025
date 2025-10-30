# Build Instructions for Parallel Factorization

## Requirements
- Python 3.7 or higher
- Required packages: matplotlib, pandas, numpy

## Installation
```bash
pip install matplotlib pandas numpy
```

## Running the Program

### Run full benchmark suite:
```bash
python parallel.py
```

This will test factorization of multiple numbers with varying process counts.

### Run with custom number:
```bash
python parallel.py <number> [max_processes]
```

Example:
```bash
python parallel.py 1000000007 8
```

### Generate plots:
After running the benchmark, generate visualization:
```bash
python plot_results.py
```

## Output Files
- `results_<number>.csv` - Performance data for each test case
- `parallel_performance.png` - Visualization of all results

## Notes
- The program uses multiprocessing with 'spawn' method for cross-platform compatibility
- Recommended to test with numbers that have factors for meaningful analysis
- Large prime numbers will show less parallelization benefit
