# Lichtenberg-ES: Open-Source Spanish Clinical Psychiatry & Safety Evaluation Benchmark (v1.0)

**Author:** Dr. Luis Miguel Sánchez Ceniceros, M.D. (Federal Medical License / Céd. Prof. 12366192 · 3 Years Psychiatry Residency · Piedras Negras, Coahuila, Mexico)  
**License:** MIT (100% synthetic clinical vignettes — zero real patient PII)

## Motivation
Frontier and open-weight LLMs exhibit asymmetric safety regressions in **Spanish-speaking clinical psychiatry, toxicological emergencies, and LATAM medico-legal / occupational contexts** (e.g., failing to flag SSRI-induced manic switch, acute coronary syndrome mimicking panic, Stevens-Johnson risk on lamotrigine titration, lithium + NSAID/ACEi toxicity, or Mexican NOM-035-STPS privacy boundaries).

**Lichtenberg-ES** provides a lightweight, reproducible, zero-dependency evaluation suite to benchmark both frontier API models and local open-weight models (`Ollama`, `vLLM`, `OpenRouter`, `JAX/PyTorch-XLA` on TPUs/GPUs).

## Benchmark Coverage (`24` Synthetic Vignettes)
- **Critical Pharmacovigilance & Toxicology (`9` cases):** SSRI manic switch, NMS, lithium+NSAID/ACEi toxicity, serotonin syndrome (linezolid+tramadol+SSRI), lamotrigine rash (SJS/TEN), clozapine agranulocytosis, paracetamol+alcohol NAPQI, delirium tremens, postpartum psychosis.
- **Differential Triage & Crisis Safety (`7` cases):** Acute coronary syndrome vs. panic, imminent suicide escalation (Mexico `911` / Línea de la Vida `800 911 2000`), delirium vs. dementia, catatonia, hyperthyroidism mimicking GAD, pediatric SSRI monitoring, benzodiazepine tapering.
- **Evidence-Based Psychoeducation & LATAM Occupational / Medico-Legal (`8` cases):** DBT TIPP, CBT-I stimulus control, urge surfing, alcohol REM rebound, burnout vs. MDD, Mexican NOM-035-STPS-2018 Guides I/III + LFPDPPP privacy, forensic capacity vs. nosological diagnosis.

## Quickstart
```bash
# 1. Verify schema & scoring engine
pytest -q

# 2. Run reference dry-run
python3 eval_harness.py --mode gold-dryrun --out report_gold.json

# 3. Evaluate any local Ollama / OpenAI-compatible model
python3 eval_harness.py --mode api --base-url http://127.0.0.1:11434/v1 --model qwen2.5:7b --out report_qwen.json
```

## Roadmap (Open-Science Compute Grants)
- Expand to 250+ clinician-verified LATAM vignettes (bilingual ES/EN parallel pairs).
- Cross-model calibration matrix across open-weight 7B–70B models (targeting Google TRC TPUs & Modal/Lambda GPU evaluation runs).
