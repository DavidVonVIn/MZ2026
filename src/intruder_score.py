"""Vyhodnotenie testu vniknutého slova (VO3): uv run python -m src.intruder_score --dataset sme

Každý hodnotiteľ dostane kópiu hárkov outputs/<dataset>/intruder/<metóda>_hodnotitel.csv a do stĺpca
rater_answer vpíše slovo, ktoré podľa neho do zhluku nepatrí. Vyplnené hárky uložte ako
outputs/<dataset>/intruder/answers/<hodnotiteľ>/<metóda>_hodnotitel.csv.

Výstup: presnosť (model precision, Chang et al., 2009) pre každú metódu a hodnotiteľa,
priemer cez hodnotiteľov a zhoda hodnotiteľov (podiel zhlukov, kde všetci odpovedali rovnako).
"""
from __future__ import annotations

import argparse

import pandas as pd

from src.config import load_config


def score(dataset: str) -> pd.DataFrame:
    cfg = load_config()
    base = cfg["paths"]["outputs"] / dataset / "intruder"
    raters = sorted(p for p in (base / "answers").glob("*") if p.is_dir())
    if not raters:
        raise SystemExit(f"Žiadne vyplnené hárky v {base / 'answers'}/<hodnotiteľ>/")
    rows, answers = [], {}
    for key_path in sorted(base.glob("*_kluc.csv")):
        method = key_path.name.removesuffix("_kluc.csv")
        key = pd.read_csv(key_path).set_index("cluster")["intruder"]
        for r in raters:
            f = r / f"{method}_hodnotitel.csv"
            if not f.exists():
                continue
            raw = pd.read_csv(f, dtype={"rater_answer": str}).set_index("cluster")["rater_answer"]
            a = raw.reindex(key.index).fillna("").str.strip().str.lower()
            answers.setdefault(method, {})[r.name] = a
            rows.append({"method": method, "rater": r.name, "n_clusters": len(key),
                         "answered": int((a != "").sum()),
                         "precision": float((a == key.str.lower()).mean())})
    res = pd.DataFrame(rows)
    summary = res.groupby("method").agg(raters=("rater", "nunique"), precision_mean=("precision", "mean"),
                                        precision_std=("precision", "std")).reset_index()
    summary["agreement"] = summary["method"].map(
        lambda m: float(pd.DataFrame(answers[m]).nunique(axis=1).eq(1).mean()) if len(answers[m]) > 1 else None)
    res.to_csv(base / "scores_per_rater.csv", index=False)
    summary.to_csv(base / "scores.csv", index=False)
    return summary.sort_values("precision_mean", ascending=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", required=True, choices=["sme", "20ng"])
    print(score(ap.parse_args().dataset).to_string(index=False))


if __name__ == "__main__":
    main()
