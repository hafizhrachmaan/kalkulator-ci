# Kalkulator Subnet IP Python CI

Aplikasi **Kalkulator Subnet IPv4/CIDR** berbasis Python dengan penyimpanan riwayat otomatis ke CSV, antarmuka GUI opsional untuk Jupyter/Google Colab (`ipywidgets` + `pandas`), unit testing (`pytest`), dan pipeline Continuous Integration (CI) otomatis menggunakan **GitHub Actions**.

## Fitur Utama

- **`hitung_subnet(ip_cidr)`**: menghitung network address, broadcast address, netmask, prefix, total host, host pertama, host terakhir, dan timestamp secara efisien (`O(1)` tanpa iterasi seluruh host sehingga aman untuk `/8` ke atas).
- **`simpan(hasil)` & `riwayat(n=10)`**: menyimpan hasil ke file `riwayat_subnet.csv` dan menampilkan riwayat terbaru di urutan paling atas.
- **`tampilkan_gui()`** (`src/gui_widget.py`): antarmuka widget `ipywidgets` & `pandas` untuk Jupyter Notebook / Google Colab.

## Struktur Proyek

```text
kalkulator-ci/
├── .github/
│   └── workflows/
│       └── ci.yml
├── src/
│   ├── gui_widget.py
│   └── subnet_kalkulator.py
├── tests/
│   └── test_subnet_kalkulator.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Menjalankan Build & Pengujian Lokal

```bash
pip install -r requirements.txt
python -m compileall src
python -m pytest tests/ -v
```

## Menjalankan GUI di Jupyter / Google Colab

```bash
pip install pandas ipywidgets
```

```python
from src.gui_widget import tampilkan_gui
tampilkan_gui()
```
