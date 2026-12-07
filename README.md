# Synthetic AML MRD analysis — teaching repository

**All cases, identifiers, measurements, and trajectories are synthetic/fabricated. No real patient data are included.** This standalone project illustrates longitudinal measurable residual disease (MRD) data and simple log-reduction plots. It is not clinical guidance.

## Contents
- `docs/MRD_analysis_AML_tutorial.md` — background, methods, example timepoints and thresholds, treatment-context overview, limitations, and worked synthetic cases.
- `data/synthetic_mrd.csv` — three fabricated case trajectories with assay, timepoint, and MRD values.
- `scripts/plot_mrd.py` — plots MRD percentage and log10 reduction from each synthetic baseline.
- `LICENSE.txt` — use and safety note.

## Run
Requires Python 3 and `matplotlib`:

```sh
python3 scripts/plot_mrd.py
```

From the repository root, this writes `results/synthetic_mrd_kinetics.png`. All values and cut-offs in the dataset are pedagogical; the tutorial explains why real thresholds are assay- and context-specific.
