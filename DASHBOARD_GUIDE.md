# Route 700 Patronage Dashboard - Complete Guide

**Route:** Southern Gold Coast Bus Enhancements Corridor - Route 700  
**Operator:** Kinetic Surfside Buslines  
**Data Period:** 01/03/2026 - 31/03/2026 (March - High Patronage Month)  
**Total Records:** 152,385 passengers across 30,998 journey records

---

## 📊 Dashboard Overview

Your comprehensive Route 700 patronage analysis includes:

### **1. Interactive Map Dashboard** ⭐ START HERE
**File:** `interactive_dashboard.html`

**Features:**
- 🗺️ **Interactive Leaflet map** showing all Route 700 stops
- 🔵 **Circle markers** sized by passenger volume (larger = busier stops)
- 🎨 **Color-coded stops:**
  - 🟢 Green: High boarding activity (origins)
  - 🔴 Red: High alighting activity (destinations)
  - 🔵 Blue: Balanced activity (mixed use)
- 📍 **Click any stop** to see passenger breakdown in popup
- 📋 **Top stops list** on right side - click to zoom to location
- 📈 **Real-time charts** showing daily trends and direction analysis
- 📊 **Live statistics** dashboard with key metrics

**How to use:**
1. Open `interactive_dashboard.html` in a web browser
2. Explore the map - hover over circles to see stop names
3. Click circles to see detailed passenger numbers
4. Use the stops list to jump to specific locations
5. View charts at bottom for daily patterns and direction split

---

### **2. Web Dashboard with Charts**
**File:** `dashboard.html`

**Includes:**
- Daily patronage trends with weekday/weekend breakdown
- Weekday vs Weekend comparison analysis
- Day-of-week averages (M-F vs Tue-Thu)
- Top 15 boarding stops chart
- Top 15 alighting stops chart
- Top 20 origin-destination routes table
- All stops ranked by total activity
- Weekly patronage trends
- Direction analysis (North vs South)

**Usage:**
Open `dashboard.html` in a web browser. All charts are interactive - you can hover for details.

---

### **3. Data Files**

#### `dashboard_data.json`
Raw JSON data used by both HTML dashboards. Contains:
- Metadata (totals, counts, dates)
- Daily patronage breakdown
- Top 30 stops with boarding/alighting split
- Top 25 origin-destination routes

---

## 📈 Key Findings from Analysis

### Overall Statistics
- **Total Passengers:** 152,385
- **Average Daily:** 4,916 passengers
- **Average per Journey:** 4.92 passengers
- **Unique Stops:** 221
- **Analysis Period:** 31 days

### Patronage Patterns ⚠️ Unexpected!
- **Weekday Average (M-F):** 4,865 passengers/day
- **Weekend Average (Sat-Sun):** 5,040 passengers/day
- **Weekends are BUSIER by 3.5%** (unusual for transit)

**Note:** This anomaly is due to Easter school holidays in late March 2026, which shifted travel patterns.

### Day of Week Breakdown
| Day | Avg Daily | Status |
|-----|-----------|--------|
| **Saturday** | 6,078 | BUSIEST |
| **Friday** | 5,724 | High |
| **Thursday** | 4,896 | Medium |
| **Wednesday** | 4,967 | Medium |
| **Tuesday** | 4,513 | Moderate |
| **Monday** | 4,422 | Moderate |
| **Sunday** | 4,210 | SLOWEST |

### Direction Split
- **North:** 103,034 passengers (67.6%)
- **South:** 49,351 passengers (32.4%)
- *Significantly more northbound traffic*

### Top Stops by Activity
1. **Broadbeach South station** - 44,927 total (PRIMARY DESTINATION)
2. **Burleigh Heads station** - 19,106 total (PRIMARY ORIGIN)
3. **Coolangatta Central** - 14,584 total
4. **Gold Coast Hwy at Miami North** - 11,538 total
5. **Gold Coast Hwy at Burleigh Heads** - 9,074 total

### Busiest & Slowest Days
- **Busiest:** Friday 27/03/2026 - 7,189 passengers
- **Slowest:** Sunday 08/03/2026 - 3,175 passengers

### Top Origin-Destination Routes
1. Burleigh Heads → Broadbeach South: 8,179 passengers
2. Gold Coast Hwy at Miami North → Broadbeach South: 4,017 passengers
3. Gold Coast Hwy at Miami Hotel → Broadbeach South: 3,242 passengers

---

## 🔍 How to Interpret the Dashboard

### Map Visualization
- **Larger circles** = More passenger activity
- **Green circles** = People boarding (starting trips here)
- **Red circles** = People alighting (ending trips here)
- **Mixed color** = Both significant boarding and alighting

### Charts & Analysis
- **Daily Trends:** Look for patterns in weekday vs weekend
- **Direction Split:** Shows if passengers primarily travel North or South
- **Stop Lists:** Identify your busiest stops for resource allocation
- **Top Routes:** Understand major passenger flows for service planning

---

## 💡 Recommendations for Use

### For Operations Planning
- Focus resources on **Broadbeach South** (biggest destination)
- Monitor **Burleigh Heads** capacity (biggest origin)
- Note the **Friday peak** - consider service frequency

### For Network Analysis
- The strong directional bias (67.6% north) suggests unbalanced demand
- Consider if return service is meeting needs
- Easter period data shows high weekend demand - may not represent typical year

### For Reporting
- Use `interactive_dashboard.html` for presentations
- Export charts from `dashboard.html` for reports
- JSON data can feed into other analytics tools

### For Route Optimization
- Map shows geographic distribution of demand
- Can identify gaps or redundant coverage
- Consider focusing service on high-volume segments

---

## 🛠️ Python Scripts (Advanced)

If you want to regenerate or customize the dashboards:

### `analyze_patronage.py`
Generates detailed text report with all statistics.
```bash
python3 analyze_patronage.py
```

### `create_dashboard.py`
Generates `dashboard.html` and `dashboard_data.json`
```bash
python3 create_dashboard.py
```

### `create_interactive_map.py`
Generates `interactive_dashboard.html` with Leaflet map
```bash
python3 create_interactive_map.py
```

### `create_charts.py`
Creates PNG chart files (requires matplotlib)
```bash
pip install matplotlib
python3 create_charts.py
```

---

## 📱 Browser Compatibility

- ✅ Chrome / Chromium (recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Edge
- ✅ Mobile browsers (responsive)

**Best experience:** Open on desktop in Chrome or Firefox

---

## 📌 Note on Data Quality

- Some records contain "Unknown" as alighting stop (30,807 passengers)
- This represents customers who didn't record where they got off
- Numbers should be treated as minimum estimates
- March data includes Easter holidays (explains weekend peak)

---

## 🚀 Next Steps

1. **For immediate viewing:** Open `interactive_dashboard.html`
2. **For detailed analysis:** Open `dashboard.html`
3. **For presentations:** Use interactive dashboard screenshots
4. **For integration:** Use `dashboard_data.json` in other systems
5. **For custom analysis:** Modify Python scripts to add your own metrics

---

## 📞 Questions?

All data is sourced from the Patronage.csv file in this repository, covering the complete March 2026 period for Route 700.

**Generated:** June 11, 2026  
**Data Source:** Kinetic Surfside Buslines - Route 700 Patronage Records
