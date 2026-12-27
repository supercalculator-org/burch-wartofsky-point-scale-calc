[English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 分到 65 分：同一張 BWPS 量表，4 組引數跑出 65 分落差

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-04-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可透過上方三個已註冊 DOI 引用或下載本儲存庫。

**體溫 36.0℃ 與 41.6℃、心率 85.9 與 186.7 bpm 之間，Burch-Wartofsky 評分從「不太可能」直接跳到「高度提示」。**

| 項目 | 值 |
| --- | --- |
| 內容類型 | `data_trend_report` (trend) |
| 所屬領域 | Health & Clinical / 医学临床 (`HC`) |
| 二級子類 | Respiratory & Critical Care / 呼吸与重症 ICU (`HC-04`) |
| 關聯算子 | 2 |
| 文章 ID | `TRD-02460` |
| 授權條款 | MIT © TRANSCEND DATA LLC |

## 核心結論

> 同一套 BWPS 評分邏輯，4 組可復現引數分別得到 0、30、50、65 分——跨度 65 分，跨越全部三個臨床判讀區間。其中 65 分組屬於極端工況邊界參考，不應直接外推為常規人群結論。

### 完整報告中的高頻問題

- **BWPS 得分 0 分代表患者沒有甲狀腺毒症嗎？**
- **為什麼中位成人組 30 分，而體溫更高的高齡組反而 50 分？**
- **65 分可以直接用來判斷某位高齡患者是甲狀腺危象嗎？**
- **這四組引數可以自己復現嗎？**

## 公式與參數對照表

### 輸入參數

| 算子 | 入參鍵 | 類型 | 預設值 | 單位 | 允許單位 |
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

### 輸出結果

| 算子 | 出參鍵 | 單位 | 精度 | 主輸出 |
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

### 核心公式（摘自 src/ 分步計算）

| 算子 | 公式 |
| --- | --- |
| `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120` | — |
| `f3-lab-05-055--hc-3224` | `Na, Cl, HCO3, Alb, Pi, T, pH, PaCO2, PaO2, FiO2 -> SI` |
| `f3-lab-05-055--hc-3224` | `AG = Na - (Cl + HCO3)` |
| `f3-lab-05-055--hc-3224` | `AG_alb = AG + 2.5 * (40 - Alb[g/L]) / 10` |
| `f3-lab-05-055--hc-3224` | `AG_Pi = AG_alb + 0.25 * (1.1 - Pi[mmol/L])` |

## 關聯算子清單

下列算子均在 `src/` 中提供真實、零外部依賴的實作。

- **[Burch-Wartofsky Point Scale (BWPS) 甲狀腺危象評分計算器](https://www.supercalculator.top/zh-tw/calc/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120)** — `HC-2120` / `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120`
  - 輸入參數: temperature_c (°C), heart_rate (bpm), atrial_fibrillation (-), heart_failure (-), mental_status (-), precipitant_stress (-)
  - 輸出結果: bwps_score (points)
  - 標準依據: `REF-HC-04` · 原始碼: `src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.js`, `src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.py`
- **[血氣分析與酸鹼平衡判讀：陰離子間隙（AG）與體溫校正係數](https://www.supercalculator.top/zh-tw/calc/f3-lab-05-055--hc-3224)** — `HC-3224` / `f3-lab-05-055--hc-3224`
  - 輸入參數: sodium (mmol/L), chloride (mmol/L), bicarbonate (mmol/L), albumin (g/L), phosphate (mmol/L), patient_temperature (°C), ph (1), paco2 (mmHg), pao2 (mmHg), fio2 (1), lactate (mmol/L)
  - 輸出結果: anion_gap_corrected (mmol/L), anion_gap_raw (mmol/L), anion_gap_albumin (mmol/L), anion_gap_phosphate (mmol/L), temperature_correction_factor (1), delta_ratio (1), ph_corrected (1), paco2_corrected (mmHg), pao2_corrected (mmHg), pf_ratio (mmHg)
  - 標準依據: `F3-CLSIC28` · 原始碼: `src/f3-lab-05-055--hc-3224.js`, `src/f3-lab-05-055--hc-3224.py`

## 儲存庫結構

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

## 完整報告

- 完整報告 (資料對比報告): [https://www.supercalculator.top/zh-tw/insights/bwps-thyrotoxicosis-age-weight-4-cases-0-to-65-points](https://www.supercalculator.top/zh-tw/insights/bwps-thyrotoxicosis-age-weight-4-cases-0-to-65-points)

## 快速執行

```bash
# 用 sample_cases 串聯執行全部算子
node src/run_all.js

# 單一算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.js"); console.log(calculate({"temperature_c":36.8,"heart_rate":78,"atrial_fibrillation":0,"heart_failure":0,"mental_status":"alert","precipitant_stress":0}, {"temperature_c":"°C","heart_rate":"bpm"}));'

# 單一算子（Python）
python -c "import runpy; m=runpy.run_path('src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.py'); print(m['calculate']({'temperature_c': 36.8, 'heart_rate': 78, 'atrial_fibrillation': 0, 'heart_failure': 0, 'mental_status': 'alert', 'precipitant_stress': 0}, {'temperature_c': '°C', 'heart_rate': 'bpm'}))"
```

## 引用與 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 授權條款

MIT © TRANSCEND DATA LLC. 詳見 LICENSE。
