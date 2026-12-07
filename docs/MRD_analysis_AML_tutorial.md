# AML measurable residual disease (MRD): a synthetic teaching tutorial

> **Educational only. All cases and numerical values are fabricated. This tutorial is not a clinical protocol and must not be used for treatment decisions.**

## 1. Background
MRD (also called measurable residual disease) refers to residual leukemia detected below the sensitivity of conventional morphology-based remission assessment. In AML, MRD status and kinetics can add prognostic information, but interpretation depends on disease biology, specimen, assay, treatment phase, and validated laboratory procedures. MRD is one component of risk assessment—not a stand-alone instruction to change treatment.

## 2. Measurement approaches

| Method | Typical use / strengths | Sensitivity and caveats (illustrative, not guaranteed) |
|---|---|---|
| Multiparameter flow cytometry (MFC) | Tracks leukemia-associated immunophenotype and/or difference-from-normal patterns; broadly applicable | Often reaches approximately 10^-3 to 10^-4 in suitable samples/labs. A commonly used AML benchmark is 0.1% of viable nucleated/CD45+ cells for MFC MRD positivity, but gating, phenotype, sample quality, denominator, and validated local protocol matter. Hemodilution and regenerating marrow can complicate results. |
| RT-qPCR | Quantifies transcripts for trackable molecular targets (e.g., NPM1, RUNX1::RUNX1T1, CBFB::MYH11) | High sensitivity (often around 10^-4 to 10^-5 for established assays); target- and lab-specific. Results are normalized to a reference transcript. A detectable result, a level, and a log reduction are not interchangeable. |
| NPM1 ddPCR | Digital quantification of NPM1-mutant transcript/DNA targets in eligible NPM1-mutated AML | Can be highly sensitive; limit of detection/quantification depends on assay, material, input, and lab validation. Low-level positives may need confirmation and trend assessment. No universal ddPCR positivity cut-off applies across platforms. |
| NGS | Tracks mutations or fusion-related sequence markers; can provide broader clonal information | Sensitivity varies widely by panel, depth, error correction, and variant. A 0.1–1% VAF range is sometimes encountered as a reporting/interpretation range, not a universal MRD threshold. Persistent clonal hematopoiesis-associated mutations (notably DNMT3A, TET2, ASXL1) may remain without representing AML MRD; interpret with disease-specific markers and other methods. |

Sensitivity describes a method under stated conditions; it is not the same as a positivity threshold. Thresholds and reporting conventions must be validated and stated by the performing laboratory.

## 3. Timepoints and thresholds
A common monitoring framework samples at diagnosis (establish a trackable marker/baseline), after induction (often after 1–2 cycles), after consolidation, and during follow-up when clinically indicated. Some protocols specify peripheral blood versus bone marrow and exact cycle-based timepoints; the sensitivity differs by specimen and target. Use comparable specimen types, assay, and normalization when evaluating kinetics.

For context, ELN-style AML guidance commonly uses an MFC MRD level of **0.1%** as a positivity benchmark, while molecular MRD is interpreted with target-specific assays, timepoints, and response criteria. For NPM1 RT-qPCR, serial transcript levels and log reduction from baseline are informative; some treatment protocols use milestones such as a several-log decline, but the exact criterion depends on specimen, transcript assay, and clinical setting. ddPCR and NGS do not have one universal threshold that can be carried from one lab/platform to another. A result below the limit of quantification may be detectable but not reliably quantifiable.

The CSV's simple percentage values are invented and are not direct substitutes for normalized transcript ratios, VAF, or validated flow results. The example uses baseline-relative log10 reduction only as a teaching calculation.

## 4. How MRD may inform treatment discussions
Persistent or rising MRD, failure to clear MRD, or molecular recurrence may prompt confirmation, review of specimen/assay quality, closer monitoring, and multidisciplinary consideration of options such as additional therapy or allogeneic transplant in an appropriate patient. MRD can help refine relapse-risk discussions and clinical-trial eligibility. A single low-level positive should be interpreted with the assay's quantification limits, timepoint, trend, genetic context, treatment history, and patient factors. Decisions belong to the treating hematology team and applicable guidelines/trials; this tutorial recommends no intervention.

## 5. Worked synthetic three-case example
All records below are **fabricated**. Each case uses one illustrative method and marker over its own time course. Values are synthetic MRD percentages and should not be compared across different assay types. `log10 reduction = log10(baseline / current value)`; baseline is therefore 0-log reduction. The script computes this from the CSV.

- **AML_MRD_SYN_01:** MFC-like fraction falls 28% → 0.18% → 0.02% → 0.005% across baseline, post-induction, post-consolidation, and follow-up: a steep synthetic decline.
- **AML_MRD_SYN_02:** NPM1 RT-qPCR-like normalized percentage falls 42% → 1.5% → 0.08% → 0.03%: continued decline, with detectable simulated signal at later timepoints.
- **AML_MRD_SYN_03:** MFC-like fraction changes 35% → 4.5% → 1.2% → 0.9%: less clearance in this constructed example.

These are not real patients, clinical categories, or validated outcomes. They demonstrate calculation and visualization only. The dataset includes `assay`, `marker`, `timepoint`, `day_from_baseline`, `mrd_percent`, and a note; the script plots both percentage on a log y-axis and calculated log10 reduction.

## 6. Limitations and interpretation safeguards
- MRD-negative means not detected by a particular assay in a particular sample—not proof of zero leukemia.
- Sensitivity is affected by sample hemodilution, cellularity, input amount, target expression, clonal evolution, assay design, and quality controls.
- Molecular marker persistence can reflect non-leukemic clonal hematopoiesis; some markers are unsuitable for MRD in isolation.
- False-positive, false-negative, and non-quantifiable results are possible. Confirm unexpected low-level results when appropriate.
- A log reduction is meaningful only with a defined, comparable baseline and assay; it is not the same as absolute relapse risk.
- Never use this synthetic tutorial or CSV for clinical decisions, laboratory validation, or patient-specific prognostication.

## References for further study
Consult current AML MRD consensus recommendations (including European LeukemiaNet guidance), disease-specific assay validation documents, and local accredited laboratory reporting standards. Recommendations may change; this brief educational repository is not a substitute for current guidance.
