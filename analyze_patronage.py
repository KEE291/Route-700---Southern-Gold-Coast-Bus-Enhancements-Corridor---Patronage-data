#!/usr/bin/env python3
"""
Route 700 Patronage Analysis - March 2026
Kinetic Surfside Buslines
"""

import csv
from datetime import datetime
from collections import defaultdict

# Read CSV data
data = []
with open('Patronage.csv', 'r', encoding='utf-8-sig') as f:  # utf-8-sig to handle BOM
    lines = f.readlines()
    
    # Skip header and process data
    for i, line in enumerate(lines[1:], 1):
        # Split by comma and take only first 5 columns
        parts = line.strip().split(',')
        if len(parts) >= 5:
            try:
                direction = parts[0].strip()
                date_str = parts[1].strip()
                boarding = parts[2].strip()
                alighting = parts[3].strip()
                passengers_str = parts[4].strip()
                
                # Skip rows with invalid data
                if not direction or not date_str or not passengers_str:
                    continue
                
                passengers = float(passengers_str)
                
                data.append({
                    'Direction': direction,
                    'Date': date_str,
                    'Boarding': boarding,
                    'Alighting': alighting,
                    'Passengers': passengers
                })
            except (ValueError, IndexError):
                pass

print("\n" + "="*60)
print("MARCH 2026 PATRONAGE SUMMARY - ROUTE 700")
print("Kinetic Surfside Buslines")
print("="*60)

# Basic statistics
total_passengers = sum(r['Passengers'] for r in data)
total_journeys = len(data)
avg_per_journey = total_passengers / total_journeys if total_journeys > 0 else 0

print(f"Total Passengers:           {total_passengers:>15,.0f}")
print(f"Total Journey Records:      {total_journeys:>15,.0f}")
print(f"Average per Journey:        {avg_per_journey:>15,.2f}")

# Parse dates and categorize
date_dict = defaultdict(list)
weekday_dict = defaultdict(list)

for record in data:
    date_obj = datetime.strptime(record['Date'], '%d/%m/%Y')
    date_str = record['Date']
    dow_name = date_obj.strftime('%A')
    dow_num = date_obj.weekday()  # 0=Monday, 6=Sunday
    
    date_dict[date_str].append(record)
    
    weekday_dict[dow_name].append(record)
    
    # Add attributes to record for later use
    record['DayOfWeek'] = dow_name
    record['DayOfWeekNum'] = dow_num
    record['IsWeekend'] = dow_num >= 5

unique_dates = len(date_dict)
print(f"Unique Days:                {unique_dates:>15,.0f}")
print(f"Average per Day:            {total_passengers/unique_dates:>15,.0f}")
print("="*60)

# Weekday vs Weekend
weekday_passengers = sum(r['Passengers'] for r in data if not r['IsWeekend'])
weekend_passengers = sum(r['Passengers'] for r in data if r['IsWeekend'])

weekday_dates = len(set(r['Date'] for r in data if not r['IsWeekend']))
weekend_dates = len(set(r['Date'] for r in data if r['IsWeekend']))

weekday_avg = weekday_passengers / weekday_dates if weekday_dates > 0 else 0
weekend_avg = weekend_passengers / weekend_dates if weekend_dates > 0 else 0

print("\n" + "="*60)
print("WEEKDAY vs WEEKEND COMPARISON")
print("="*60)
print(f"Average Weekday (M-F):      {weekday_avg:>15,.0f} passengers/day")
print(f"Average Weekend (Sat-Sun):  {weekend_avg:>15,.0f} passengers/day")
print(f"Difference:                 {weekday_avg - weekend_avg:>15,.0f} passengers/day")
if weekend_avg > 0:
    print(f"Weekday Premium:            {((weekday_avg/weekend_avg - 1)*100):>14.1f}%")
print("="*60)

# By day of week
print("\nPATRONAGE BY DAY OF WEEK:")
dow_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
for day in dow_order:
    day_data = [r for r in data if r['DayOfWeek'] == day]
    if day_data:
        total = sum(r['Passengers'] for r in day_data)
        dates_count = len(set(r['Date'] for r in day_data))
        daily_avg = total / dates_count if dates_count > 0 else 0
        print(f"{day:12s}: {daily_avg:>10,.0f} passengers/day (n={dates_count} days)")

# Tue-Thu vs Mon/Fri
tue_thu_data = [r for r in data if r['DayOfWeekNum'] in [1, 2, 3] and not r['IsWeekend']]
mon_fri_data = [r for r in data if r['DayOfWeekNum'] in [0, 4] and not r['IsWeekend']]

tue_thu_dates = len(set(r['Date'] for r in tue_thu_data))
mon_fri_dates = len(set(r['Date'] for r in mon_fri_data))

tue_thu_avg = sum(r['Passengers'] for r in tue_thu_data) / tue_thu_dates if tue_thu_dates > 0 else 0
mon_fri_avg = sum(r['Passengers'] for r in mon_fri_data) / mon_fri_dates if mon_fri_dates > 0 else 0

