import argparse, json, os
from pathlib import Path
from IPython.display import display
parser = argparse.ArgumentParser()
parser.add_argument("section", choices=["core", "q4"])
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
os.chdir(root)
(root / "results").mkdir(exist_ok=True)
(root / "models").mkdir(exist_ok=True)
n = json.loads((root / "ML_Assignment_3.ipynb").read_text())
ns = {"__name__": "__main__", "display": display, "input": lambda prompt: "M26CSA001"}
indices = range(0, 69) if args.section == "core" else range(80, 99)
for i in indices:
    source = "".join(n["cells"][i]["source"]).replace("/content/drive/MyDrive/ML_Assignment_3", str(root))
    print(f"Running notebook cell {i+1}", flush=True)
    exec(compile(source, f"notebook_cell_{i+1}", "exec"), ns)
