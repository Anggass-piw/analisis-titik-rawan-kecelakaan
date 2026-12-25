"""Laporan peringkat titik rawan kecelakaan (blackspot) berdasarkan klaster DBSCAN."""
from pathlib import Path
import pandas as pd
from dbscan_clustering import load_accidents, cluster_accidents

ROOT = Path(__file__).resolve().parents[1]


def build_blackspots(df=None):
    if df is None:
        df = cluster_accidents(load_accidents())
    d = df[df["cluster"] >= 0].copy()
    d["fatal"] = (d["severity"] == "fatal").astype(int)
    g = d.groupby("cluster").agg(
        jumlah_kecelakaan=("accident_id", "count"), fatal=("fatal", "sum"),
        lat=("lat", "mean"), lon=("lon", "mean"), lokasi=("road", lambda s: s.mode().iloc[0])).reset_index()
    g["skor_prioritas"] = (g["jumlah_kecelakaan"] * (1 + 2 * g["fatal"] / g["jumlah_kecelakaan"])).round(2)
    g = g.sort_values("skor_prioritas", ascending=False).reset_index(drop=True)
    g.insert(0, "peringkat", g.index + 1)
    return g


def main():
    outdir = ROOT / "outputs"; outdir.mkdir(exist_ok=True)
    g = build_blackspots()
    g.to_csv(outdir / "blackspots.csv", index=False)
    lines = ["# Laporan Titik Rawan Kecelakaan (Blackspot)", "",
             "| Peringkat | Lokasi | Jumlah | Fatal | Skor Prioritas | Lat | Lon |", "|---|---|---|---|---|---|---|"]
    for _, r in g.head(10).iterrows():
        lines.append(f"| {int(r['peringkat'])} | {r['lokasi']} | {int(r['jumlah_kecelakaan'])} | {int(r['fatal'])} | {r['skor_prioritas']} | {r['lat']:.5f} | {r['lon']:.5f} |")
    report = "\n".join(lines)
    (outdir / "blackspot_report.md").write_text(report)
    print(report)


if __name__ == "__main__":
    main()