print("\n" + "="*60)
print("TUESDAY-THURSDAY vs MON/FRI (Weekdays only)")
print("="*60)
print(f"Average Tue-Thu:            {tue_thu_avg:>15,.0f} passengers/day")
print(f"Average Mon & Fri:          {mon_fri_avg:>15,.0f} passengers/day")
print(f"Difference:                 {tue_thu_avg - mon_fri_avg:>15,.0f} passengers/day")
if mon_fri_avg > 0:
    print(f"Tue-Thu Premium:            {((tue_thu_avg/mon_fri_avg - 1)*100):>14.1f}%")
print("="*60)

# Top boarding stops
boarding_stops = defaultdict(float)
for record in data:
    boarding_stops[record['Boarding']] += record['Passengers']

top_boarding = sorted(boarding_stops.items(), key=lambda x: x[1], reverse=True)[:15]

print("\n" + "="*80)
print("TOP 15 BOARDING STOPS")
print("="*80)
for i, (stop, passengers) in enumerate(top_boarding, 1):
    print(f"{i:2d}. {stop:45s} {passengers:>10,.0f} passengers")

# Top alighting stops
alighting_stops = defaultdict(float)
for record in data:
    alighting_stops[record['Alighting']] += record['Passengers']

top_alighting = sorted(alighting_stops.items(), key=lambda x: x[1], reverse=True)[:15]

print("\n" + "="*80)
print("TOP 15 ALIGHTING STOPS")
print("="*80)
for i, (stop, passengers) in enumerate(top_alighting, 1):
    print(f"{i:2d}. {stop:45s} {passengers:>10,.0f} passengers")

# Direction analysis
direction_totals = defaultdict(float)
for record in data:
    direction_totals[record['Direction']] += record['Passengers']

total_dir = sum(direction_totals.values())

print("\n" + "="*60)
print("DIRECTION ANALYSIS")
print("="*60)
for direction, passengers in direction_totals.items():
    pct = (passengers / total_dir * 100) if total_dir > 0 else 0
    print(f"{direction:10s}: {passengers:>12,.0f} passengers ({pct:>5.1f}%)")

# Top origin-destination pairs
routes = defaultdict(float)
for record in data:
    key = (record['Boarding'], record['Alighting'])
    routes[key] += record['Passengers']

top_routes = sorted(routes.items(), key=lambda x: x[1], reverse=True)[:20]

print("\n" + "="*100)
print("TOP 20 ORIGIN-DESTINATION PAIRS (Route Segments)")
print("="*100)
print(f"{'Rank':<5} {'Boarding Stop':<40} {'Alighting Stop':<40} {'Passengers':>10}")
print("-"*100)

for i, ((boarding, alighting), passengers) in enumerate(top_routes, 1):
    print(f"{i:<5} {boarding:<40} {alighting:<40} {passengers:>10,.0f}")

# Weekly analysis
weekly_totals = defaultdict(float)
for record in data:
    date_obj = datetime.strptime(record['Date'], '%d/%m/%Y')
    week_num = date_obj.isocalendar()[1]
    weekly_totals[week_num] += record['Passengers']

print("\n" + "="*60)
print("WEEKLY PATRONAGE SUMMARY")
print("="*60)
for week_num in sorted(weekly_totals.keys()):
    print(f"Week {week_num:<2d}: {weekly_totals[week_num]:>10,.0f} passengers")
print("-"*60)
avg_weekly = sum(weekly_totals.values()) / len(weekly_totals) if weekly_totals else 0
print(f"Average:  {avg_weekly:>10,.0f} passengers")

# All stops (boarding + alighting)
all_stops = defaultdict(lambda: {'Boarding': 0, 'Alighting': 0})
for record in data:
    all_stops[record['Boarding']]['Boarding'] += record['Passengers']
    all_stops[record['Alighting']]['Alighting'] += record['Passengers']

top_stops_list = []
for stop, activity in all_stops.items():
    total = activity['Boarding'] + activity['Alighting']
    top_stops_list.append((stop, activity['Boarding'], activity['Alighting'], total))

top_stops_list.sort(key=lambda x: x[3], reverse=True)

print("\n" + "="*100)
print("TOP 30 STOPS BY TOTAL ACTIVITY (Boarding + Alighting)")
print("="*100)
print(f"{'Stop Name':<50} {'Boarding':>12} {'Alighting':>12} {'Total':>12}")
print("-"*100)

for i, (stop, boarding, alighting, total) in enumerate(top_stops_list[:30], 1):
    print(f"{stop:<50} {boarding:>12,.0f} {alighting:>12,.0f} {total:>12,.0f}")

print(f"\nTotal unique stops: {len(all_stops)}")

# Busiest and slowest days
daily_totals = defaultdict(float)
daily_dow = {}
for record in data:
    daily_totals[record['Date']] += record['Passengers']
    daily_dow[record['Date']] = record['DayOfWeek']

if daily_totals:
    busiest_date = max(daily_totals, key=daily_totals.get)
    slowest_date = min(daily_totals, key=daily_totals.get)
    
    print("\n" + "="*60)
    print("BUSIEST AND SLOWEST DAYS")
    print("="*60)
    print(f"Busiest Day:  {busiest_date} ({daily_dow[busiest_date]}) - {daily_totals[busiest_date]:,.0f} passengers")
    print(f"Slowest Day:  {slowest_date} ({daily_dow[slowest_date]}) - {daily_totals[slowest_date]:,.0f} passengers")

print("\n" + "="*60)
print("Analysis Complete!")
print("="*60 + "\n")
