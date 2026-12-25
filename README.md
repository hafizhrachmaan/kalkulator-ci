# Kalkulator Python CI

Aplikasi kalkulator sederhana berbasis Python yang dilengkapi dengan unit testing (`pytest`) dan pipeline Continuous Integration (CI) otomatis menggunakan **GitHub Actions**.

## Fitur

- `penjumlahan(angka1, angka2)`
- `pengurangan(angka1, angka2)`
- `perkalian(angka1, angka2)`
- `pembagian(angka1, angka2)` (melempar `ValueError` jika pembagi bernilai `0`)

## Struktur Proyek

```text
kalkulator-ci/
├── .github/
│   └── workflows/
│       └── ci.yml
├── src/
│   └── kalkulator.py
├── tests/
│   └── test_kalkulator.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Menjalankan Secara Lokal

```bash
pip install -r requirements.txt
python -m compileall src
python -m pytest tests/ -v
```
