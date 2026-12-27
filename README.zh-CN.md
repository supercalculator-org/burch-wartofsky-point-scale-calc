[English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 分到 65 分：同一张 BWPS 量表，4 组参数跑出 65 分落差

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-04-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可通过上方三个已注册 DOI 引用或下载本仓库。

**体温 36.0℃ 与 41.6℃、心率 85.9 与 186.7 bpm 之间，Burch-Wartofsky 评分从「不太可能」直接跳到「高度提示」。**

| 项目 | 值 |
| --- | --- |
| 内容类型 | `data_trend_report` (trend) |
| 所属领域 | Health & Clinical / 医学临床 (`HC`) |
| 二级子类 | Respiratory & Critical Care / 呼吸与重症 ICU (`HC-04`) |
| 关联算子 | 2 |
| 文章 ID | `TRD-02460` |
| 许可证 | MIT © TRANSCEND DATA LLC |

## 核心结论

> 同一套 BWPS 评分逻辑，4 组可复现参数分别得到 0、30、50、65 分——跨度 65 分，跨越全部三个临床判读区间。其中 65 分组属于极端工况边界参考，不应直接外推为常规人群结论。

### 完整报告中的高频问题

- **BWPS 得分 0 分代表患者没有甲状腺毒症吗？**
- **为什么中位成人组 30 分，而体温更高的高龄组反而 50 分？**
- **65 分可以直接用来判断某位高龄患者是甲状腺危象吗？**
- **这四组参数可以自己复现吗？**

## 公式与参数对照表

### 输入参数

| 算子 | 入参键 | 类型 | 默认值 | 单位 | 允许单位 |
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

### 输出结果

| 算子 | 出参键 | 单位 | 精度 | 主输出 |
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

### 核心公式（摘自 src/ 分步计算）

| 算子 | 公式 |
| --- | --- |
| `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120` | — |
| `f3-lab-05-055--hc-3224` | `Na, Cl, HCO3, Alb, Pi, T, pH, PaCO2, PaO2, FiO2 -> SI` |
| `f3-lab-05-055--hc-3224` | `AG = Na - (Cl + HCO3)` |
| `f3-lab-05-055--hc-3224` | `AG_alb = AG + 2.5 * (40 - Alb[g/L]) / 10` |
| `f3-lab-05-055--hc-3224` | `AG_Pi = AG_alb + 0.25 * (1.1 - Pi[mmol/L])` |

## 关联算子列表

下列算子均在 `src/` 中提供真实、零外部依赖的实现。

- **[Burch-Wartofsky Point Scale (BWPS) 甲状腺危象评分计算器](https://www.supercalculator.top/zh-cn/calc/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120)** — `HC-2120` / `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120`
  - 输入参数: temperature_c (°C), heart_rate (bpm), atrial_fibrillation (-), heart_failure (-), mental_status (-), precipitant_stress (-)
  - 输出结果: bwps_score (points)
  - 标准依据: `REF-HC-04` · 源码: `src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.js`, `src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.py`
- **[血气分析与酸碱平衡判读：阴离子间隙（AG）与体温校正系数](https://www.supercalculator.top/zh-cn/calc/f3-lab-05-055--hc-3224)** — `HC-3224` / `f3-lab-05-055--hc-3224`
  - 输入参数: sodium (mmol/L), chloride (mmol/L), bicarbonate (mmol/L), albumin (g/L), phosphate (mmol/L), patient_temperature (°C), ph (1), paco2 (mmHg), pao2 (mmHg), fio2 (1), lactate (mmol/L)
  - 输出结果: anion_gap_corrected (mmol/L), anion_gap_raw (mmol/L), anion_gap_albumin (mmol/L), anion_gap_phosphate (mmol/L), temperature_correction_factor (1), delta_ratio (1), ph_corrected (1), paco2_corrected (mmHg), pao2_corrected (mmHg), pf_ratio (mmHg)
  - 标准依据: `F3-CLSIC28` · 源码: `src/f3-lab-05-055--hc-3224.js`, `src/f3-lab-05-055--hc-3224.py`

## 仓库结构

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

## 完整报告

- 完整报告 (数据对比报告): [https://www.supercalculator.top/zh-cn/insights/bwps-thyrotoxicosis-age-weight-4-cases-0-to-65-points](https://www.supercalculator.top/zh-cn/insights/bwps-thyrotoxicosis-age-weight-4-cases-0-to-65-points)

## 快速运行

```bash
# 用 sample_cases 串联运行全部算子
node src/run_all.js

# 单个算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.js"); console.log(calculate({"temperature_c":36.8,"heart_rate":78,"atrial_fibrillation":0,"heart_failure":0,"mental_status":"alert","precipitant_stress":0}, {"temperature_c":"°C","heart_rate":"bpm"}));'

# 单个算子（Python）
python -c "import runpy; m=runpy.run_path('src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.py'); print(m['calculate']({'temperature_c': 36.8, 'heart_rate': 78, 'atrial_fibrillation': 0, 'heart_failure': 0, 'mental_status': 'alert', 'precipitant_stress': 0}, {'temperature_c': '°C', 'heart_rate': 'bpm'}))"
```

## 引用与 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 许可证

MIT © TRANSCEND DATA LLC. 详见 LICENSE。
