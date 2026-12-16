# Automated Lead Fetcher & Filter

## Problem
Menyalin dan memilah data calon client (*leads*) secara manual lewat copy-paste berulang kali membuang banyak waktu dan menyulitkan tim untuk menyaring mana data yang benar-benar dibutuhkan.

## Solution
Script Python (`ambil_leads.py`) yang mengotomatisasi pengambilan dan penyaringan data leads dalam 3 langkah:
1. **Fetch Data** — Mengambil data leads dari REST API menggunakan HTTP `GET`.
2. **Validasi & Filter** — Mengecek apakah respons server valid (`status_code == 200`; jika gagal seperti `404`, program menangani error tanpa crash), lalu menyaring 5 lead teratas (`id <= 5`).
3. **Simpan Terstruktur** — Mengumpulkan field penting (`id`, `nama`, `email`, `perusahaan`) dan menyimpannya sekali jalan ke file `leads_terpilih.json`.

## Tools
- Python 3.12
- `requests` (HTTP client untuk memanggil REST API)
- `json` (modul bawaan Python untuk menulis file JSON)

## How to Run
```bash
py ambil_leads.py
```

## Result
Menghasilkan file `leads_terpilih.json` berisi data leads yang sudah bersih, terstruktur, dan siap dipakai ulang oleh tim atau diteruskan ke workflow automation berikutnya — tanpa copy-paste manual.
