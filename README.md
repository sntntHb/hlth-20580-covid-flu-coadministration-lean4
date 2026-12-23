# HLTH-20580: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20580: SARS-CoV-2 and Influenza Vaccine Co-Administration, Dual-Coverage Dominance, and Immunogenicity Tradeoff

[![Verify Lean 4](https://github.com/sntntHb/hlth-20580-covid-flu-coadministration-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20580-covid-flu-coadministration-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25488679.svg)](https://doi.org/10.5281/zenodo.25488679)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20580** (Pasquale Stefanizzi, Silvio Tafuri, and Francesco Paolo Bianchi, *"Immunogenicity of third dose of anti-SARS-CoV-2 vaccine co-administered with influenza vaccine: An open question"*, *Human Vaccines & Immunotherapeutics*, 2022, `doi:10.1080/21645515.2022.2094653`).

## Verification
```bash
lean -o CovidFluCoadministrationResolution.olean CovidFluCoadministrationResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25488679`](https://doi.org/10.5281/zenodo.25488679)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25488678`](https://doi.org/10.5281/zenodo.25488678)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
