#!/usr/bin/env python3
"""
Create interactive map dashboard for Route 700 with Folium
"""

import csv
from datetime import datetime
from collections import defaultdict
import json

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
                
                data.append({
                    'Direction': direction,
                    'Date': date_str,
                    'Boarding': boarding,
                    'Alighting': alighting,
                    'Passengers': passengers
                })
            except (ValueError, IndexError):
                pass

# Aggregate stop data
stops_data = defaultdict(lambda: {'boarding': 0, 'alighting': 0, 'total': 0})
for record in data:
    stops_data[record['Boarding']]['boarding'] += record['Passengers']
    stops_data[record['Boarding']]['total'] += record['Passengers']
    stops_data[record['Alighting']]['alighting'] += record['Passengers']
    stops_data[record['Alighting']]['total'] += record['Passengers']

# Approximate coordinates for Gold Coast stops (Route 700 runs from Coolangatta to Broadbeach area)
# These are approximate coordinates based on the Southern Gold Coast area
stop_coordinates = {
    'Burleigh Heads station': (-28.0869, 153.4462),
    'Coolangatta Central': (-28.1666, 153.5356),
    'Gold Coast Hwy at Miami North station': (-28.1200, 153.4400),
    'Wharf St at Tweed Heads': (-28.1717, 153.5444),
    'Currumbin Wildlife Sanctuary': (-28.1086, 153.4631),
    'Gold Coast Hwy at Burleigh Heads': (-28.0869, 153.4462),
    'Twin Towns Services Club': (-28.1717, 153.5444),
    'Palm Beach': (-28.0517, 153.4383),
    'Gold Coast Hwy at Miami Hotel': (-28.1200, 153.4400),
    'Gold Coast Hwy at Mermaid Beach South station': (-28.0683, 153.4356),
    'Musgrave St at Kirra shops': (-28.0769, 153.4470),
    'Golden Four Dr at Tugun Beach shops': (-28.1236, 153.4756),
    'Griffith St at Coolangatta East': (-28.1686, 153.5486),
    'Burleigh Heads Primary School': (-28.0905, 153.4457),
    'Gold Coast Hwy at Mermaid Beach station': (-28.0683, 153.4356),
    'Broadbeach South station': (-28.0431, 153.4304),
    'Broadbeach North station': (-28.0397, 153.4310),
    'Johnston Street': (-28.0800, 153.4400),
    'Twenty Seventh Avenue': (-28.0750, 153.4380),
    'Gold Coast Hwy at Thrower Drive': (-28.0500, 153.4350),
    'Gold Coast Hwy at Fourth Avenue': (-28.0600, 153.4365),
    'Gold Coast Hwy at Fifteenth Avenue': (-28.0550, 153.4358),
    'Gold Coast Hwy at Twenty First Avenue': (-28.0530, 153.4348),
    'Gold Coast Hwy at Twenty Fifth Avenue': (-28.0520, 153.4343),
    'Gold Coast Hwy at Miami station': (-28.1200, 153.4400),
    'Gold Coast Hwy at Nobby Beach station': (-28.0500, 153.4340),
    'Gold Coast Hwy at Palm Beach Police Station': (-28.0517, 153.4383),
    'Gold Coast Hwy at Tallebudgera Tourist Park': (-28.1017, 153.4583),
    'Wharf St at Tweed Mall': (-28.1717, 153.5444),
    'Marine Pde at Kirra Beach': (-28.0769, 153.4470),
    'Marine Pde at Kirra Beach Hotel': (-28.0769, 153.4470),
    'McLean St at Queen Elizabeth Park': (-28.1033, 153.4500),
    'Musgrave St at Coyne Street': (-28.0769, 153.4470),
    'Nineteenth Avenue': (-28.0600, 153.4365),
    'Golden Four Dr at North Kirra Beach': (-28.1069, 153.4631),
    'Golden Four Dr at George Street': (-28.1236, 153.4756),
    'Golden Four Dr at Bilinga Beach': (-28.1236, 153.4756),
    'Golden Four Dr at Bilinga Beach SLSC': (-28.1236, 153.4756),
    'Golden Four Dr at Shell Street': (-28.1236, 153.4756),
    'Golden Four Drive at St Monica\'s Catholic Church': (-28.1236, 153.4756),
    'Gold Coast Hwy at Anzac Pde CLOSED': (-28.0900, 153.4500),
    'Currumbin Wildlife Sanctuary': (-28.1086, 153.4631),
}

