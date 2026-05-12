# RainUSE Nexus 💧
### Automated Rainwater Harvesting Prospecting Engine

A hackathon-ready web application that identifies high-value commercial buildings
for rainwater harvesting systems across the continental United States.

---

## Architecture

```
Satellite/CV Detection (simulated)
        ↓
Data Enrichment (Environmental + Financial + ESG)
        ↓
Viability Score Engine
        ↓
Express REST API  ←→  React-like Frontend Dashboard
```

---

## Quick Start

### Option A — Frontend Only (Zero Dependencies)

Just open `rainuse-nexus.html` in any modern browser.
The entire data engine, scoring logic, and map are self-contained.
No server needed for the demo.

### Option B — Full Stack (Frontend + Backend API)

**Step 1 — Install dependencies**
```bash
npm install
```

**Step 2 — Start the API server**
```bash
npm start
# or for hot-reload during development:
npm run dev
```

API runs at: `http://localhost:3001`

**Step 3 — Open the frontend**
```
Open rainuse-nexus.html in your browser
```

The frontend is pre-wired to work standalone. To connect it to the live API,
set the `API_BASE` constant at the top of the script block in the HTML to:
```js
const API_BASE = 'http://localhost:3001';
```
Then replace `ALL_BUILDINGS` assignment with a fetch call to `/buildings`.

---

## API Endpoints

### GET /buildings
Filters all buildings in the dataset.

**Query parameters:**
| Param | Type | Example |
|---|---|---|
| state | string | `TX` |
| min_viability_score | number | `60` |
| min_roof_size | number | `100000` |
| cooling_tower | boolean | `true` |
| high_esg | boolean | `true` |
| search | string | `Amazon` |

**Example:**
```
GET /buildings?state=TX&min_viability_score=65&cooling_tower=true
```

---

### GET /buildings/:id
Full breakdown of a single building including score component weights.

```json
{
  "id": 1,
  "name": "Amazon Fulfillment Center",
  "state": "TX",
  "city": "Houston",
  "roof_size_sqft": 198432,
  "large_roof": true,
  "cooling_tower": true,
  "detection_confidence": 87,
  "water_potential_gal": 3299408,
  "annual_savings": 41234,
  "roi": 28.5,
  "esg_score": 72,
  "viability_score": 76,
  "score_breakdown": {
    "water_potential_component": 8.2,
    "financial_roi_component": 29.9,
    "esg_component": 14.4,
    "confidence_component": 17.4,
    "total": 76
  }
}
```

---

### GET /top-buildings?state=TX
Returns top 10 buildings sorted by Viability Score.
Omit state to get top 10 per every state.

---

### GET /metrics
Aggregate statistics.

```json
{
  "total_buildings": 94,
  "total_water_savings_billion_gal": 1.847,
  "total_annual_savings_usd": 3241890,
  "avg_viability_score": 58.3,
  "high_value_buildings": 31,
  "large_roof_count": 42,
  "cooling_tower_count": 51,
  "hot_leads": 18,
  "state_ranking": [...]
}
```

---

## Viability Score Formula

```
ViabilityScore =
  (0.30 × WaterPotentialNorm) +
  (0.30 × FinancialROINorm)   +
  (0.20 × ESGScore)           +
  (0.20 × DetectionConfidence)
```

All components are normalized to 0–100 before combining.

### Component Sources
| Component | Data Source |
|---|---|
| Water Potential | ARCSA formula: `roof_sqft × rainfall_in × 0.623 × efficiency` |
| Financial ROI | Water + sewage rates (worldpopulationreview.com) × TCEQ/state incentive |
| ESG Score | SBTi sector benchmarks (sciencebasedtargets.org) |
| Detection Confidence | Simulated CV satellite detection output |

---

## Dataset

- **94 buildings** across 15 US states
- Deterministic (seeded RNG — same dataset every run)
- Each building includes:
  - CV detection outputs (roof size, cooling tower, confidence)
  - Environmental data (rainfall, water potential)
  - Financial data (water cost, sewage cost, tax incentive, ROI, payback)
  - ESG score (sector-benchmarked)
  - Computed Viability Score

---

## Tech Stack

**Frontend:** Vanilla HTML/CSS/JS, Leaflet.js (maps), Chart.js (charts)
**Backend:** Node.js, Express
**Data:** Static seeded dataset (no database required)

---

## Project Structure

```
├── rainuse-nexus.html   ← Standalone frontend (open in browser)
├── server.js            ← Express API backend
├── package.json         ← Node dependencies
└── README.md
```
