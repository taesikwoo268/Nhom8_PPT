# Datasets

Place locally downloaded SNAP edge-list files in this directory. Keep the files
compressed as `.txt.gz`; E8 reads them directly and does not download or extract
datasets automatically. Use these exact filenames:

- `Wiki-Vote.txt.gz`
- `web-Stanford.txt.gz`
- `web-NotreDame.txt.gz`
- `web-Google.txt.gz`

## Run E8

From the repository root, with the project dependencies installed, run:

```powershell
python -c "from experiments.e8_snap import run; print(run())"
```

E8 checks which of the four files are present, loads each available dataset,
then runs PageRank with damping `0.85`, tolerance `1e-8`, and at most 200
iterations. It writes the results to `results/tables/e8_snap.csv`. Missing
datasets are recorded as `not downloaded`; available datasets are reported
with node and edge counts, CSR storage, iteration count, and convergence
status.

The datasets are local inputs and are excluded from version control.
