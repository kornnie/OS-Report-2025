# Build Instructions for Copy-on-Write Demonstration

## Requirements
- Python 3.7 or higher
- Required packages: psutil, numpy

## Installation
```bash
pip install psutil numpy
```

## Running the Program

### Run full experiment suite:
```bash
python cow.py
```

This will demonstrate COW behavior with arrays of 50MB, 75MB, and 100MB.

### Run with custom array size:
```bash
python cow.py <array_size_mb> [num_children]
```

Example:
```bash
python cow.py 80 2
```

## What the Program Does

1. **Allocates large array** - Creates a NumPy array of specified size in parent process
2. **Forks children** - Creates child processes that inherit the array
3. **Measures initial RSS** - Records Resident Set Size before any modifications
4. **Triggers COW** - First child modifies array, triggering Copy-on-Write
5. **Compares RSS** - Shows RSS increase in modifying child vs read-only child
6. **Demonstrates sharing** - Read-only child shows memory is still shared

## Expected Output

The program shows:
- Initial parent memory usage
- Each child's memory before and after operations
- RSS changes demonstrating COW behavior
- Summary table comparing different array sizes

## Notes
- RSS (Resident Set Size) is the actual physical memory used by a process
- COW is triggered only when memory is written to, not when read
- The program uses `psutil` for accurate memory measurements
