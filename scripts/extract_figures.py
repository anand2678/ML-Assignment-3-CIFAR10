import json, base64
from pathlib import Path
root = Path(__file__).resolve().parents[1]
n = json.loads((root / "ML_Assignment_3.ipynb").read_text())
out = root / "figures"
out.mkdir(exist_ok=True)
for i, c in enumerate(n["cells"][:69], 1):
    for j, o in enumerate(c.get("outputs", []), 1):
        d = o.get("data", {})
        if "image/png" in d:
            (out / f"original_cell_{i:02}_{j:02}.png").write_bytes(base64.b64decode("".join(d["image/png"])))
