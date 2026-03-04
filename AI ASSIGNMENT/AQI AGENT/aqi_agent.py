"""
AQI (Air Quality Index) Simple Reflex Agent
============================================
Assignment 2 - Programming Assignment 2
Course: Artificial Intelligence

Agent Type: Model-Based Reflex Agent (scalable)
- Reads environmental sensor data from a CSV file
- Computes AQI using CPCB standard breakpoints
- Classifies air quality and provides health recommendations
- Logs results and triggers alerts

CPCB AQI Standard (India)
Reference: https://cpcb.nic.in/
"""

import csv
import os
from datetime import datetime


# ─────────────────────────────────────────────
# AQI BREAKPOINT TABLE (CPCB Standard - India)
# ─────────────────────────────────────────────

# Format: pollutant -> list of (BPLo, BPHi, ILo, IHi)
AQI_BREAKPOINTS = {
    'PM2.5': [   # µg/m³ (24-hr avg)
        (0.0,   30.0,   0,   50),
        (30.1,  60.0,  51,  100),
        (60.1,  90.0, 101,  200),
        (90.1, 120.0, 201,  300),
        (120.1,250.0, 301,  400),
        (250.1,500.0, 401,  500),
    ],
    'PM10': [    # µg/m³ (24-hr avg)
        (0,    50,   0,   50),
        (51,  100,  51,  100),
        (101, 250, 101,  200),
        (251, 350, 201,  300),
        (351, 430, 301,  400),
        (431, 600, 401,  500),
    ],
    'NO2': [     # µg/m³ (24-hr avg)
        (0,    40,   0,   50),
        (41,   80,  51,  100),
        (81,  180, 101,  200),
        (181, 280, 201,  300),
        (281, 400, 301,  400),
        (401, 800, 401,  500),
    ],
    'SO2': [     # µg/m³ (24-hr avg)
        (0,    40,   0,   50),
        (41,   80,  51,  100),
        (81,  380, 101,  200),
        (381, 800, 201,  300),
        (801,1600, 301,  400),
        (1601,2620,401,  500),
    ],
    'CO': [      # mg/m³ (8-hr avg)
        (0.0,  1.0,   0,   50),
        (1.1,  2.0,  51,  100),
        (2.1, 10.0, 101,  200),
        (10.1,17.0, 201,  300),
        (17.1,34.0, 301,  400),
        (34.1,46.0, 401,  500),
    ],
    'O3': [      # µg/m³ (8-hr avg)
        (0,    50,   0,   50),
        (51,  100,  51,  100),
        (101, 168, 101,  200),
        (169, 208, 201,  300),
        (209, 748, 301,  400),
        (749,1000, 401,  500),
    ],
}

AQI_CATEGORIES = [
    (0,   50,  "Good",                     "🟢", "Air quality is satisfactory. Outdoor activities are safe."),
    (51, 100,  "Satisfactory",             "🟡", "Acceptable air quality. Sensitive individuals should limit prolonged outdoor exertion."),
    (101,200,  "Moderate",                 "🟠", "Members of sensitive groups may experience health effects. General public is less likely to be affected."),
    (201,300,  "Poor",                     "🔴", "Everyone may begin to experience health effects. Sensitive groups may experience more serious effects."),
    (301,400,  "Very Poor",                "🟣", "Health alert! Everyone may experience more serious health effects."),
    (401,500,  "Severe / Hazardous",       "⚫", "Health warning of emergency conditions. The entire population is more likely to be affected."),
]


# ─────────────────────────────────────────────
# CORE AQI CALCULATION
# ─────────────────────────────────────────────

def calculate_sub_aqi(pollutant: str, concentration: float) -> int:
    """
    Calculate sub-AQI for a single pollutant using CPCB linear formula:
    AQI_p = [(IHi - ILo) / (BPHi - BPLo)] * (Cp - BPLo) + ILo
    """
    if pollutant not in AQI_BREAKPOINTS:
        return 0

    breakpoints = AQI_BREAKPOINTS[pollutant]
    for (bp_lo, bp_hi, i_lo, i_hi) in breakpoints:
        if bp_lo <= concentration <= bp_hi:
            aqi = ((i_hi - i_lo) / (bp_hi - bp_lo)) * (concentration - bp_lo) + i_lo
            return round(aqi)

    # Exceeds maximum breakpoint
    return 500


def get_aqi_category(aqi: int) -> tuple:
    """Return (category name, colour emoji, health recommendation) for AQI value."""
    for (lo, hi, name, colour, recommendation) in AQI_CATEGORIES:
        if lo <= aqi <= hi:
            return name, colour, recommendation
    return "Beyond Scale", "⚫", "Extremely hazardous conditions!"


# ─────────────────────────────────────────────
# PERCEPT PROCESSING (Agent Senses)
# ─────────────────────────────────────────────

