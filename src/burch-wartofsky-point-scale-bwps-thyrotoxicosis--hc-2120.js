/* eslint-disable */
// Auto-exported from items_workspaces/HC-2120.json -> implementation.js_code
// Calculator HC-2120 | slug burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120 | https://www.supercalculator.top/calc/burch-wartofsky-point-scale-bwps-thyrotoxicosis--hc-2120
// Standard ref: REF-HC-04
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const steps = [];
  const safeGet = (obj, key, def) => (obj && obj[key] !== undefined && obj[key] !== null) ? obj[key] : def;
  const u = units || {};

  // --- Step 1: Temperature normalization & scoring ---
  let tempRaw = safeGet(inputs, 'temperature_c', 37.0);
  let tempUnit = safeGet(u, 'temperature_c', '°C');
  let tempC = tempRaw;
  if (tempUnit === '°F') {
    tempC = (tempRaw - 32) * 5.0 / 9.0;
  }
  tempC = Math.max(35.0, Math.min(42.0, tempC));
  let tempScore = 0;
  if (tempC >= 40.0) tempScore = 30;
  else if (tempC >= 39.5) tempScore = 25;
  else if (tempC >= 38.9) tempScore = 20;
  else if (tempC >= 38.3) tempScore = 15;
  else if (tempC >= 37.8) tempScore = 10;
  else if (tempC >= 37.2) tempScore = 5;
  else tempScore = 0;
  steps.push({ step_no: 1, key: 'temp_score', formula: 'Temperature Score', substituted: 'T=' + tempC.toFixed(1) + '°C', value: tempScore, unit: 'pts' });

  // --- Step 2: Heart rate scoring ---
  const hr = Math.max(40, Math.min(220, safeGet(inputs, 'heart_rate', 80)));
  let hrScore = 0;
  if (hr >= 140) hrScore = 25;
  else if (hr >= 130) hrScore = 20;
  else if (hr >= 120) hrScore = 15;
  else if (hr >= 110) hrScore = 10;
  else if (hr >= 90) hrScore = 5;
  else hrScore = 0;
  steps.push({ step_no: 2, key: 'hr_score', formula: 'Heart Rate Score', substituted: 'HR=' + hr + 'bpm', value: hrScore, unit: 'pts' });

  // --- Step 3: Atrial fibrillation ---
  const af = safeGet(inputs, 'atrial_fibrillation', 0);
  const afScore = (af === 1 || af === '1' || af === true) ? 10 : 0;
  steps.push({ step_no: 3, key: 'af_score', formula: 'AF Score', substituted: 'AF=' + af, value: afScore, unit: 'pts' });

  // --- Step 4: Heart failure ---
  const hf = safeGet(inputs, 'heart_failure', 0);
  const hfScore = (hf === 1 || hf === '1' || hf === true) ? 10 : 0;
  steps.push({ step_no: 4, key: 'hf_score', formula: 'CHF Score', substituted: 'CHF=' + hf, value: hfScore, unit: 'pts' });

  // --- Step 5: Mental status ---
  const ms = safeGet(inputs, 'mental_status', 'alert');
  let msScore = 0;
  if (ms === 'lethargy') msScore = 20;
  else if (ms === 'agitation') msScore = 10;
  else msScore = 0;
  steps.push({ step_no: 5, key: 'ms_score', formula: 'Mental Status Score', substituted: 'MS=' + ms, value: msScore, unit: 'pts' });

  // --- Step 6: Precipitant stress ---
  const ps = safeGet(inputs, 'precipitant_stress', 0);
  const psScore = (ps === 1 || ps === '1' || ps === true) ? 10 : 0;
  steps.push({ step_no: 6, key: 'ps_score', formula: 'Precipitant Score', substituted: 'PS=' + ps, value: psScore, unit: 'pts' });

  // --- Step 7: Total BWPS ---
  const total = tempScore + hrScore + afScore + hfScore + msScore + psScore;
  steps.push({ step_no: 7, key: 'bwps_score', formula: 'BWPS = Temp + HR + AF + CHF + MS + Precipitant', substituted: tempScore + '+' + hrScore + '+' + afScore + '+' + hfScore + '+' + msScore + '+' + psScore, value: total, unit: 'pts' });

  // --- Step 8: Threshold ---
  let status = 'safe';
  let trig = 0;
  if (total >= 45) { status = 'critical'; trig = 2; }
  else if (total >= 25) { status = 'warning'; trig = 1; }
  steps.push({ step_no: 8, key: 'status', formula: 'Threshold: <25 safe, 25-44 warning, >=45 critical', substituted: 'BWPS=' + total, value: status, unit: '' });

  return { outputs: { bwps_score: total }, steps: steps, status: status, triggered_threshold_index: trig };
}

module.exports = { calculate };
