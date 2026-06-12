#!/usr/bin/env python3
"""
Create static chart visualizations for Route 700 patronage data
"""

import csv
from datetime import datetime
from collections import defaultdict
import sys

# Check if matplotlib is available
try:
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates
    from matplotlib.patches import Rectangle
    import numpy as np
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False
    print("Note: matplotlib not installed. Skipping PNG chart generation.")
    print("To generate charts, run: pip install matplotlib")

if MATPLOTLIB_AVAILABLE:
    # Parse CSV data
    data = []
    with open('Patronage.csv', 'r', encoding='utf-8-sig') as f:
        lines = f.readlines()
        for line in lines[1:]:
            parts = line.strip().split(',')
            if len(parts) >= 5:
                try:
                    direction = parts[0].strip()
                    date_str = parts[1].strip()
                    boarding = parts[2].strip()
                    alighting = parts[3].strip()
                    passengers_str = parts[4].strip()
                    
                    if not direction or not date_str or not passengers_str:
                        continue
                    
                    passengers = float(passengers_str)
                    date_obj = datetime.strptime(date_str, '%d/%m/%Y')
                    
                    data.append({
                        'Direction': direction,
                        'Date': date_str,
                        'DateObj': date_obj,
                        'Boarding': boarding,
                        'Alighting': alighting,
                        'Passengers': passengers,
                        'DayOfWeek': date_obj.strftime('%A'),
                        'DayOfWeekNum': date_obj.weekday()
                    })
                except (ValueError, IndexError):
                    pass

    print("Creating static PNG charts...\n")

    # Daily totals
    daily_totals = defaultdict(float)
    daily_dow = {}

    for record in data:
        date_str = record['Date']
        daily_totals[date_str] += record['Passengers']
        daily_dow[date_str] = record['DayOfWeek']

    dates = sorted(daily_totals.keys())
    passengers = [daily_totals[d] for d in dates]

    # Day of week analysis
    dow_data = defaultdict(list)
    for record in data:
        date_str = record['Date']
        dow_data[record['DayOfWeek']].append(daily_totals[date_str])

    dow_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    dow_avgs = [np.mean(dow_data[day]) if day in dow_data and dow_data[day] else 0 for day in dow_order]

    # Create Figure 1: Daily Trends
    fig, ax = plt.subplots(figsize=(14, 6))
    
    colors = []
    for d in dates:
        dow_num = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'].index(daily_dow[d]) if daily_dow[d] in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'] else -1
        if dow_num >= 0:
            colors.append('#1f77b4')  # Weekday blue
        else:
            colors.append('#ff7f0e')  # Weekend orange

    ax.bar(range(len(dates)), passengers, color=colors, alpha=0.8, edgecolor='none')
    
    # Add average lines
    weekday_avg = np.mean([p for i, p in enumerate(passengers) if colors[i] == '#1f77b4'])
    weekend_avg = np.mean([p for i, p in enumerate(passengers) if colors[i] == '#ff7f0e'])
    
    ax.axhline(weekday_avg, color='blue', linestyle='--', alpha=0.7, linewidth=2, label=f'Weekday Avg: {weekday_avg:.0f}')
    ax.axhline(weekend_avg, color='orange', linestyle='--', alpha=0.7, linewidth=2, label=f'Weekend Avg: {weekend_avg:.0f}')
    
    ax.set_xlabel('Date', fontsize=12, fontweight='bold')
    ax.set_ylabel('Total Passengers', fontsize=12, fontweight='bold')
    ax.set_title('Route 700 - Daily Patronage Trends (March 2026)', fontsize=14, fontweight='bold')
    ax.set_xticks(range(0, len(dates), 3))
    ax.set_xticklabels(dates[::3], rotation=45, ha='right')
    ax.grid(True, alpha=0.3, axis='y')
    ax.legend(loc='upper left', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('Route700_Daily_Trends.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: Route700_Daily_Trends.png")
    plt.close()

    # Create Figure 2: Day of Week Comparison
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    # Weekday vs Weekend
    weekday_data = [p for i, p in enumerate(passengers) if colors[i] == '#1f77b4']
    weekend_data = [p for i, p in enumerate(passengers) if colors[i] == '#ff7f0e']
    
    ax1.bar(['Weekday (M-F)', 'Weekend (Sat-Sun)'], 
            [np.mean(weekday_data), np.mean(weekend_data)],
            color=['#1f77b4', '#ff7f0e'], alpha=0.8, edgecolor='black', linewidth=2)
    ax1.set_ylabel('Avg Daily Passengers', fontsize=11, fontweight='bold')
    ax1.set_title('Weekday vs Weekend Comparison', fontsize=12, fontweight='bold')
    ax1.grid(True, alpha=0.3, axis='y')
    
    for i, v in enumerate([np.mean(weekday_data), np.mean(weekend_data)]):
        ax1.text(i, v + 50, f'{v:.0f}', ha='center', fontsize=11, fontweight='bold')

    # Day of week detail
    dow_colors = ['#1f77b4']*5 + ['#ff7f0e']*2
    ax2.bar(range(len(dow_order)), dow_avgs, color=dow_colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax2.set_xticks(range(len(dow_order)))
    ax2.set_xticklabels(dow_order, rotation=45, ha='right')
    ax2.set_ylabel('Avg Daily Passengers', fontsize=11, fontweight='bold')
    ax2.set_title('Average Passengers by Day of Week', fontsize=12, fontweight='bold')
    ax2.grid(True, alpha=0.3, axis='y')
    
    for i, v in enumerate(dow_avgs):
        if v > 0:
            ax2.text(i, v + 50, f'{v:.0f}', ha='center', fontsize=9, fontweight='bold')

    plt.tight_layout()
    plt.savefig('Route700_Weekday_Comparison.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: Route700_Weekday_Comparison.png")
    plt.close()

    # Create Figure 3: Direction Analysis
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    # Pie chart for direction
    direction_totals = defaultdict(float)
    daily_direction_north = defaultdict(float)
    daily_direction_south = defaultdict(float)

    for record in data:
        direction_totals[record['Direction']] += record['Passengers']
        date_str = record['Date']
        if record['Direction'] == 'North':
            daily_direction_north[date_str] += record['Passengers']
        else:
            daily_direction_south[date_str] += record['Passengers']

    ax1.pie(direction_totals.values(), labels=direction_totals.keys(), 
            autopct='%1.1f%%', colors=['#2ecc71', '#e74c3c'], startangle=90)
    ax1.set_title('Passenger Distribution by Direction', fontsize=12, fontweight='bold')

    # Stacked area chart
    north_data = [daily_direction_north.get(d, 0) for d in dates]
    south_data = [daily_direction_south.get(d, 0) for d in dates]

    ax2.stackplot(range(len(dates)), north_data, south_data, 
                  labels=['North', 'South'], colors=['#2ecc71', '#e74c3c'], alpha=0.8)
    ax2.set_xlabel('Date', fontsize=11, fontweight='bold')
    ax2.set_ylabel('Passengers', fontsize=11, fontweight='bold')
    ax2.set_title('Daily Patronage by Direction', fontsize=12, fontweight='bold')
    ax2.set_xticks(range(0, len(dates), 3))
    ax2.set_xticklabels(dates[::3], rotation=45, ha='right', fontsize=9)
    ax2.legend(loc='upper left', fontsize=10)
    ax2.grid(True, alpha=0.3, axis='y')

    plt.tight_layout()
    plt.savefig('Route700_Direction_Analysis.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: Route700_Direction_Analysis.png")
    plt.close()

    # Create Figure 4: Top Stops
    boarding_stops = defaultdict(float)
    alighting_stops = defaultdict(float)

    for record in data:
        boarding_stops[record['Boarding']] += record['Passengers']
        alighting_stops[record['Alighting']] += record['Passengers']

    top_boarding = sorted(boarding_stops.items(), key=lambda x: x[1], reverse=True)[:10]
    top_alighting = sorted(alighting_stops.items(), key=lambda x: x[1], reverse=True)[:10]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

    # Top boarding stops
    boarding_names = [stop[0][:35] + '...' if len(stop[0]) > 35 else stop[0] for stop in top_boarding]
    boarding_values = [stop[1] for stop in top_boarding]

    ax1.barh(range(len(boarding_names)), boarding_values, color='#2ecc71', alpha=0.8, edgecolor='black', linewidth=1)
    ax1.set_yticks(range(len(boarding_names)))
    ax1.set_yticklabels(boarding_names, fontsize=9)
    ax1.set_xlabel('Passengers', fontsize=11, fontweight='bold')
    ax1.set_title('Top 10 Boarding Stops', fontsize=12, fontweight='bold')
    ax1.invert_yaxis()
    ax1.grid(True, alpha=0.3, axis='x')
    
    for i, v in enumerate(boarding_values):
        ax1.text(v + 200, i, f'{v:.0f}', va='center', fontsize=9)

    # Top alighting stops
    alighting_names = [stop[0][:35] + '...' if len(stop[0]) > 35 else stop[0] for stop in top_alighting]
    alighting_values = [stop[1] for stop in top_alighting]

    ax2.barh(range(len(alighting_names)), alighting_values, color='#e74c3c', alpha=0.8, edgecolor='black', linewidth=1)
    ax2.set_yticks(range(len(alighting_names)))
    ax2.set_yticklabels(alighting_names, fontsize=9)
    ax2.set_xlabel('Passengers', fontsize=11, fontweight='bold')
    ax2.set_title('Top 10 Alighting Stops', fontsize=12, fontweight='bold')
    ax2.invert_yaxis()
    ax2.grid(True, alpha=0.3, axis='x')
    
    for i, v in enumerate(alighting_values):
        ax2.text(v + 500, i, f'{v:.0f}', va='center', fontsize=9)

    plt.tight_layout()
    plt.savefig('Route700_Top_Stops.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: Route700_Top_Stops.png")
    plt.close()

    # Create Figure 5: Weekly Trends
    weekly_totals = defaultdict(float)
    for record in data:
        week_num = record['DateObj'].isocalendar()[1]
        weekly_totals[week_num] += record['Passengers']

    weeks = sorted(weekly_totals.keys())
    week_values = [weekly_totals[w] for w in weeks]

    fig, ax = plt.subplots(figsize=(12, 6))
    
    bars = ax.bar(range(len(weeks)), week_values, color='#3498db', alpha=0.8, edgecolor='black', linewidth=2)
    ax.axhline(np.mean(week_values), color='red', linestyle='--', linewidth=2, label=f'Average: {np.mean(week_values):.0f}')
    
    ax.set_xlabel('Week Number', fontsize=12, fontweight='bold')
    ax.set_ylabel('Total Passengers', fontsize=12, fontweight='bold')
    ax.set_title('Weekly Patronage Totals (March 2026)', fontsize=14, fontweight='bold')
    ax.set_xticks(range(len(weeks)))
    ax.set_xticklabels([f'Week {w}' for w in weeks])
    ax.grid(True, alpha=0.3, axis='y')
    ax.legend(fontsize=11)
    
    for i, v in enumerate(week_values):
        ax.text(i, v + 1000, f'{v:,.0f}', ha='center', fontsize=10, fontweight='bold')

    plt.tight_layout()
    plt.savefig('Route700_Weekly_Trends.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: Route700_Weekly_Trends.png")
    plt.close()

    print("\n" + "="*60)
    print("All PNG charts created successfully!")
    print("="*60)
    print("\nGenerated files:")
    print("  • Route700_Daily_Trends.png")
    print("  • Route700_Weekday_Comparison.png")
    print("  • Route700_Direction_Analysis.png")
    print("  • Route700_Top_Stops.png")
    print("  • Route700_Weekly_Trends.png")
    print("\nThese PNG files can be:")
    print("  ✓ Embedded in reports and presentations")
    print("  ✓ Shared via email")
    print("  ✓ Used in management dashboards")
