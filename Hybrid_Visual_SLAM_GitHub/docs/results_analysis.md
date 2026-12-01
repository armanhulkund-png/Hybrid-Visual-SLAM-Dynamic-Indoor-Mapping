# Results and Analysis

The values below are transcribed from the four quantitative evaluation tables in the supplied final report. Lower values are better for all listed error metrics. The reference trajectory was generated using RTAB-Map and is described by the report as approximate ground truth.

| Sequence | ATE RMSE | ATE Mean | ATE Std | RPE Translation | RPE Rotation |
|---|---:|---:|---:|---:|---:|
| 1: Mechanical Lab | 0.453968 | 0.396830 | 0.220484 | 0.023870 | 1.437146 |
| 2: DSP Lab I — open trajectory | 0.252226 | 0.237686 | 0.084397 | 0.007185 | 0.814096 |
| 3: DSP Lab II | 0.255113 | 0.241524 | 0.082150 | 0.010857 | 0.830918 |
| 4: HSIS Lab — loop closure | 0.453968 | 0.396830 | 0.220484 | 0.023870 | 1.437146 |

## Sequence-by-sequence comparison

### Sequence 1: Mechanical Lab

| Metric | ORB-SLAM3 | Proposed | Lower-error method |
|---|---:|---:|---|
| ATE RMSE | 0.605273 | 0.453968 | Proposed |
| ATE Mean | 0.510355 | 0.396830 | Proposed |
| ATE Std | 0.325412 | 0.220484 | Proposed |
| RPE Translation | 0.019423 | 0.023870 | ORB-SLAM3 |
| RPE Rotation | 1.322719 | 1.437146 | ORB-SLAM3 |

Interpretation: the proposed method has lower ATE RMSE, mean, and standard deviation, but ORB-SLAM3 has lower RPE translation and rotation in this sequence.
### Sequence 2: DSP Lab I — open trajectory

| Metric | ORB-SLAM3 | Proposed | Lower-error method |
|---|---:|---:|---|
| ATE RMSE | 0.323937 | 0.252226 | Proposed |
| ATE Mean | 0.299292 | 0.237686 | Proposed |
| ATE Std | 0.123935 | 0.084397 | Proposed |
| RPE Translation | 0.017318 | 0.007185 | Proposed |
| RPE Rotation | 0.900022 | 0.814096 | Proposed |

Interpretation: the proposed method improves all five listed metrics in this open-trajectory sequence.
### Sequence 3: DSP Lab II

| Metric | ORB-SLAM3 | Proposed | Lower-error method |
|---|---:|---:|---|
| ATE RMSE | 0.126454 | 0.255113 | ORB-SLAM3 |
| ATE Mean | 0.118562 | 0.241524 | ORB-SLAM3 |
| ATE Std | 0.043975 | 0.082150 | ORB-SLAM3 |
| RPE Translation | 0.005905 | 0.010857 | ORB-SLAM3 |
| RPE Rotation | 0.807909 | 0.830918 | ORB-SLAM3 |

Interpretation: ORB-SLAM3 has lower error on all five listed metrics in this sequence. This is an important counterexample to any claim that the proposed method wins on every sequence.
### Sequence 4: HSIS Lab — loop closure

| Metric | ORB-SLAM3 | Proposed | Lower-error method |
|---|---:|---:|---|
| ATE RMSE | 0.605273 | 0.453968 | Proposed |
| ATE Mean | 0.510355 | 0.396830 | Proposed |
| ATE Std | 0.325412 | 0.220484 | Proposed |
| RPE Translation | 0.019423 | 0.023870 | ORB-SLAM3 |
| RPE Rotation | 1.322719 | 1.437146 | ORB-SLAM3 |

Interpretation: the proposed method improves ATE RMSE, mean, and standard deviation, while ORB-SLAM3 has lower RPE translation and rotation. The report’s Sequence 4 table is numerically identical to its Sequence 1 table; this duplication is preserved and should be checked against the original evaluation output before publication.

## Overall observations

- The proposed pipeline is competitive and shows improvements in selected global trajectory metrics, particularly ATE in Sequences 1, 2, and 4.
- Sequence 2 is the strongest reported result for the proposed method: all five errors are lower than ORB-SLAM3.
- Sequence 3 is a clear case where ORB-SLAM3 performs better on all reported metrics.
- In Sequences 1 and 4, the proposed method improves ATE but loses on both RPE metrics, indicating that global alignment and frame-to-frame motion accuracy do not necessarily move together.
- The report uses RTAB-Map as a reference trajectory generator. Results should be described as comparison against an approximate reference, not absolute physical ground truth.

## Data quality / publication checks

1. Verify the Sequence 4 table: it exactly repeats Sequence 1 values (0.605273, 0.510355, etc.) in the merged report.
2. Confirm metric units and RPE rotation convention (for example radians versus degrees) before comparing against external papers.
3. Preserve the per-sequence breakdown. Do not average these metrics across sequences without a defined aggregation method.
4. The report describes the four sequences as Mechanical Lab, DSP Lab I, DSP Lab II, and HSIS Lab. The extracted figure folders retain these names.
