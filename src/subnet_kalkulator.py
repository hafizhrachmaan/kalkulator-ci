import csv
import ipaddress
import os
from datetime import datetime

FILE_RIWAYAT = "riwayat_subnet.csv"
FIELDNAMES = [
    "input",
    "network",
    "broadcast",
    "netmask",
    "prefix",
    "total_host",
    "host_pertama",
    "host_terakhir",
    "waktu",
]


def hitung_subnet(ip_cidr: str) -> dict[str, str | int]:
    """Menghitung informasi subnet IP dari notasi CIDR secara efisien (O(1))."""
    if not isinstance(ip_cidr, str) or not ip_cidr.strip():
        raise ValueError("Format salah. Contoh: 192.168.1.10/24")

    teks = ip_cidr.strip()
    net = ipaddress.ip_network(teks, strict=False)

    if net.num_addresses == 1:
        total_host = 1
        host_pertama = str(net.network_address)
        host_terakhir = str(net.network_address)
    elif net.num_addresses == 2:
        total_host = 2
        host_pertama = str(net.network_address)
        host_terakhir = str(net.broadcast_address)
    else:
        total_host = net.num_addresses - 2
        host_pertama = str(net.network_address + 1)
        host_terakhir = str(net.broadcast_address - 1)

    return {
        "input": teks,
        "network": str(net.network_address),
        "broadcast": str(net.broadcast_address),
        "netmask": str(net.netmask),
        "prefix": net.prefixlen,
        "total_host": total_host,
        "host_pertama": host_pertama,
        "host_terakhir": host_terakhir,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


def simpan(hasil: dict[str, str | int], file_riwayat: str = FILE_RIWAYAT) -> None:
    """Menyimpan satu hasil perhitungan subnet ke file CSV riwayat."""
    file_ada = os.path.exists(file_riwayat) and os.path.getsize(file_riwayat) > 0
    with open(file_riwayat, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        if not file_ada:
            writer.writeheader()
        writer.writerow({k: hasil.get(k, "") for k in FIELDNAMES})


def riwayat(n: int = 10, file_riwayat: str = FILE_RIWAYAT) -> list[dict[str, str]]:
    """Mengambil maksimal n riwayat perhitungan terbaru (urutan terbaru di atas)."""
    if n <= 0 or not os.path.exists(file_riwayat):
        return []
    with open(file_riwayat, mode="r", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return rows[-n:][::-1]
