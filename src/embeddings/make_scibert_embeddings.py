import json
import numpy as np
import torch
from pathlib import Path
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parents[2]
PROC_DIR = BASE_DIR / "data" / "processed"

IN_PATH = PROC_DIR / "train_cleaned.jsonl"
EMB_PATH = PROC_DIR / "train_embeddings.npy"
ID_PATH = PROC_DIR / "train_pub_ids.json"

def load_texts(path):
    pub_ids = []
    texts = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            paper = json.loads(line)
            pub_id = paper.get("publication_ID")
            title = paper.get("clean_title", "") or ""
            abstract = paper.get("clean_abstract", "") or ""
            text = (title + " " + abstract).strip()
            if not text:
                continue
            pub_ids.append(pub_id)
            texts.append(text)
    print("Total texts to embed:", len(texts))
    return pub_ids, texts

def main():
    pub_ids, texts = load_texts(IN_PATH)

    model_name = "allenai/specter"
    print("Loading model:", model_name)
    model = SentenceTransformer(model_name)

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print("Using device:", device)
    model = model.to(device)

    PROC_DIR.mkdir(parents=True, exist_ok=True)

    embeddings = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True,
        convert_to_numpy=True,
        device=device
    )

    print("Embeddings shape:", embeddings.shape)

    np.save(EMB_PATH, embeddings)
    with open(ID_PATH, "w", encoding="utf-8") as f:
        json.dump(pub_ids, f)

    print("Saved embeddings to:", EMB_PATH)
    print("Saved pub_ids to:", ID_PATH)

if __name__ == "__main__":
    main()
