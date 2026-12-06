"""Načítanie datasetov a vzorkovanie. Výstup je vždy DataFrame so stĺpcami text, title, label."""
from __future__ import annotations

import numpy as np
import pandas as pd


def _load_hf(ds_cfg: dict) -> pd.DataFrame:
    from datasets import load_dataset as hf_load

    ds = hf_load(ds_cfg["hf_id"], revision=ds_cfg["revision"], split=ds_cfg["split"])
    df = ds.to_pandas()
    df = df[~df[ds_cfg["label_field"]].isin(ds_cfg.get("drop_labels", []))]
    df = df[df[ds_cfg["label_field"]].notna()]
    text = df[ds_cfg["text_fields"]].fillna("").agg(" ".join, axis=1).str.strip()
    return pd.DataFrame({
        "text": text.values,
        "title": df[ds_cfg["title_field"]].fillna("").values,
        "label": df[ds_cfg["label_field"]].values,
    })


def _load_20ng(raw_dir) -> pd.DataFrame:
    from sklearn.datasets import fetch_20newsgroups

    # remove=... inak hlavičky a podpisy prezradia kategóriu
    b = fetch_20newsgroups(subset="all", remove=("headers", "footers", "quotes"),
                           data_home=str(raw_dir), shuffle=False)
    titles = [next((ln.strip() for ln in t.splitlines() if ln.strip()), "")[:100] for t in b.data]
    return pd.DataFrame({
        "text": b.data,
        "title": titles,
        "label": [b.target_names[i] for i in b.target],
    })


def load_dataset(name: str, cfg: dict) -> pd.DataFrame:
    ds_cfg = cfg["datasets"][name]
    if ds_cfg["source"] == "hf":
        df = _load_hf(ds_cfg)
    elif ds_cfg["source"] == "sklearn":
        df = _load_20ng(cfg["paths"]["raw"])
    else:
        raise ValueError(f"neznámy zdroj {ds_cfg['source']}")
    n = ds_cfg.get("sample_size")
    if n and n < len(df):
        df = df.sample(n=n, random_state=cfg["seed"])
    return df.reset_index(drop=True)


def dataset_stats(df: pd.DataFrame) -> dict:
    lengths = df["text"].str.split().str.len()
    return {
        "n_docs": len(df),
        "n_categories": df["label"].nunique(),
        "mean_words": round(float(lengths.mean()), 1),
        "median_words": float(np.median(lengths)),
        "category_counts": df["label"].value_counts().to_dict(),
    }
