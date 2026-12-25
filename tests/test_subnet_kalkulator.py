import csv
import pytest

from src.subnet_kalkulator import FIELDNAMES, hitung_subnet, riwayat, simpan


def test_subnet_24():
    hasil = hitung_subnet("192.168.1.10/24")
    assert hasil["input"] == "192.168.1.10/24"
    assert hasil["network"] == "192.168.1.0"
    assert hasil["broadcast"] == "192.168.1.255"
    assert hasil["netmask"] == "255.255.255.0"
    assert hasil["prefix"] == 24
    assert hasil["total_host"] == 254
    assert hasil["host_pertama"] == "192.168.1.1"
    assert hasil["host_terakhir"] == "192.168.1.254"
    assert hasil["waktu"]


def test_subnet_26():
    hasil = hitung_subnet("10.0.0.15/26")
    assert hasil["network"] == "10.0.0.0"
    assert hasil["broadcast"] == "10.0.0.63"
    assert hasil["netmask"] == "255.255.255.192"
    assert hasil["prefix"] == 26
    assert hasil["total_host"] == 62
    assert hasil["host_pertama"] == "10.0.0.1"
    assert hasil["host_terakhir"] == "10.0.0.62"


def test_subnet_31():
    hasil = hitung_subnet("192.168.1.0/31")
    assert hasil["network"] == "192.168.1.0"
    assert hasil["broadcast"] == "192.168.1.1"
    assert hasil["total_host"] == 2
    assert hasil["host_pertama"] == "192.168.1.0"
    assert hasil["host_terakhir"] == "192.168.1.1"


def test_subnet_32():
    hasil = hitung_subnet("172.16.0.5/32")
    assert hasil["network"] == "172.16.0.5"
    assert hasil["broadcast"] == "172.16.0.5"
    assert hasil["netmask"] == "255.255.255.255"
    assert hasil["total_host"] == 1
    assert hasil["host_pertama"] == "172.16.0.5"
    assert hasil["host_terakhir"] == "172.16.0.5"


def test_subnet_prefix_8_efisien():
    hasil = hitung_subnet("10.0.0.1/8")
    assert hasil["network"] == "10.0.0.0"
    assert hasil["broadcast"] == "10.255.255.255"
    assert hasil["total_host"] == 16777214
    assert hasil["host_pertama"] == "10.0.0.1"
    assert hasil["host_terakhir"] == "10.255.255.254"


def test_cidr_tidak_valid():
    with pytest.raises(ValueError):
        hitung_subnet("bukan-ip")


def test_cidr_kosong():
    with pytest.raises(ValueError):
        hitung_subnet("   ")


def test_simpan_dan_riwayat_csv(tmp_path):
    file_csv = tmp_path / "riwayat_subnet.csv"
    assert riwayat(file_riwayat=str(file_csv)) == []

    data1 = hitung_subnet("192.168.1.10/24")
    data2 = hitung_subnet("10.0.0.15/26")
    data3 = hitung_subnet("172.16.0.5/32")

    simpan(data1, file_riwayat=str(file_csv))
    simpan(data2, file_riwayat=str(file_csv))
    simpan(data3, file_riwayat=str(file_csv))

    hasil = riwayat(n=2, file_riwayat=str(file_csv))
    assert len(hasil) == 2
    assert hasil[0]["input"] == "172.16.0.5/32"
    assert hasil[1]["input"] == "10.0.0.15/26"

    with open(file_csv, mode="r", newline="", encoding="utf-8") as f:
        header = next(csv.reader(f))
    assert header == FIELDNAMES
