# OS Report 2025 - Operating Systems Project

**Student ID:** 6610505314  
**Course:** Operating Systems 2025  
**Submission Date:** October 2025

---

## ⚠️ Educational Purpose Notice

This project was created for educational purposes as part of the Operating Systems 2025 course at Kasetsart University. The code and implementations are for learning and demonstration purposes only and should not be used in production environments.

---

## Project Overview

This project implements **2 out of 3** required problems from the OS Report 2025 assignment:

1. ✅ **Parallel Programming** - Integer factorization using multiprocessing
2. ✅ **Copy-on-Write (COW)** - Demonstration of COW behavior in process forking
3. ❌ **Deadlocks** - Not implemented

---

## Project Structure

```
os_homework_6610505314
├── README.md                          # This file
├── report_6610505314.pdf              # Full project report
│
├── 1_parallel_6610505314              # Problem 1: Parallel Programming
│   ├── parallel.py                    # Main factorization program
│   ├── plot_results.py                # Visualization script
│   └── BUILD.md                       # Build/run instructions
│
└── 2_cow_6610505314                   # Problem 2: Copy-on-Write
    ├── cow.py                         # COW demonstration program
    └── BUILD.md                       # Build/run instructions
```

---

## Quick Start

### Prerequisites

Install required Python packages:

```bash
pip install numpy psutil matplotlib pandas
```

### Running Problem 1: Parallel Programming

```bash
cd 1_parallel_6610505314
python parallel.py                     # Run full benchmark suite
python plot_results.py                 # Generate performance graphs
```

### Running Problem 2: Copy-on-Write

```bash
cd 2_cow_6610505314
python cow.py                          # Run COW demonstrations
```

---

## Problem Summaries

### 1. Parallel Programming (Integer Factorization)

**Algorithm:** Trial Division with parallel range splitting

**Features:**
- Implements parallel factorization using Python multiprocessing
- Tests performance with 1-8 processes
- Benchmarks multiple number sizes (6 to 12 digits)
- Generates performance graphs showing:
  - Execution time vs number of processes
  - Speedup analysis
  - Parallel efficiency
  - Comparison with ideal speedup
- Calculates parallel vs serial fractions using Amdahl's Law

**Key Files:**
- `parallel.py` - Main implementation
- `plot_results.py` - Visualization
- `BUILD.md` - Detailed instructions

**Sample Usage:**
```bash
python parallel.py 1000000007 8        # Factorize specific number with 8 processes
```

### 2. Copy-on-Write (COW)

**Demonstrates:**
- Memory sharing between parent and child processes after fork
- COW triggering when child modifies memory
- RSS (Resident Set Size) changes
- Difference between read-only and write operations

**Features:**
- Creates large arrays (50-100 MB)
- Forks multiple child processes
- Measures RSS before and after modifications
- Compares modifying vs read-only children
- Tests multiple array sizes

**Key Files:**
- `cow.py` - Complete COW demonstration
- `BUILD.md` - Detailed instructions

**Sample Usage:**
```bash
python cow.py 75 2                     # Test with 75MB array, 2 children
```

---

## Implementation Details

### Parallel Programming

**Algorithm Choice:** Trial Division
- Simple to understand and implement
- Naturally parallelizable by range splitting
- Good for demonstrating parallel performance characteristics

**Parallelization Strategy:**
- Divide search range into equal chunks
- Each process searches its assigned range
- Results combined from all processes
- Special handling for even numbers and small factors

**Performance Analysis:**
- Measures execution time for each process count
- Calculates speedup relative to single-process baseline
- Computes parallel efficiency (speedup / num_processes)
- Uses Amdahl's Law to estimate serial vs parallel fractions

### Copy-on-Write

**Measurement Approach:**
- Uses `psutil` library for accurate memory measurements
- Tracks RSS (Resident Set Size) as primary metric
- Creates child processes using `multiprocessing`
- Implements both modifying and read-only children

**COW Triggering:**
- First child writes to array, triggering COW
- Second child only reads, maintaining shared memory
- Memory changes clearly demonstrate COW behavior
- Tests with multiple array sizes for comprehensive analysis

---

## System Requirements

- **Operating System:** Linux, macOS, or Windows
- **Python:** 3.7 or higher
- **RAM:** At least 2GB free for running experiments
- **CPU:** Multi-core processor recommended for parallel tests

---

## Testing Notes

### Parallel Programming
- Tested with numbers ranging from 6 to 12 digits
- Performance varies based on:
  - Number of factors
  - Whether number is prime
  - CPU architecture and core count
  - System load during testing

### Copy-on-Write
- Memory measurements may vary slightly between runs
- RSS includes both private and shared memory pages
- Background processes can affect measurements
- Results most accurate on idle system

---

## References

### Parallel Programming

- Amdahl, G. M. (1967). *Validity of the single processor approach to achieving large scale computing capabilities.*  
  In *Proceedings of the April 18–20, 1967, Spring Joint Computer Conference* (pp. 483–485). ACM.  
  https://doi.org/10.1145/1465482.1465560

- Python Software Foundation. (n.d.). *multiprocessing — Process-based parallelism.*  
  In *Python 3 Documentation.* Retrieved October 2025, from  
  https://docs.python.org/3/library/multiprocessing.html

- Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). MIT Press.  
  (Section on Integer Factorization and Trial Division)

### Copy-on-Write

- Tanenbaum, A. S., & Bos, H. (2014). *Modern Operating Systems* (4th ed.). Pearson Education.

- The Linux Foundation. (n.d.). *fork(2) — create a child process.*  
  In *Linux manual pages.* Retrieved October 2025, from  
  https://man7.org/linux/man-pages/man2/fork.2.html

- Love, R. (2010). *Linux Kernel Development* (3rd ed.). Addison-Wesley Professional.  
  (Chapter on Process Management and Memory Management)

---

## Known Limitations

### Parallel Programming
- Trial division is not the most efficient factorization algorithm for very large numbers
- Speedup limited by Amdahl's Law (serial fraction of code)
- Large prime numbers show minimal parallelization benefit
- Overhead of process creation can exceed benefits for small numbers

### Copy-on-Write
- Memory measurements include OS overhead and Python runtime
- Background processes can affect RSS measurements
- COW granularity depends on OS page size (typically 4KB)
- Python's garbage collector may affect measurements


---

## License

The code is provided under educational purposes only and should not be copied for other coursework. Created as part of coursework for Operating Systems 2025.

Copyright © Jurin Setsataworn 2025

---