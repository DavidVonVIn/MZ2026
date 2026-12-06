"""KMeans (baseline) a UMAP + HDBSCAN. Funkcie vracajú natrénované modely, aby sa dali uložiť a použiť v API."""
from __future__ import annotations

from pathlib import Path

import hdbscan
import joblib
import numpy as np
import umap
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


def fit_kmeans(X: np.ndarray, k: int, cfg: dict, seed: int) -> KMeans:
    return KMeans(n_clusters=k, n_init=cfg["kmeans"]["n_init"], random_state=seed).fit(X)


def silhouette_curve(X: np.ndarray, cfg: dict, seed: int) -> list[dict]:
    """Silhouette (kosínus) pre k = k_min..k_max. Na veľkých dátach na vzorke kvôli O(n²)."""
    c = cfg["kmeans"]
    rows = []
    for k in range(c["k_min"], c["k_max"] + 1):
        labels = fit_kmeans(X, k, cfg, seed).labels_
        s = silhouette_score(X, labels, metric="cosine",
                             sample_size=min(c["silhouette_sample"], len(X)), random_state=seed)
        rows.append({"k": k, "silhouette": float(s)})
    return rows


def best_k(curve: list[dict]) -> int:
    return max(curve, key=lambda r: r["silhouette"])["k"]


def fit_umap(E: np.ndarray, cfg: dict, seed: int, n_components: int | None = None,
             n_neighbors: int | None = None, min_dist: float | None = None) -> umap.UMAP:
    u = cfg["umap"]
    # fixný random_state vypne časť paralelizmu, beh je ale presne zopakovateľný
    return umap.UMAP(n_components=n_components or u["n_components"],
                     n_neighbors=n_neighbors or u["n_neighbors"],
                     min_dist=u["min_dist"] if min_dist is None else min_dist,
                     metric=u["metric"], random_state=seed, n_jobs=1).fit(E)


def fit_hdbscan(U: np.ndarray, cfg: dict, min_cluster_size: int | None = None,
                cluster_selection_method: str | None = None) -> hdbscan.HDBSCAN:
    h = cfg["hdbscan"]
    return hdbscan.HDBSCAN(min_cluster_size=min_cluster_size or h["min_cluster_size"],
                           min_samples=h["min_samples"],
                           cluster_selection_method=cluster_selection_method or h["cluster_selection_method"],
                           core_dist_n_jobs=1,
                           prediction_data=True).fit(U)


def fit_umap_hdbscan(E: np.ndarray, cfg: dict, seed: int, **overrides):
    reducer = fit_umap(E, cfg, seed, n_neighbors=overrides.get("n_neighbors"))
    clusterer = fit_hdbscan(
        reducer.embedding_, cfg,
        min_cluster_size=overrides.get("min_cluster_size"),
        cluster_selection_method=overrides.get("cluster_selection_method"),
    )
    return reducer, clusterer


def predict_new(E_new: np.ndarray, reducer: umap.UMAP, clusterer: hdbscan.HDBSCAN):
    """Priradenie nových dokumentov bez pretrénovania. Zhluky ostanú pevné, −1 = neznáma téma."""
    labels, strengths = hdbscan.approximate_predict(clusterer, reducer.transform(E_new))
    return labels, strengths


def save_models(path: Path, **models) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(models, path)
