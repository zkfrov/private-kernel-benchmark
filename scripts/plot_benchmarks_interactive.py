#!/usr/bin/env python3
"""
Interactive script to plot Aztec benchmark results using Plotly.
Creates an interactive visualization of gate count breakdown by component for different call groups.
"""

import json
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import numpy as np
from pathlib import Path
from typing import Dict, List, Tuple
import webbrowser
import os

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

def create_interactive_stacked_bar_chart(group_names: List[str], component_data: Dict[str, List[int]], 
                                       component_names: List[str], output_path: str = None):
    """
    Create an interactive stacked bar chart using Plotly.
    """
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
    
    # Create the figure
    fig = go.Figure()
    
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
    
    # Add stacked bars for each component (PrivateCalls on top)
    for i, component in enumerate(sorted_components):
        if component in component_data:
            values = component_data[component]
            color = color_map.get(component, '#DDA0DD')
            fig.add_trace(go.Bar(
                name=component,
                x=group_names,
                y=values,
                marker_color=color,
                hovertemplate=f'<b>{component}</b><br>' +
                             'Group: %{x}<br>' +
                             'Gates: %{y:,}<br>' +
                             '<extra></extra>',
                showlegend=True
            ))
    
    # Update layout for better appearance
    fig.update_layout(
        title={
            'text': 'Gate Count Breakdown per Call Group (Interactive)',
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20, 'color': '#2c3e50'}
        },
        xaxis_title='Call Groups',
        yaxis_title='Total Gates',
        barmode='stack',
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(family="Arial, sans-serif", size=12),
        hovermode='closest',
        legend=dict(
            title='Component',
            title_font=dict(size=14),
            font=dict(size=12),
            bgcolor='rgba(255,255,255,0.8)',
            bordercolor='rgba(0,0,0,0.2)',
            borderwidth=1
        ),
        margin=dict(l=80, r=80, t=100, b=80),
        height=600
    )
    
    # Update axes
    fig.update_xaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor='rgba(0,0,0,0.1)',
        tickangle=45
    )
    
    fig.update_yaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor='rgba(0,0,0,0.1)',
        tickformat=',',
        title_font=dict(size=14),
        tickfont=dict(size=12)
    )
    
    # Add annotations with total values
    for i, group in enumerate(group_names):
        total = sum(component_data[comp][i] for comp in component_names if comp in component_data)
        fig.add_annotation(
            x=group,
            y=total + total * 0.02,  # Position above the bar
            text=f'{total:,}',
            showarrow=False,
            font=dict(size=10, color='#2c3e50'),
            bgcolor='rgba(255,255,255,0.8)',
            bordercolor='rgba(0,0,0,0.2)',
            borderwidth=1
        )
    
    # Save the interactive plot
    if output_path:
        fig.write_html(output_path, include_plotlyjs=True)
        print(f"Interactive plot saved to: {output_path}")
    
    return fig

def create_additional_charts(group_names: List[str], component_data: Dict[str, List[int]], 
                           component_names: List[str], output_dir: str):
    """
    Create additional interactive charts for deeper analysis.
    """
    # 1. Line chart showing trends
    fig_line = go.Figure()
    
    for i, component in enumerate(component_names):
        if component in component_data:
            values = component_data[component]
            fig_line.add_trace(go.Scatter(
                x=group_names,
                y=values,
                mode='lines+markers',
                name=component,
                line=dict(width=3),
                marker=dict(size=8),
                hovertemplate=f'<b>{component}</b><br>' +
                             'Group: %{x}<br>' +
                             'Gates: %{y:,}<br>' +
                             '<extra></extra>'
            ))
    
    fig_line.update_layout(
        title='Gate Count Trends by Component',
        xaxis_title='Call Groups',
        yaxis_title='Gate Count',
        plot_bgcolor='white',
        paper_bgcolor='white',
        height=500
    )
    
    fig_line.write_html(f"{output_dir}/trends.html")
    
    # 2. Pie chart for the largest group
    largest_group_idx = len(group_names) - 1
    largest_group = group_names[largest_group_idx]
    
    fig_pie = go.Figure(data=[go.Pie(
        labels=component_names,
        values=[component_data[comp][largest_group_idx] for comp in component_names if comp in component_data],
        hole=0.3,
        hovertemplate='<b>%{label}</b><br>Gates: %{value:,}<br>Percentage: %{percent}<extra></extra>'
    )])
    
    fig_pie.update_layout(
        title=f'Gate Distribution for {largest_group}',
        plot_bgcolor='white',
        paper_bgcolor='white',
        height=500
    )
    
    fig_pie.write_html(f"{output_dir}/pie_chart.html")
    
    # 3. Heatmap
    heatmap_data = []
    for component in component_names:
        if component in component_data:
            heatmap_data.append(component_data[component])
    
    fig_heatmap = go.Figure(data=go.Heatmap(
        z=heatmap_data,
        x=group_names,
        y=component_names,
        colorscale='Viridis',
        hovertemplate='<b>%{y}</b><br>' +
                     'Group: %{x}<br>' +
                     'Gates: %{z:,}<br>' +
                     '<extra></extra>'
    ))
    
    fig_heatmap.update_layout(
        title='Gate Count Heatmap',
        xaxis_title='Call Groups',
        yaxis_title='Components',
        plot_bgcolor='white',
        paper_bgcolor='white',
        height=500
    )
    
    fig_heatmap.write_html(f"{output_dir}/heatmap.html")

def main():
    """Main function to run the interactive benchmark plotting script."""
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
    
    # Create the main interactive plot
    print("Creating interactive plot...")
    main_plot_path = output_dir / "interactive_gate_breakdown.html"
    fig = create_interactive_stacked_bar_chart(group_names, component_data, component_names, str(main_plot_path))
    
    # Create additional charts
    print("Creating additional interactive charts...")
    create_additional_charts(group_names, component_data, component_names, str(output_dir))
    
    print("🎉 Interactive plot generation complete!")
    print(f"📊 Main plot: {main_plot_path}")
    print(f"📈 Trends chart: {output_dir}/trends.html")
    print(f"🥧 Pie chart: {output_dir}/pie_chart.html")
    print(f"🔥 Heatmap: {output_dir}/heatmap.html")
    
    # Open the main plot in browser
    try:
        webbrowser.open(f'file://{main_plot_path.absolute()}')
        print("🌐 Opened interactive plot in your browser!")
    except:
        print("💡 Open the HTML files manually in your browser to view the interactive plots")

if __name__ == "__main__":
    main()
