# Auto-exported from items_workspaces/HC-2120.json -> implementation.python_code
# Calculator HC-2120 | slug burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120 | https://www.supercalculator.top/calc/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120
# Standard ref: REF-HC-04
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    steps = []
    if inputs is None:
        inputs = {}
    if units is None:
        units = {}

    def safe_get(d, key, default):
        if d and key in d and d[key] is not None:
            return d[key]
        return default

    # Step 1: Temperature
    temp_raw = safe_get(inputs, 'temperature_c', 37.0)
    temp_unit = safe_get(units, 'temperature_c', '°C')
    temp_c = float(temp_raw)
    if temp_unit == '°F':
        temp_c = (temp_raw - 32) * 5.0 / 9.0
    temp_c = max(35.0, min(42.0, temp_c))
    if temp_c >= 40.0:
        temp_score = 30
    elif temp_c >= 39.5:
        temp_score = 25
    elif temp_c >= 38.9:
        temp_score = 20
    elif temp_c >= 38.3:
        temp_score = 15
    elif temp_c >= 37.8:
        temp_score = 10
    elif temp_c >= 37.2:
        temp_score = 5
    else:
        temp_score = 0
    steps.append({'step_no': 1, 'key': 'temp_score', 'formula': 'Temperature Score', 'substituted': f'T={temp_c:.1f}°C', 'value': temp_score, 'unit': 'pts'})

    # Step 2: Heart Rate
    hr = max(40, min(220, int(safe_get(inputs, 'heart_rate', 80))))
    if hr >= 140:
        hr_score = 25
    elif hr >= 130:
        hr_score = 20
    elif hr >= 120:
        hr_score = 15
    elif hr >= 110:
        hr_score = 10
    elif hr >= 90:
        hr_score = 5
    else:
        hr_score = 0
    steps.append({'step_no': 2, 'key': 'hr_score', 'formula': 'Heart Rate Score', 'substituted': f'HR={hr}bpm', 'value': hr_score, 'unit': 'pts'})

    # Step 3: AF
    af = safe_get(inputs, 'atrial_fibrillation', 0)
    af_score = 10 if (af == 1 or af == '1' or af is True) else 0
    steps.append({'step_no': 3, 'key': 'af_score', 'formula': 'AF Score', 'substituted': f'AF={af}', 'value': af_score, 'unit': 'pts'})

    # Step 4: CHF
    hf = safe_get(inputs, 'heart_failure', 0)
    hf_score = 10 if (hf == 1 or hf == '1' or hf is True) else 0
    steps.append({'step_no': 4, 'key': 'hf_score', 'formula': 'CHF Score', 'substituted': f'CHF={hf}', 'value': hf_score, 'unit': 'pts'})

    # Step 5: Mental Status
    ms = safe_get(inputs, 'mental_status', 'alert')
    if ms == 'lethargy':
        ms_score = 20
    elif ms == 'agitation':
        ms_score = 10
    else:
        ms_score = 0
    steps.append({'step_no': 5, 'key': 'ms_score', 'formula': 'Mental Status Score', 'substituted': f'MS={ms}', 'value': ms_score, 'unit': 'pts'})

    # Step 6: Precipitant
    ps = safe_get(inputs, 'precipitant_stress', 0)
    ps_score = 10 if (ps == 1 or ps == '1' or ps is True) else 0
    steps.append({'step_no': 6, 'key': 'ps_score', 'formula': 'Precipitant Score', 'substituted': f'PS={ps}', 'value': ps_score, 'unit': 'pts'})

    # Step 7: Total
    total = temp_score + hr_score + af_score + hf_score + ms_score + ps_score
    steps.append({'step_no': 7, 'key': 'bwps_score', 'formula': 'BWPS = Temp + HR + AF + CHF + MS + Precipitant', 'substituted': f'{temp_score}+{hr_score}+{af_score}+{hf_score}+{ms_score}+{ps_score}', 'value': total, 'unit': 'pts'})

    # Step 8: Threshold
    if total >= 45:
        status = 'critical'
        trig = 2
    elif total >= 25:
        status = 'warning'
        trig = 1
    else:
        status = 'safe'
        trig = 0
    steps.append({'step_no': 8, 'key': 'status', 'formula': 'Threshold: <25 safe, 25-44 warning, >=45 critical', 'substituted': f'BWPS={total}', 'value': status, 'unit': ''})

    return {'outputs': {'bwps_score': total}, 'steps': steps, 'status': status, 'triggered_threshold_index': trig}

if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'temperature_c': 36.8, 'heart_rate': 78, 'atrial_fibrillation': 0, 'heart_failure': 0, 'mental_status': 'alert', 'precipitant_stress': 0}, {'temperature_c': '°C', 'heart_rate': 'bpm'}), ensure_ascii=False, indent=2))
