[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | **Español**

# De 0 a 65 puntos: una sola escala BWPS, cuatro juegos de parámetros, 65 puntos de diferencia

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-04-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite o descargue este repositorio mediante los tres DOI registrados arriba.

**Entre 36,0 °C y 41,6 °C, y entre 85,9 y 186,7 lpm, la puntuación de Burch-Wartofsky salta de «poco probable» a «muy sugestiva».**

| Campo | Valor |
| --- | --- |
| Tipo de contenido | `data_trend_report` (trend) |
| Dominio | Health & Clinical / 医学临床 (`HC`) |
| Subcategoría | Respiratory & Critical Care / 呼吸与重症 ICU (`HC-04`) |
| Calculadoras relacionadas | 2 |
| ID del artículo | `TRD-02460` |
| Licencia | MIT © TRANSCEND DATA LLC |

## Conclusiones clave

> La misma lógica BWPS produjo 0, 30, 50 y 65 puntos en cuatro juegos de parámetros reproducibles: una diferencia de 65 puntos que cruza las tres bandas de interpretación. El caso de 65 puntos es una referencia de condición extrema y no debe extrapolarse a una población habitual.

### Preguntas respondidas en el informe completo

- **¿Una puntuación BWPS de 0 significa que el paciente no tiene tirotoxicosis?**
- **¿Por qué el adulto mediano puntúa 30 y el grupo mayor y más caliente puntúa 50?**
- **¿Puede usarse un resultado de 65 puntos para declarar tormenta tiroidea en un paciente mayor?**
- **¿Puedo reproducir estos cuatro resultados por mi cuenta?**

## Matriz de fórmulas y parámetros

### Entradas

| Calculadora | Clave de entrada | Tipo | Valor por defecto | Unidad | Unidades permitidas |
| --- | --- | --- | ---: | --- | --- |
| `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120` | `temperature_c` | number | 37 | °C | °C, °F |
| `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120` | `heart_rate` | number | 80 | bpm | bpm |
| `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120` | `atrial_fibrillation` | select | 0 | - | - |
| `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120` | `heart_failure` | select | 0 | - | - |
| `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120` | `mental_status` | select | alert | - | - |
| `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120` | `precipitant_stress` | select | 0 | - | - |
| `f3-lab-05-055--hc-3224` | `sodium` | number | 140 | mmol/L | mmol/L |
| `f3-lab-05-055--hc-3224` | `chloride` | number | 104 | mmol/L | mmol/L |
| `f3-lab-05-055--hc-3224` | `bicarbonate` | number | 24 | mmol/L | mmol/L |
| `f3-lab-05-055--hc-3224` | `albumin` | number | 40 | g/L | g/L, g/dL |
| `f3-lab-05-055--hc-3224` | `phosphate` | number | 1.1 | mmol/L | mmol/L, mg/dL |
| `f3-lab-05-055--hc-3224` | `patient_temperature` | number | 37 | °C | °C, °F |
| `f3-lab-05-055--hc-3224` | `ph` | number | 7.4 | 1 | 1 |
| `f3-lab-05-055--hc-3224` | `paco2` | number | 40 | mmHg | mmHg, kPa |
| `f3-lab-05-055--hc-3224` | `pao2` | number | 90 | mmHg | mmHg, kPa |
| `f3-lab-05-055--hc-3224` | `fio2` | number | 0.21 | 1 | 1 |
| `f3-lab-05-055--hc-3224` | `lactate` | number | 1 | mmol/L | mmol/L, mg/dL |

### Salidas

| Calculadora | Clave de salida | Unidad | Precisión | Salida principal |
| --- | --- | --- | ---: | :---: |
| `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120` | `bwps_score` | points | 0 | ✓ |
| `f3-lab-05-055--hc-3224` | `anion_gap_corrected` | mmol/L | 2 | ✓ |
| `f3-lab-05-055--hc-3224` | `anion_gap_raw` | mmol/L | 2 |  |
| `f3-lab-05-055--hc-3224` | `anion_gap_albumin` | mmol/L | 2 |  |
| `f3-lab-05-055--hc-3224` | `anion_gap_phosphate` | mmol/L | 2 |  |
| `f3-lab-05-055--hc-3224` | `temperature_correction_factor` | 1 | 4 |  |
| `f3-lab-05-055--hc-3224` | `delta_ratio` | 1 | 2 |  |
| `f3-lab-05-055--hc-3224` | `ph_corrected` | 1 | 3 |  |
| `f3-lab-05-055--hc-3224` | `paco2_corrected` | mmHg | 2 |  |
| `f3-lab-05-055--hc-3224` | `pao2_corrected` | mmHg | 2 |  |
| `f3-lab-05-055--hc-3224` | `pf_ratio` | mmHg | 1 |  |

### Fórmulas principales (extraídas de los pasos en src/)

| Calculadora | Fórmula |
| --- | --- |
| `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120` | — |
| `f3-lab-05-055--hc-3224` | `Na, Cl, HCO3, Alb, Pi, T, pH, PaCO2, PaO2, FiO2 -> SI` |
| `f3-lab-05-055--hc-3224` | `AG = Na - (Cl + HCO3)` |
| `f3-lab-05-055--hc-3224` | `AG_alb = AG + 2.5 * (40 - Alb[g/L]) / 10` |
| `f3-lab-05-055--hc-3224` | `AG_Pi = AG_alb + 0.25 * (1.1 - Pi[mmol/L])` |

## Calculadoras relacionadas

Cada calculadora inferior es una implementación real sin dependencias externas en `src/`.

- **[Escala de Burch-Wartofsky (BWPS) para Tirototoxicosis](https://www.supercalculator.top/es/calc/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120)** — `HC-2120` / `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120`
  - Entradas: temperature_c (°C), heart_rate (bpm), atrial_fibrillation (-), heart_failure (-), mental_status (-), precipitant_stress (-)
  - Salidas: bwps_score (points)
  - Referencia normativa: `REF-HC-04` · Código fuente: `src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.js`, `src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.py`
- **[Interpretación de gasometría y equilibrio ácido-base: anión gap (AG) con corrección térmica](https://www.supercalculator.top/es/calc/f3-lab-05-055--hc-3224)** — `HC-3224` / `f3-lab-05-055--hc-3224`
  - Entradas: sodium (mmol/L), chloride (mmol/L), bicarbonate (mmol/L), albumin (g/L), phosphate (mmol/L), patient_temperature (°C), ph (1), paco2 (mmHg), pao2 (mmHg), fio2 (1), lactate (mmol/L)
  - Salidas: anion_gap_corrected (mmol/L), anion_gap_raw (mmol/L), anion_gap_albumin (mmol/L), anion_gap_phosphate (mmol/L), temperature_correction_factor (1), delta_ratio (1), ph_corrected (1), paco2_corrected (mmHg), pao2_corrected (mmHg), pf_ratio (mmHg)
  - Referencia normativa: `F3-CLSIC28` · Código fuente: `src/f3-lab-05-055--hc-3224.js`, `src/f3-lab-05-055--hc-3224.py`

## Estructura del repositorio

```text
0-to-65-points-one-bwps-scale-four-parameter-sets-a-point-spread/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## Informe completo

- Informe completo (informe de comparación de datos): [https://www.supercalculator.top/es/insights/bwps-thyrotoxicosis-age-weight-4-cases-0-to-65-points](https://www.supercalculator.top/es/insights/bwps-thyrotoxicosis-age-weight-4-cases-0-to-65-points)

## Ejecución rápida

```bash
# Ejecutar todas las calculadoras con sus sample_cases
node src/run_all.js

# Una calculadora (Node, CommonJS)
node -e 'const {calculate}=require("./src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.js"); console.log(calculate({"temperature_c":36.8,"heart_rate":78,"atrial_fibrillation":0,"heart_failure":0,"mental_status":"alert","precipitant_stress":0}, {"temperature_c":"°C","heart_rate":"bpm"}));'

# Una calculadora (Python)
python -c "import runpy; m=runpy.run_path('src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.py'); print(m['calculate']({'temperature_c': 36.8, 'heart_rate': 78, 'atrial_fibrillation': 0, 'heart_failure': 0, 'mental_status': 'alert', 'precipitant_stress': 0}, {'temperature_c': '°C', 'heart_rate': 'bpm'}))"
```

## Cita y DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licencia

MIT © TRANSCEND DATA LLC. Véase LICENSE.
