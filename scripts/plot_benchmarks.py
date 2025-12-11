#!/usr/bin/env python3
"""
Script to plot Aztec benchmark results as a stacked bar chart.
Creates a visualization of gate count breakdown by component for different call groups.
"""

import json
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from pathlib import Path
import seaborn as sns
from typing import Dict, List, Tuple

# Set up the plotting style for better aesthetics
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def load_benchmark_data(file_path: str) -> Dict:
    """Load benchmark data from JSON file."""
    with open(file_path, 'r') as f:
        return json.load(f)

def process_benchmark_data(data: Dict) -> Tuple[List[str], Dict[str, List[int]], List[str]]:
    """
    Process benchmark data to extract component breakdowns.
    
    Returns:
        - List of group names (x-axis labels)
        - Dictionary mapping component names to lists of gate counts
        - List of unique component names
    """
    results = data['results']
    
    # Use exact benchmark result names
    group_names = []
    for result in results:
        group_names.append(result['name'])
    
    # Initialize component tracking
    component_data = {}
    all_components = set()
    
    # First pass: collect all unique component names
    for result in results:
        for gate_count in result['gateCounts']:
            all_components.add(gate_count['circuitName'])
    
    # Initialize component_data with empty lists for all components
    for component in all_components:
        component_data[component] = [0] * len(results)
    
    # Second pass: fill in the actual values for each result
    for result_idx, result in enumerate(results):
        gate_counts = result['gateCounts']
        
        # Aggregate gate counts by component for this specific result
        component_totals = {}
        for gate_count in gate_counts:
            circuit_name = gate_count['circuitName']
            count = gate_count['gateCount']
            component_totals[circuit_name] = component_totals.get(circuit_name, 0) + count
        
        # Store the totals for this specific result
        for component, total in component_totals.items():
            component_data[component][result_idx] = total
    

    
    return group_names, component_data, sorted(all_components)

def create_stacked_bar_chart(group_names: List[str], component_data: Dict[str, List[int]], 
                           component_names: List[str], output_path: str = None):
    """
    Create a beautiful stacked bar chart from the processed data.
    """
    # Set up the figure with better proportions
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Define colors with much better distinction between PrivateCalls and private_kernel
    color_map = {
        # PrivateCalls (top of stack) - Bright, distinct warm colors
        'PrivateCalls:empty_function': '#FF4757',  # Bright red
        'PrivateCalls:call_empty_function_1_time': '#FF6B35',  # Bright orange
        'PrivateCalls:call_empty_function_2_times': '#FFA502',  # Bright amber
        'PrivateCalls:call_empty_function_3_times': '#FFB142',  # Bright yellow-orange
        'PrivateCalls:call_empty_function_4_times': '#FF6348',  # Bright coral
        'PrivateCalls:call_empty_function_5_times': '#FF3838',  # Bright crimson
        'PrivateCalls:call_empty_function_6_times': '#E84118',  # Dark orange-red
        'PrivateCalls:call_empty_function_7_times': '#C23616',  # Brick red
        'PrivateCalls:call_empty_function_8_times': '#8B0000',  # Dark red
        'PrivateCalls:call_empty_function_2x4_times': '#FF1493',  # Deep pink
        'PrivateCalls:call_empty_function_4x2_times': '#FF69B4',  # Hot pink
        
        # private_kernel (middle) - Distinct cool colors
        'private_kernel_init': '#2ED573',  # Bright green
        'private_kernel_inner': '#1E90FF',  # Dodger blue
        'private_kernel_reset': '#5352ED',  # Royal blue
        'private_kernel_tail': '#3742FA',  # Indigo
        
        # hiding_kernel - distinct purple
        'hiding_kernel': '#9B59B6',  # Amethyst purple
        
        # Others (bottom) - Neutral but distinct
        'SchnorrAccount:entrypoint': '#747D8C',  # Steel gray
    }
    
    # Generate colors list based on component order (PrivateCalls first)
    colors = []
    for component in component_names:
        if component in color_map:
            colors.append(color_map[component])
        else:
            # Default color for any new components
            colors.append('#DDA0DD')  # Plum
    
    # Prepare data for stacking
    x = np.arange(len(group_names))
    bottom = np.zeros(len(group_names))
    
    # Create the stacked bars with PrivateCalls on top
    bars = []
    
    # Sort components: PrivateCalls first, then private_kernel, then hiding_kernel, then others
    sorted_components = []
    for component in component_names:
        if component.startswith('PrivateCalls:'):
            sorted_components.append(component)
    for component in component_names:
        if component.startswith('private_kernel'):
            sorted_components.append(component)
    for component in component_names:
        if component == 'hiding_kernel':
            sorted_components.append(component)
    for component in component_names:
        if not component.startswith('PrivateCalls:') and not component.startswith('private_kernel') and component != 'hiding_kernel':
            sorted_components.append(component)
    
    for i, component in enumerate(sorted_components):
        if component in component_data:
            values = component_data[component]
            color = color_map.get(component, '#DDA0DD')
            bar = ax.bar(x, values, bottom=bottom, 
                        label=component, 
                        color=color,
                        alpha=0.8,
                        edgecolor='white',
                        linewidth=0.5)
            bars.append(bar)
            bottom += values
    
    # Customize the plot
    ax.set_xlabel('Call Groups', fontsize=14, fontweight='bold')
    ax.set_ylabel('Total Gates', fontsize=14, fontweight='bold')
    ax.set_title('Gate Count Breakdown per Call Group', fontsize=16, fontweight='bold', pad=20)
    
    # Set x-axis labels
    ax.set_xticks(x)
    ax.set_xticklabels(group_names, rotation=45, ha='right')
    
    # Add grid for better readability
    ax.grid(True, axis='y', alpha=0.3, linestyle='--')
    ax.set_axisbelow(True)
    
    # Format y-axis with comma separators
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}'))
    
    # Add legend with better positioning
    legend = ax.legend(title='Component', 
                      title_fontsize=12,
                      fontsize=10,
                      loc='upper left',
                      bbox_to_anchor=(0, 1),
                      frameon=True,
                      fancybox=True,
                      shadow=True)
    
    # Add value labels on bars (optional - can be commented out for cleaner look)
    # for bar in bars:
    #     for rect in bar:
    #         height = rect.get_height()
    #         if height > 0:
    #             ax.text(rect.get_x() + rect.get_width()/2., rect.get_y() + height/2.,
    #                     f'{int(height):,}', ha='center', va='center', fontsize=8)
    
    # Adjust layout to prevent label cutoff
    plt.tight_layout()
    
    # Save the plot if output path is provided
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight', 
                   facecolor='white', edgecolor='none')
        print(f"Plot saved to: {output_path}")
    
    # Show the plot
    plt.show()

def add_formula_notes(ax, group_names: List[str], component_data: Dict[str, List[int]]):
    """
    Add formula and notes to the plot.
    """
    # Calculate some statistics for the notes
    total_gates = [sum(component_data[comp][i] for comp in component_data.keys()) 
                   for i in range(len(group_names))]
    
    notes_text = f"""
Formula: SchnorrAccount:entrypoint + private_kernel_init + PrivateCalls:call_empty_function_N_times + 
         (N × PrivateCalls:empty_function) + (N × private_kernel_inner) + private_kernel_reset + private_kernel_tail

Notes:
• 'SchnorrAccount:entrypoint', 'private_kernel_init', 'private_kernel_reset', and 'private_kernel_tail' are constant
• 'PrivateCalls:call_empty_function_N_times' grows gradually with N
• 'PrivateCalls:empty_function' is called N times (5,837 gates per call)
• 'private_kernel_inner' is called N times (92,843 gates per call)
• Bars show gate contributions stacked by exact circuit names
• Total gates range: {min(total_gates):,} - {max(total_gates):,}
    """
    
    # Add text box with notes
    ax.text(0.02, 0.02, notes_text.strip(), transform=ax.transAxes, 
            fontsize=9, verticalalignment='bottom',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='lightgray', alpha=0.8))

def main():
    """Main function to run the benchmark plotting script."""
    # Path to the benchmark data
    benchmark_file = Path(__file__).parent.parent / "benchmarks" / "private_calls.benchmark.json"
    
    if not benchmark_file.exists():
        print(f"Error: Benchmark file not found at {benchmark_file}")
        return
    
    # Load and process data
    print("Loading benchmark data...")
    data = load_benchmark_data(benchmark_file)
    
    print("Processing data...")
    group_names, component_data, component_names = process_benchmark_data(data)
    
    print(f"Found {len(group_names)} groups: {group_names}")
    print(f"Found {len(component_names)} components: {component_names}")
    
    # Verify totals match benchmark data
    print("\n🔍 Verifying totals against benchmark data...")
    for i, group in enumerate(group_names):
        calculated_total = sum(component_data[comp][i] for comp in component_names if comp in component_data)
        # Find corresponding benchmark result
        benchmark_total = None
        for result in data['results']:
            if result['name'] == group:
                benchmark_total = result['totalGateCount']
                break
        
        if benchmark_total is not None:
            match = calculated_total == benchmark_total
            status = "✅" if match else "❌"
            print(f"{status} {group}: Calculated {calculated_total:,} | Benchmark {benchmark_total:,} | Match: {match}")
        else:
            print(f"⚠️  {group}: Could not find benchmark data")
    
    # Create output directory if it doesn't exist
    output_dir = Path(__file__).parent.parent / "plots"
    output_dir.mkdir(exist_ok=True)
    
    # Create the plot
    print("Creating plot...")
    output_path = output_dir / "gate_count_breakdown.png"
    create_stacked_bar_chart(group_names, component_data, component_names, str(output_path))
    
    print("Plot generation complete!")

if __name__ == "__main__":
    main()
