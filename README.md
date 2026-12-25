# analisis-titik-rawan-kecelakaan

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Transportasi%20%26%20Mobilitas-6366F1?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Deteksi titik rawan kecelakaan (blackspot) dengan DBSCAN haversine, heatmap KDE, dan laporan prioritas berbasis jumlah serta korban fatal.

![Preview analisis-titik-rawan-kecelakaan](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
