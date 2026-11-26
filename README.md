# Machine Learning Assignment 3 — CIFAR-10

Anand Kumar Sah | M26CSA001 | split seed 26001

## Contents
- `ML_Assignment_3.ipynb`: original notebook with saved outputs, including recovery run.
- `cifar10_split.npz`: saved stratified split.
- `results/`: original notebook text outputs and recovered Q4 CSVs, predictions and plots.
- `figures/`: extracted original notebook plots.
- `configs/experiments.json`: split and recovery settings; original model definitions and settings are in notebook cells.
- `environment-colab-freeze.txt`: full recovery environment snapshot. `requirements.txt` is a reduced subset (CPU wheels target Linux Python 3.13).

## Reproduction
In a fresh Colab runtime, open the notebook and run positional cells 1–69 for Q1–Q3; enter the original roll number when prompted. For final Q4 use positional cells 79–99 (Drive setup and recovery), not the earlier Q4 run in cells 70–78. Use a fresh recovery folder to avoid resuming a different checkpoint. Alternatively, on a compatible Linux Python 3.13 environment from repository root:

```bash
python -m pip install -r requirements.txt
python scripts/reproduce.py core
python scripts/reproduce.py q4
python scripts/extract_figures.py
```

The runner is a convenience wrapper around the original notebook cells and has not been end-to-end tested. Use the notebook as the primary reproduction route. GPU/CPU and library differences may change numerical results. The original GPU environment was not separately preserved.

## Recovery and limitations
Colab reset removed original checkpoints and raw result files. Original Q1–Q3 evidence is preserved in notebook outputs; extracted text files are not independent raw logs. Q4 was rerun using a newly trained denoising encoder, with SVM and KMeans sharing that recovered representation. The large feature array (114,367,285 bytes) and model checkpoints are not included; regenerate features by running recovery cells. The SVM uses 5,000 stratified training examples and KMeans uses 45,000 unlabeled training examples. Final recovered SVM: RBF C=1, validation 46.86%, test 46.52%. KMeans: k=5, ARI 0.055768, NMI 0.101621.
