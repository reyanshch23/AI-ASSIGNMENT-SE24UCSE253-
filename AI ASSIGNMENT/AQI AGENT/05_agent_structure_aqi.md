# Q5. Structure of an Agent — AQI Agent Example

## General Agent Structure

```
┌─────────────────────────────────────────────────────────────────┐
│                         AGENT                                    │
│                                                                  │
│   ┌──────────────┐     ┌─────────────────────────────────────┐  │
│   │   Sensors    │────►│           Agent Program              │  │
│   └──────────────┘     │                                     │  │
│                         │  ┌─────────────────────────────┐   │  │
│                         │  │     Internal State / Model  │   │  │
│                         │  └─────────────────────────────┘  │  │
│                         │                                     │  │
│                         │  ┌─────────────────────────────┐   │  │
│                         │  │   Decision / Rule Engine    │   │  │
│                         │  └─────────────────────────────┘  │  │
│                         └────────────────────┬────────────────┘  │
│                                              │                   │
│   ┌──────────────┐                           │                   │
│   │  Actuators   │◄──────────────────────────┘                   │
│   └──────────────┘                                               │
└─────────────────────────────────────────────────────────────────┘
                    │                    ▲
                    ▼                    │
            ┌──────────────────────────────────┐
            │          ENVIRONMENT              │
            │   (Atmosphere, sensor network)    │
            └──────────────────────────────────┘
```

---

## AQI Agent — Detailed Structure

### Type: Model-Based Reflex Agent (scalable to Utility-Based / Learning Agent)

### PEAS Recap
- **Performance:** Accurate AQI classification + timely alerts
- **Environment:** Urban/rural air, pollutant sources (vehicles, factories, weather)
- **Actuators:** Display, notification, log, purifier control
- **Sensors:** PM2.5, PM10, CO, NO₂, SO₂, O₃, temperature, humidity

---

### Sensors (Input Layer)
```
Real-world sensors OR data file (CSV/JSON):
  ├── PM2.5  (µg/m³)
  ├── PM10   (µg/m³)
  ├── CO     (mg/m³)
  ├── NO₂    (µg/m³)
  ├── SO₂    (µg/m³)
  └── O₃     (µg/m³)
```

### Internal State / Model
```
  ├── Last 24-hour readings (for trend analysis)
  ├── Calibration constants for each sensor
  ├── CPCB AQI breakpoint table
  └── Location metadata (city, station ID)
```

### Agent Program Logic
```
  Step 1: Read percept (sensor data row)
  Step 2: For each pollutant, calculate sub-AQI using CPCB formula
  Step 3: AQI = max(all sub-AQIs)
  Step 4: Classify AQI into category
  Step 5: Generate recommendation
  Step 6: Trigger actuators (display, alert, log)
```

### AQI Calculation Formula (CPCB Standard):
```
AQI_p = [(IHi - ILo) / (BPHi - BPLo)] × (Cp - BPLo) + ILo

Where:
  Cp   = Pollutant concentration
  BPHi = Breakpoint concentration ≥ Cp
  BPLo = Breakpoint concentration ≤ Cp
  IHi  = AQI value at BPHi
  ILo  = AQI value at BPLo
```

### AQI Categories:
| AQI Range | Category | Colour | Health Impact |
|---|---|---|---|
| 0–50 | Good | Green | Minimal |
| 51–100 | Satisfactory | Yellow | Minor breathing for sensitive |
| 101–200 | Moderate | Orange | Breathing discomfort |
| 201–300 | Poor | Red | Discomfort to most people |
| 301–400 | Very Poor | Purple | Respiratory illness |
| 401–500 | Severe | Maroon | Affects healthy people; serious for sensitive |

### Actuators (Output Layer)
```
  ├── Console/Display: Print AQI + Category + Recommendation
  ├── Alert: If AQI > 200 → trigger warning notification
  ├── Log: Write timestamped record to output file
  └── (Future) Control: Signal to air purifiers
```

---

## Scalability Design

| Phase | Feature Added |
|---|---|
| Phase 1 (Now) | Simple reflex — reads file, computes AQI, displays |
| Phase 2 | Model-based — tracks history, detects trends |
| Phase 3 | Utility-based — balances alert frequency vs accuracy |
| Phase 4 | Learning — adapts to local pollution patterns |
| Phase 5 | Multi-agent — coordinates across city-wide sensor network |