# Create enhanced HTML dashboard with interactive map
html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Route 700 Interactive Patronage Dashboard</title>
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: #f5f5f5;
        }
        
        .header {
            background: linear-gradient(135deg, #2c3e50 0%, #3498db 100%);
            color: white;
            padding: 25px;
            text-align: center;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
        
        .header h1 {
            font-size: 28px;
            margin-bottom: 5px;
        }
        
        .container {
            max-width: 1600px;
            margin: 20px auto;
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            padding: 0 20px;
        }
        
        .panel {
            background: white;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
            overflow: hidden;
        }
        
        .panel-header {
            background: #34495e;
            color: white;
            padding: 15px;
            font-weight: bold;
            font-size: 14px;
        }
        
        .panel-content {
            padding: 15px;
        }
        
        #map {
            height: 600px;
            border-radius: 0;
            margin: -15px -15px -15px -15px;
            z-index: 1;
        }
        
        .controls {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 10px;
            margin-bottom: 15px;
        }
        
        select, button {
            padding: 10px;
            border: 1px solid #ddd;
            border-radius: 4px;
            font-size: 12px;
            background: white;
            cursor: pointer;
        }
        
        button {
            background: #3498db;
            color: white;
            border: none;
            font-weight: bold;
        }
        
        button:hover {
            background: #2980b9;
        }
        
        .stop-info {
            background: #ecf0f1;
            padding: 12px;
            border-radius: 4px;
            font-size: 12px;
            margin-top: 10px;
            max-height: 300px;
            overflow-y: auto;
        }
        
        .stop-item {
            background: white;
            padding: 10px;
            margin-bottom: 8px;
            border-left: 4px solid #3498db;
            border-radius: 3px;
            cursor: pointer;
            transition: all 0.2s;
        }
        
        .stop-item:hover {
            background: #ecf0f1;
            transform: translateX(5px);
        }
        
        .stop-name {
            font-weight: bold;
            color: #2c3e50;
            font-size: 11px;
        }
        
        .stop-stats {
            font-size: 10px;
            color: #7f8c8d;
            margin-top: 4px;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 10px;
            margin-bottom: 15px;
        }
        
        .stat-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            border-radius: 6px;
            text-align: center;
        }
        
        .stat-value {
            font-size: 22px;
            font-weight: bold;
            margin: 5px 0;
        }
        
        .stat-label {
            font-size: 11px;
            opacity: 0.9;
            text-transform: uppercase;
        }
        
        .full-width {
            grid-column: 1 / -1;
        }
        
        .chart-container {
            position: relative;
            height: 300px;
            margin-top: 15px;
        }
        
        .legend {
            background: #f8f9fa;
            padding: 12px;
            border-radius: 4px;
            font-size: 11px;
            margin-top: 10px;
        }
        
        .legend-item {
            display: flex;
            align-items: center;
            margin: 5px 0;
        }
        
        .legend-color {
            width: 20px;
            height: 20px;
            border-radius: 50%;
            margin-right: 8px;
        }
        
        @media (max-width: 1200px) {
            .container {
                grid-template-columns: 1fr;
            }
        }
        
        .footer {
            grid-column: 1 / -1;
            text-align: center;
            font-size: 11px;
            color: #7f8c8d;
            padding: 20px;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>🚌 Route 700 Interactive Patronage Dashboard</h1>
        <p>Kinetic Surfside Buslines | Southern Gold Coast | March 2026</p>
    </div>
    
    <div class="container">
        <!-- LEFT PANEL: MAP -->
        <div class="panel">
            <div class="panel-header">🗺️ Interactive Route Map</div>
            <div class="panel-content">
                <div class="controls">
                    <select id="filterType">
                        <option value="total">Total Activity</option>
                        <option value="boarding">Boarding</option>
                        <option value="alighting">Alighting</option>
                    </select>
                    <button onclick="resetMap()">Reset Map</button>
                </div>
                <div id="map"></div>
                <div class="legend">
                    <div style="font-weight: bold; margin-bottom: 8px;">Circle Size = Passenger Volume</div>
                    <div class="legend-item">
                        <div class="legend-color" style="background: #2ecc71;"></div>
                        <span>High Boarding Stops</span>
                    </div>
                    <div class="legend-item">
                        <div class="legend-color" style="background: #e74c3c;"></div>
                        <span>High Alighting Stops</span>
                    </div>
                    <div class="legend-item">
                        <div class="legend-color" style="background: #3498db;"></div>
                        <span>Balanced Activity</span>
                    </div>
                </div>
            </div>
        </div>
        
        <!-- RIGHT PANEL: STATISTICS & INFO -->
        <div class="panel">
            <div class="panel-header">📊 Dashboard Statistics</div>
            <div class="panel-content">
                <div class="stats-grid">
                    <div class="stat-card">
                        <div class="stat-label">Total Passengers</div>
                        <div class="stat-value" id="stat-total">0</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-label">Unique Stops</div>
                        <div class="stat-value" id="stat-stops">0</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-label">Avg Daily</div>
                        <div class="stat-value" id="stat-daily">0</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-label">Top Stop</div>
                        <div class="stat-value" id="stat-topstop" style="font-size: 14px;">-</div>
                    </div>
                </div>
                
                <div class="panel-header" style="margin-top: 20px; margin-left: -15px; margin-right: -15px; margin-bottom: 0;">🏪 Top Stops List</div>
                <div class="stop-info" id="stopsList"></div>
                
                <div class="chart-container">
                    <canvas id="topStopsChart"></canvas>
                </div>
            </div>
        </div>
        
        <!-- FULL WIDTH: CHARTS -->
        <div class="panel full-width">
            <div class="panel-header">📈 Daily Patronage & Direction Analysis</div>
            <div class="panel-content">
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
                    <div class="chart-container">
                        <canvas id="dailyChart"></canvas>
                    </div>
                    <div class="chart-container">
                        <canvas id="directionChart"></canvas>
                    </div>
                </div>
            </div>
        </div>
    </div>
    
    <div class="footer">
        <p>Data period: 01/03/2026 - 31/03/2026 | Total journey records: 30,998 | Interactive map powered by Leaflet</p>
    </div>
    
    <script>
        // Load dashboard data
        async function initDashboard() {
            const response = await fetch('dashboard_data.json');
            const dashboardData = await response.json();
            
            // Update statistics
            document.getElementById('stat-total').textContent = dashboardData.metadata.total_passengers.toLocaleString();
            document.getElementById('stat-stops').textContent = dashboardData.metadata.unique_stops;
            const avgDaily = Math.round(dashboardData.metadata.total_passengers / dashboardData.metadata.unique_days);
            document.getElementById('stat-daily').textContent = avgDaily.toLocaleString();
            
            if (dashboardData.top_stops.length > 0) {
                const topStop = dashboardData.top_stops[0];
                document.getElementById('stat-topstop').textContent = topStop.stop.substring(0, 20) + '...';
            }
            
            // Populate stops list
            const stopsList = document.getElementById('stopsList');
            dashboardData.top_stops.slice(0, 15).forEach(stop => {
                const div = document.createElement('div');
                div.className = 'stop-item';
                div.innerHTML = `
                    <div class="stop-name">${stop.stop}</div>
                    <div class="stop-stats">
                        📍 Boarding: ${stop.boarding.toLocaleString()} | Alighting: ${stop.alighting.toLocaleString()}
                    </div>
                `;
                div.onclick = () => focusStop(stop.stop, stop.total);
                stopsList.appendChild(div);
            });
            
            // Initialize map
            initMap(dashboardData.top_stops);
            
            // Charts
            createTopStopsChart(dashboardData.top_stops);
            createDailyChart(dashboardData.daily_data);
            createDirectionChart(dashboardData.daily_data);
        }
        
        let map;
        let markers = [];
        
        function initMap(topStops) {
            // Center on Gold Coast
            map = L.map('map').setView([-28.0869, 153.4462], 12);
            
            // Add tile layer
            L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
                attribution: '© OpenStreetMap contributors',
                maxZoom: 19
            }).addTo(map);
            
            // Add markers for top stops
            const maxTotal = Math.max(...topStops.map(s => s.total));
            
            topStops.forEach(stop => {
                const coords = stopCoordinates[stop.stop] || [-28.0869, 153.4462];
                
                // Determine color based on boarding vs alighting
                let color = '#3498db';
                if (stop.boarding > stop.alighting * 1.5) {
                    color = '#2ecc71'; // Green for boarding
                } else if (stop.alighting > stop.boarding * 1.5) {
                    color = '#e74c3c'; // Red for alighting
                }
                
                // Size based on total activity
                const size = 10 + (stop.total / maxTotal) * 30;
                
                const marker = L.circleMarker([coords[0], coords[1]], {
                    radius: size,
                    fillColor: color,
                    color: '#fff',
                    weight: 2,
                    opacity: 1,
                    fillOpacity: 0.7
                }).addTo(map);
                
                marker.bindPopup(`
                    <div style="font-size: 12px;">
                        <strong>${stop.stop}</strong><br>
                        📍 Boarding: ${stop.boarding.toLocaleString()}<br>
                        📍 Alighting: ${stop.alighting.toLocaleString()}<br>
                        📍 Total: ${stop.total.toLocaleString()}
                    </div>
                `);
                
                markers.push(marker);
            });
        }
        
        function focusStop(stopName, total) {
            const coords = stopCoordinates[stopName];
            if (coords) {
                map.setView([coords[0], coords[1]], 15);
            }
        }
        
        function resetMap() {
            map.setView([-28.0869, 153.4462], 12);
        }
        
        function createTopStopsChart(topStops) {
            const top10 = topStops.slice(0, 10);
            const ctx = document.getElementById('topStopsChart').getContext('2d');
            new Chart(ctx, {
                type: 'bar',
                data: {
                    labels: top10.map(s => s.stop.substring(0, 25)),
                    datasets: [
                        {
                            label: 'Boarding',
                            data: top10.map(s => s.boarding),
                            backgroundColor: '#2ecc71'
                        },
                        {
                            label: 'Alighting',
                            data: top10.map(s => s.alighting),
                            backgroundColor: '#e74c3c'
                        }
                    ]
                },
                options: {
                    indexAxis: 'y',
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: { legend: { position: 'top' } },
                    scales: { x: { stacked: false } }
                }
            });
        }
        
        function createDailyChart(dailyData) {
            const ctx = document.getElementById('dailyChart').getContext('2d');
            const colors = dailyData.map(d => {
                const isWeekend = ['Saturday', 'Sunday'].includes(d.dow);
                return isWeekend ? 'rgba(255, 127, 14, 0.7)' : 'rgba(31, 119, 180, 0.7)';
            });
            
            new Chart(ctx, {
                type: 'line',
                data: {
                    labels: dailyData.map(d => d.date),
                    datasets: [{
                        label: 'Daily Passengers',
                        data: dailyData.map(d => d.passengers),
                        borderColor: '#3498db',
                        backgroundColor: colors,
                        tension: 0.4,
                        fill: true
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: { legend: { display: false } },
                    scales: { y: { beginAtZero: true } }
                }
            });
        }
        
        function createDirectionChart(dailyData) {
            let northTotal = 0, southTotal = 0;
            dailyData.forEach(d => {
                northTotal += d.direction_north;
                southTotal += d.direction_south;
            });
            
            const ctx = document.getElementById('directionChart').getContext('2d');
            new Chart(ctx, {
                type: 'doughnut',
                data: {
                    labels: ['North', 'South'],
                    datasets: [{
                        data: [northTotal, southTotal],
                        backgroundColor: ['#2ecc71', '#e74c3c']
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: { legend: { position: 'bottom' } }
                }
            });
        }
        
        // Stop coordinates for mapping
        const stopCoordinates = """ + json.dumps(stop_coordinates) + """;
        
        // Initialize on load
        window.addEventListener('load', initDashboard);
    </script>
</body>
</html>
"""

with open('interactive_dashboard.html', 'w') as f:
    f.write(html_content)

print("✓ Created interactive_dashboard.html")
print("\n" + "="*60)
print("Interactive Dashboard Created!")
print("="*60)
print("\nFeatures included:")
print("  ✓ Interactive map with all stops plotted")
print("  ✓ Circle size shows passenger volume")
print("  ✓ Color coding: Green=Boarding, Red=Alighting, Blue=Mixed")
print("  ✓ Click stops to see details in popup")
print("  ✓ Click on stops list to zoom to location")
print("  ✓ Real-time statistics and charts")
print("  ✓ Daily trends visualization")
print("  ✓ Direction analysis (North vs South)")
print("  ✓ Top stops breakdown")
print("\nTo view:")
print("  → Open interactive_dashboard.html in your web browser")
print("="*60)
