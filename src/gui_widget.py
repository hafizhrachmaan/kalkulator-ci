"""Antarmuka GUI berbasis ipywidgets & pandas untuk dijalankan di Jupyter/Colab."""

import pandas as pd
import ipywidgets as widgets
from IPython.display import display

from src.subnet_kalkulator import FILE_RIWAYAT, hitung_subnet, riwayat, simpan


def tampilkan_gui(file_riwayat: str = FILE_RIWAYAT) -> None:
    """Menampilkan form kalkulator subnet dan riwayat di notebook."""
    inp = widgets.Text(
        description="IP/CIDR:",
        placeholder="192.168.1.10/24",
        layout=widgets.Layout(width="350px"),
    )
    btn_hitung = widgets.Button(description="Hitung & Simpan", button_style="success")
    btn_riwayat = widgets.Button(description="Lihat Riwayat", button_style="info")
    out = widgets.Output()

    def on_hitung(_):
        out.clear_output()
        with out:
            try:
                hasil = hitung_subnet(inp.value)
                for k, v in hasil.items():
                    print(f"{k:14}: {v}")
                simpan(hasil, file_riwayat=file_riwayat)
                print("\n✅ Hasil tersimpan")
            except ValueError:
                print("❌ Format salah. Contoh: 192.168.1.10/24")
            except Exception as e:
                print("❌ Error:", e)

    def on_riwayat(_):
        out.clear_output()
        with out:
            data = riwayat(file_riwayat=file_riwayat)
            display(pd.DataFrame(data))

    btn_hitung.on_click(on_hitung)
    btn_riwayat.on_click(on_riwayat)
    display(widgets.HBox([inp, btn_hitung, btn_riwayat]), out)
