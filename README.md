# analisis-titik-rawan-kecelakaan

Deteksi titik rawan kecelakaan (blackspot) dengan DBSCAN haversine, heatmap KDE, dan laporan prioritas berbasis jumlah serta korban fatal.

## Struktur Proyek

```
analisis-titik-rawan-kecelakaan/
├── .gitignore
├── requirements.txt
├── data/
│   ├── accident_logs.csv
├── outputs/
├── src/
│   ├── blackspot_report.py
│   ├── dbscan_clustering.py
│   ├── kde_heatmap.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/dbscan_clustering.py
python src/kde_heatmap.py
python src/blackspot_report.py
```

Heatmap dan laporan tersimpan di `outputs/`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
