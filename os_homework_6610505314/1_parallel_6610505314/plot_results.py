#!/usr/bin/env python3
"""
Plotting Script for Parallel Factorization Results
Student ID: 6610505314
"""

import matplotlib.pyplot as plt
import pandas as pd
import glob
import numpy as np

def plot_results():
    """Create comprehensive plots from benchmark results."""
    
    # Find all result CSV files
    csv_files = glob.glob("results_*.csv")
    
    if not csv_files:
        print("No result files found. Please run parallel.py first.")
        return
    
    # Create figure with subplots
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Parallel Factorization Performance Analysis', fontsize=16, fontweight='bold')
    
    colors = plt.cm.tab10(np.linspace(0, 1, len(csv_files)))
    
    for idx, (csv_file, color) in enumerate(zip(csv_files, colors)):
        df = pd.read_csv(csv_file)
        n = df['n'].iloc[0]
        label = f"n={n:,}"
        
        # Plot 1: Execution Time vs Processes
        axes[0, 0].plot(df['processes'], df['time'], marker='o', 
                       label=label, color=color, linewidth=2)
        
        # Plot 2: Speedup vs Processes
        axes[0, 1].plot(df['processes'], df['speedup'], marker='s', 
                       label=label, color=color, linewidth=2)
        
        # Plot 3: Efficiency vs Processes
        axes[1, 0].plot(df['processes'], df['efficiency'], marker='^', 
                       label=label, color=color, linewidth=2)
        
        # Plot 4: Speedup vs Ideal Speedup
        ideal_speedup = df['processes']
        axes[1, 1].plot(df['processes'], df['speedup'], marker='o', 
                       label=f"{label} (Actual)", color=color, linewidth=2)
        if idx == 0:  # Only plot ideal line once
            axes[1, 1].plot(df['processes'], ideal_speedup, 'k--', 
                           label="Ideal Speedup", linewidth=2, alpha=0.5)
    
    # Configure Plot 1
    axes[0, 0].set_xlabel('Number of Processes', fontweight='bold')
    axes[0, 0].set_ylabel('Execution Time (seconds)', fontweight='bold')
    axes[0, 0].set_title('Execution Time vs Number of Processes')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].set_yscale('log')
    
    # Configure Plot 2
    axes[0, 1].set_xlabel('Number of Processes', fontweight='bold')
    axes[0, 1].set_ylabel('Speedup', fontweight='bold')
    axes[0, 1].set_title('Speedup vs Number of Processes')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    # Configure Plot 3
    axes[1, 0].set_xlabel('Number of Processes', fontweight='bold')
    axes[1, 0].set_ylabel('Parallel Efficiency', fontweight='bold')
    axes[1, 0].set_title('Parallel Efficiency vs Number of Processes')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    axes[1, 0].axhline(y=1.0, color='r', linestyle='--', alpha=0.5, label='Ideal Efficiency')
    axes[1, 0].set_ylim(0, 1.1)
    
    # Configure Plot 4
    axes[1, 1].set_xlabel('Number of Processes', fontweight='bold')
    axes[1, 1].set_ylabel('Speedup', fontweight='bold')
    axes[1, 1].set_title('Actual vs Ideal Speedup')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('parallel_performance.png', dpi=300, bbox_inches='tight')
    print("Plot saved as 'parallel_performance.png'")
    plt.show()

if __name__ == "__main__":
    plot_results()
