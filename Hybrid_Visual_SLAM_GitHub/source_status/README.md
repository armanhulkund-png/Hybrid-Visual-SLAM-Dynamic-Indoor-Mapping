# Source-code and data availability

The available project materials included a final report, presentation, result tables, and trajectory visualizations embedded in the report. A search of the available project files did **not** locate the original Python implementation files for the hybrid SLAM pipeline or the raw RealSense ROS bag recordings.

Consequently:

- No `main.py`, tracking/optimization modules, launch scripts, or trained model weights are claimed to be included.
- No source code has been reverse-engineered or invented from the methodology description.
- The figures in `results/` are genuine report figures extracted from the supplied report.
- The metrics in `docs/results_analysis.md` are copied sequence-by-sequence from the report tables.
- `requirements.txt` lists package families named in the report, but exact tested versions are not known.

To turn this into a fully runnable source-code repository, add the original Python scripts, model checkpoints/weight download instructions, camera calibration/configuration files, and a small permitted sample sequence (or dataset access instructions). Then document the exact commands used to reproduce each result.
