import json
from pathlib import Path

modelfile_path = Path("Modelfile")              
jsonl_path = Path("training.jsonl")            
output_path = Path("merged_modelfile.jsonl")   

with modelfile_path.open("r", encoding="utf-8") as f:
    modelfile_lines = [line.strip() for line in f if line.strip()]

from_line = next((line for line in modelfile_lines if line.startswith("FROM")), None)
system_line = next((line for line in modelfile_lines if line.startswith("SYSTEM")), None)

if not from_line or not system_line:
    raise ValueError("Modelfile must contain both FROM and SYSTEM lines.")


output_data = [
    {"from": from_line.split(" ", 1)[1]},
    {"system": system_line.split(" ", 1)[1]},
]


with jsonl_path.open("r", encoding="utf-8") as f:
    for line in f:
        if line.strip():
            obj = json.loads(line)
            output_data.append(obj)


with output_path.open("w", encoding="utf-8") as f:
    for item in output_data:
        f.write(json.dumps(item) + "\n")

print(f"Merged file saved as: {output_path}")
