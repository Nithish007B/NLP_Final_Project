import json
from pathlib import Path
from clean_utils import clean_text

# Base directory = project root (two levels up: src/preprocessing/ → src → root)
BASE_DIR = Path(__file__).resolve().parents[2]
RAW_DIR = BASE_DIR / "data" / "raw"
PROC_DIR = BASE_DIR / "data" / "processed"

IN_PATH = RAW_DIR / "train.txt"
OUT_PATH = PROC_DIR / "train_cleaned.jsonl"

def main():
    with open(IN_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    print("Loaded papers:", len(data))

    PROC_DIR.mkdir(parents=True, exist_ok=True)

    with open(OUT_PATH, "w", encoding="utf-8") as out_f:
        for paper in data:
            title = paper.get("title", "")
            abstract = paper.get("abstract", "")

            paper["clean_title"] = clean_text(title)
            paper["clean_abstract"] = clean_text(abstract)

            out_f.write(json.dumps(paper) + "\n")

    print("Saved cleaned data to:", OUT_PATH)

if __name__ == "__main__":
    main()
