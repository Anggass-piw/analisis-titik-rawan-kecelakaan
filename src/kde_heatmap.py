"""Peta kepadatan kecelakaan dengan KDE 2D."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from dbscan_clustering import load_accidents, cluster_accidents

ROOT = Path(__file__).resolve().parents[1]


def plot_kde(df=None, out=ROOT / "outputs/kde_heatmap.png"):
    if df is None:
        df = cluster_accidents(load_accidents())
    out.parent.mkdir(exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(13, 6))
    sns.kdeplot(data=df, x="lon", y="lat", fill=True, cmap="Reds", levels=14, thresh=0.05, ax=axes[0])
    axes[0].scatter(df["lon"], df["lat"], s=5, c="black", alpha=0.25)
    axes[0].set_title("KDE kepadatan kecelakaan")
    in_cluster = df[df["cluster"] >= 0]
    axes[1].scatter(df["lon"], df["lat"], s=8, c="#cfd8dc")
    sc = axes[1].scatter(in_cluster["lon"], in_cluster["lat"], s=12, c=in_cluster["cluster"], cmap="tab10")
    axes[1].set_title("Klaster DBSCAN titik rawan")
    for ax in axes:
        ax.set_xlabel("Longitude"); ax.set_ylabel("Latitude")
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out


if __name__ == "__main__":
    print("heatmap:", plot_kde())
