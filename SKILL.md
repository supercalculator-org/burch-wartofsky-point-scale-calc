---
name: 0-to-65-points-one-bwps-scale-four-parameter-sets-a-point-spread
description: 'Data comparison report: 0 to 65 Points: One BWPS Scale, Four Parameter Sets, a 65-Point Spread. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '0 to 65 Points: One BWPS Scale, Four Parameter Sets, a 65-Point Spread'
  - 'Burch-Wartofsky Point Scale'
  - 'BWPS thyrotoxicosis'
  - 'thyroid storm score'
  - 'ICU scoring scale'
  - 'temperature heart rate score'
  - 'burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120'
  - 'f3-lab-05-055--hc-3224'
---

# 0 to 65 Points: One BWPS Scale, Four Parameter Sets, a 65-Point Spread

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-04-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

Between 36.0°C and 41.6°C, and between 85.9 and 186.7 bpm, the Burch-Wartofsky score jumps from unlikely to highly suggestive.

Domain: **Health & Clinical / 医学临床** (`HC`), sub-category `HC-04` (Respiratory & Critical Care). Article `TRD-02460`, key `bwps-thyrotoxicosis-age-weight-4-cases-0-to-65-points`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `HC-2120` — Burch-Wartofsky Point Scale (BWPS) for Thyrotoxicosis

- Slug: `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120` · Site: https://www.supercalculator.top/calc/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120 · Standard: `REF-HC-04`
- Source: `src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.js` / `src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.py`
- Inputs:
  - `temperature_c` (number, default `37`, unit `°C`, allowed: °C / °F)
  - `heart_rate` (number, default `80`, unit `bpm`, allowed: bpm)
  - `atrial_fibrillation` (select, default `0`, unit `-`, allowed: -)
  - `heart_failure` (select, default `0`, unit `-`, allowed: -)
  - `mental_status` (select, default `alert`, unit `-`, allowed: -)
  - `precipitant_stress` (select, default `0`, unit `-`, allowed: -)
- Outputs:
  - `bwps_score` (unit `points`, precision 0, PRIMARY)

### `HC-3224` — Blood Gas & Acid-Base Interpretation: Anion Gap (AG) with Temperature Correction

- Slug: `f3-lab-05-055--hc-3224` · Site: https://www.supercalculator.top/calc/f3-lab-05-055--hc-3224 · Standard: `F3-CLSIC28`
- Source: `src/f3-lab-05-055--hc-3224.js` / `src/f3-lab-05-055--hc-3224.py`
- Inputs:
  - `sodium` (number, default `140`, unit `mmol/L`, allowed: mmol/L)
  - `chloride` (number, default `104`, unit `mmol/L`, allowed: mmol/L)
  - `bicarbonate` (number, default `24`, unit `mmol/L`, allowed: mmol/L)
  - `albumin` (number, default `40`, unit `g/L`, allowed: g/L / g/dL)
  - `phosphate` (number, default `1.1`, unit `mmol/L`, allowed: mmol/L / mg/dL)
  - `patient_temperature` (number, default `37`, unit `°C`, allowed: °C / °F)
  - `ph` (number, default `7.4`, unit `1`, allowed: 1)
  - `paco2` (number, default `40`, unit `mmHg`, allowed: mmHg / kPa)
  - `pao2` (number, default `90`, unit `mmHg`, allowed: mmHg / kPa)
  - `fio2` (number, default `0.21`, unit `1`, allowed: 1)
  - `lactate` (number, default `1`, unit `mmol/L`, allowed: mmol/L / mg/dL)
- Outputs:
  - `anion_gap_corrected` (unit `mmol/L`, precision 2, PRIMARY)
  - `anion_gap_raw` (unit `mmol/L`, precision 2)
  - `anion_gap_albumin` (unit `mmol/L`, precision 2)
  - `anion_gap_phosphate` (unit `mmol/L`, precision 2)
  - `temperature_correction_factor` (unit `1`, precision 4)
  - `delta_ratio` (unit `1`, precision 2)
  - `ph_corrected` (unit `1`, precision 3)
  - `paco2_corrected` (unit `mmHg`, precision 2)
  - `pao2_corrected` (unit `mmHg`, precision 2)
  - `pf_ratio` (unit `mmHg`, precision 1)
- Formulas:
  - `Na, Cl, HCO3, Alb, Pi, T, pH, PaCO2, PaO2, FiO2 -> SI`
  - `AG = Na - (Cl + HCO3)`
  - `AG_alb = AG + 2.5 * (40 - Alb[g/L]) / 10`
  - `AG_Pi = AG_alb + 0.25 * (1.1 - Pi[mmol/L])`

## When to use

- Answering quantitative questions in Health & Clinical / Respiratory & Critical Care, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.js"); console.log(calculate({"temperature_c":36.8,"heart_rate":78,"atrial_fibrillation":0,"heart_failure":0,"mental_status":"alert","precipitant_stress":0}, {"temperature_c":"°C","heart_rate":"bpm"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.py'); print(m['calculate']({'temperature_c': 36.8, 'heart_rate': 78, 'atrial_fibrillation': 0, 'heart_failure': 0, 'mental_status': 'alert', 'precipitant_stress': 0}, {'temperature_c': '°C', 'heart_rate': 'bpm'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/bwps-thyrotoxicosis-age-weight-4-cases-0-to-65-points
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC
