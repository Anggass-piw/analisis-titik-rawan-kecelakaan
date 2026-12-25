"""Pengelompokan lokasi kecelakaan dengan DBSCAN (jarak haversine)."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.cluster import DBSCAN

ROOT = Path(__file__).resolve().parents[1]


def load_accidents():
    return pd.read_csv(ROOT / "data/accident_logs.csv", parse_dates=["datetime"])


def cluster_accidents(df=None, eps_km=0.35, min_samples=8):
    if df is None:
        df = load_accidents()
    df = df.copy()
    coords = np.radians(df[["lat", "lon"]].to_numpy(dtype=float))
    eps_rad = eps_km / 6371.0
    labels = DBSCAN(eps=eps_rad, min_samples=min_samples, metric="haversine").fit_predict(coords)
    df["cluster"] = labels
    return df


if __name__ == "__main__":
    df = cluster_accidents()
    n_clusters = df.loc[df["cluster"] >= 0, "cluster"].nunique()
    print("total kecelakaan:", len(df), "| klaster ditemukan:", n_clusters,
          "| noise:", int((df["cluster"] < 0).sum()))
    print(df[df["cluster"] >= 0].groupby("cluster").size().sort_values(ascending=False).head())
