# HLTH-20580: Pure Lean 4 Formal Resolution of HLTH-20580: SARS-CoV-2 and Influenza Vaccine Co-Administration, Dual-Coverage Dominance, and Immunogenicity Tradeoff

[![Verify Lean 4](https://github.com/sntntHb/hlth-20580-covid-flu-coadministration-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20580-covid-flu-coadministration-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25488679.svg)](https://doi.org/10.5281/zenodo.25488679)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20580** (Pasquale Stefanizzi, Silvio Tafuri, and Francesco Paolo Bianchi, *"Immunogenicity of third dose of anti-SARS-CoV-2 vaccine co-administered with influenza vaccine: An open question"*, *Human Vaccines & Immunotherapeutics*, 2022, `doi:10.1080/21645515.2022.2094653`).

## Verification
```bash
lean -o CovidFluCoadministrationResolution.olean CovidFluCoadministrationResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25488679`](https://doi.org/10.5281/zenodo.25488679)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25488678`](https://doi.org/10.5281/zenodo.25488678)