def read_sensor_data(filepath: str) -> list:
    """
    Read sensor data from CSV file.
    Expected columns: timestamp, PM2.5, PM10, NO2, SO2, CO, O3, location
    Returns list of percept dictionaries.
    """
    percepts = []
    if not os.path.exists(filepath):
        print(f"[ERROR] Data file not found: {filepath}")
        return percepts

    with open(filepath, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            percept = {}
            for key, value in row.items():
                key = key.strip()
                try:
                    percept[key] = float(value.strip()) if key not in ('timestamp', 'location') else value.strip()
                except (ValueError, AttributeError):
                    percept[key] = value.strip() if value else 0.0
            percepts.append(percept)

    return percepts


# ─────────────────────────────────────────────
# AGENT PROGRAM (Core Logic)
# ─────────────────────────────────────────────

class AQIAgent:
    """
    Model-Based Reflex AQI Agent.

    Internal State:
    - history: list of past (timestamp, aqi, category) for trend detection
    - alert_threshold: minimum AQI level to trigger alerts
    """

    def __init__(self, alert_threshold: int = 201):
        self.history = []                       # Percept history (internal state)
        self.alert_threshold = alert_threshold  # Trigger alerts above this AQI
        self.pollutants = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3']

    def process_percept(self, percept: dict) -> dict:
        """
        Agent Program: maps percept → action (AQI report + alerts).
        """
        timestamp = percept.get('timestamp', str(datetime.now()))
        location  = percept.get('location', 'Unknown')

        # Step 1: Calculate sub-AQI for each pollutant
        sub_aqis = {}
        for pollutant in self.pollutants:
            if pollutant in percept:
                conc = float(percept[pollutant])
                sub_aqis[pollutant] = calculate_sub_aqi(pollutant, conc)

        # Step 2: Overall AQI = max of all sub-AQIs (CPCB standard)
        if not sub_aqis:
            return {"error": "No valid pollutant data in percept"}

        overall_aqi = max(sub_aqis.values())
        dominant_pollutant = max(sub_aqis, key=sub_aqis.get)

        # Step 3: Classify
        category, colour, recommendation = get_aqi_category(overall_aqi)

        # Step 4: Update internal state (model)
        self.history.append({
            'timestamp': timestamp,
            'aqi': overall_aqi,
            'category': category,
            'location': location
        })

        # Step 5: Detect trend
        trend = self._detect_trend()

        # Step 6: Compose result (action output)
        result = {
            'timestamp':           timestamp,
            'location':            location,
            'aqi':                 overall_aqi,
            'category':            category,
            'colour':              colour,
            'recommendation':      recommendation,
            'dominant_pollutant':  dominant_pollutant,
            'sub_aqis':            sub_aqis,
            'alert':               overall_aqi >= self.alert_threshold,
            'trend':               trend,
        }

        return result

    def _detect_trend(self) -> str:
        """
        Model-based feature: detect trend from recent history.
        """
        if len(self.history) < 3:
            return "Insufficient data for trend"

        recent = [h['aqi'] for h in self.history[-3:]]
        if recent[-1] > recent[-2] > recent[-3]:
            return "⬆️  Worsening trend detected"
        elif recent[-1] < recent[-2] < recent[-3]:
            return "⬇️  Improving trend detected"
        else:
            return "➡️  Stable / fluctuating"


# ─────────────────────────────────────────────
# ACTUATORS (Agent Acts)
# ─────────────────────────────────────────────

def display_report(result: dict):
    """Actuator 1: Display AQI report on console."""
    print("\n" + "═" * 55)
    print(f"  {result['colour']} AQI REPORT")
    print("═" * 55)
    print(f"  📍 Location  : {result['location']}")
    print(f"  🕐 Timestamp : {result['timestamp']}")
    print(f"  📊 AQI Score : {result['aqi']}")
    print(f"  🏷️  Category  : {result['category']}")
    print(f"  🔬 Dominant  : {result['dominant_pollutant']} ({result['sub_aqis'][result['dominant_pollutant']]})")
    print(f"  📈 Trend     : {result['trend']}")
    print()
    print(f"  💡 {result['recommendation']}")

    if result['alert']:
        print()
        print("  ⚠️  HEALTH ALERT: AQI is in harmful range!")
        print("      → Avoid outdoor activities")
        print("      → Wear N95 mask if going out")
        print("      → Keep windows closed")

    print("\n  Sub-AQI Breakdown:")
    for pollutant, sub_aqi in result['sub_aqis'].items():
        bar = "█" * (sub_aqi // 20)
        print(f"    {pollutant:6s}: {sub_aqi:3d} |{bar}")
    print("═" * 55)


def log_result(result: dict, log_file: str = "aqi_log.txt"):
    """Actuator 2: Write result to log file."""
    with open(log_file, 'a') as f:
        f.write(f"{result['timestamp']} | {result['location']} | "
                f"AQI={result['aqi']} | {result['category']} | "
                f"Dominant={result['dominant_pollutant']} | "
                f"Alert={'YES' if result['alert'] else 'NO'}\n")


# ─────────────────────────────────────────────
# MAIN — RUN THE AGENT
# ─────────────────────────────────────────────

def run_agent(data_file: str = "sample_data.csv"):
    """Run AQI agent on all percepts from data file."""
    print("\n" + "=" * 55)
    print("   AQI MONITORING AGENT — Initialising")
    print("=" * 55)

    agent = AQIAgent(alert_threshold=201)

    # Read all percepts from sensor file
    percepts = read_sensor_data(data_file)

    if not percepts:
        print("[WARN] No data found. Creating demo percept...")
        percepts = [{
            'timestamp': '2024-03-01 08:00',
            'location':  'Hyderabad',
            'PM2.5':     '85.0',
            'PM10':      '130.0',
            'NO2':       '45.0',
            'SO2':       '20.0',
            'CO':        '1.2',
            'O3':        '55.0',
        }]

    print(f"[INFO] Loaded {len(percepts)} readings from {data_file}")
    print(f"[INFO] Alert threshold: AQI ≥ {agent.alert_threshold}")

    # Process each percept
    for percept in percepts:
        result = agent.process_percept(percept)
        display_report(result)
        log_result(result)

    print(f"\n[INFO] Log saved to aqi_log.txt")
    print("[INFO] Agent run complete.\n")


if __name__ == "__main__":
    # Look for data file in same directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_file  = os.path.join(script_dir, "sample_data.csv")
    run_agent(data_file)
