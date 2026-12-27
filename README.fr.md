[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

# De 0 à 65 points : une seule échelle BWPS, quatre jeux de paramètres, 65 points d'écart

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-04-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Citez ou téléchargez ce dépôt via les trois DOI enregistrés ci-dessus.

**Entre 36,0 °C et 41,6 °C, et entre 85,9 et 186,7 bpm, le score de Burch-Wartofsky passe de « peu probable » à « fortement évocateur ».**

| Champ | Valeur |
| --- | --- |
| Type de contenu | `data_trend_report` (trend) |
| Domaine | Health & Clinical / 医学临床 (`HC`) |
| Sous-catégorie | Respiratory & Critical Care / 呼吸与重症 ICU (`HC-04`) |
| Calculateurs associés | 2 |
| ID de l’article | `TRD-02460` |
| Licence | MIT © TRANSCEND DATA LLC |

## Points clés

> La même logique BWPS a produit 0, 30, 50 et 65 points sur quatre jeux de paramètres reproductibles — un écart de 65 points qui traverse les trois bandes d'interprétation. Le cas à 65 points est une référence de condition extrême et ne doit pas être extrapolé à une population courante.

### Questions traitées dans le rapport complet

- **Un score BWPS de 0 signifie-t-il que le patient n'a pas de thyrotoxicose ?**
- **Pourquoi l'adulte médian obtient-il 30 alors que le groupe plus âgé et plus chaud obtient 50 ?**
- **Un résultat de 65 points permet-il de conclure à une tempête thyroïdienne chez un patient âgé ?**
- **Puis-je reproduire ces quatre résultats moi-même ?**

## Matrice des formules et paramètres

### Entrées

| Calculateur | Clé d’entrée | Type | Valeur par défaut | Unité | Unités autorisées |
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

### Sorties

| Calculateur | Clé de sortie | Unité | Précision | Sortie principale |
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

### Formules principales (extraites des étapes src/)

| Calculateur | Formule |
| --- | --- |
| `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120` | — |
| `f3-lab-05-055--hc-3224` | `Na, Cl, HCO3, Alb, Pi, T, pH, PaCO2, PaO2, FiO2 -> SI` |
| `f3-lab-05-055--hc-3224` | `AG = Na - (Cl + HCO3)` |
| `f3-lab-05-055--hc-3224` | `AG_alb = AG + 2.5 * (40 - Alb[g/L]) / 10` |
| `f3-lab-05-055--hc-3224` | `AG_Pi = AG_alb + 0.25 * (1.1 - Pi[mmol/L])` |

## Calculateurs associés

Chaque calculateur ci-dessous est une implémentation réelle sans dépendance externe dans `src/`.

- **[Échelle de Burch-Wartofsky (BWPS) pour la thyrotoxicose](https://www.supercalculator.top/fr/calc/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120)** — `HC-2120` / `burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120`
  - Entrées: temperature_c (°C), heart_rate (bpm), atrial_fibrillation (-), heart_failure (-), mental_status (-), precipitant_stress (-)
  - Sorties: bwps_score (points)
  - Référence normative: `REF-HC-04` · Source: `src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.js`, `src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.py`
- **[Interprétation des gaz du sang et de l'équilibre acido-basique : trou anionique (AG) et correction thermique](https://www.supercalculator.top/fr/calc/f3-lab-05-055--hc-3224)** — `HC-3224` / `f3-lab-05-055--hc-3224`
  - Entrées: sodium (mmol/L), chloride (mmol/L), bicarbonate (mmol/L), albumin (g/L), phosphate (mmol/L), patient_temperature (°C), ph (1), paco2 (mmHg), pao2 (mmHg), fio2 (1), lactate (mmol/L)
  - Sorties: anion_gap_corrected (mmol/L), anion_gap_raw (mmol/L), anion_gap_albumin (mmol/L), anion_gap_phosphate (mmol/L), temperature_correction_factor (1), delta_ratio (1), ph_corrected (1), paco2_corrected (mmHg), pao2_corrected (mmHg), pf_ratio (mmHg)
  - Référence normative: `F3-CLSIC28` · Source: `src/f3-lab-05-055--hc-3224.js`, `src/f3-lab-05-055--hc-3224.py`

## Structure du dépôt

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

## Rapport complet

- Rapport complet (rapport de comparaison de données): [https://www.supercalculator.top/fr/insights/bwps-thyrotoxicosis-age-weight-4-cases-0-to-65-points](https://www.supercalculator.top/fr/insights/bwps-thyrotoxicosis-age-weight-4-cases-0-to-65-points)

## Démarrage rapide

```bash
# Exécuter tous les calculateurs avec leurs sample_cases
node src/run_all.js

# Un calculateur (Node, CommonJS)
node -e 'const {calculate}=require("./src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.js"); console.log(calculate({"temperature_c":36.8,"heart_rate":78,"atrial_fibrillation":0,"heart_failure":0,"mental_status":"alert","precipitant_stress":0}, {"temperature_c":"°C","heart_rate":"bpm"}));'

# Un calculateur (Python)
python -c "import runpy; m=runpy.run_path('src/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120.py'); print(m['calculate']({'temperature_c': 36.8, 'heart_rate': 78, 'atrial_fibrillation': 0, 'heart_failure': 0, 'mental_status': 'alert', 'precipitant_stress': 0}, {'temperature_c': '°C', 'heart_rate': 'bpm'}))"
```

## Citation et DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licence

MIT © TRANSCEND DATA LLC. Voir LICENSE.
