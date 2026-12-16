# Automated Lead Fetcher & Filter

## Problem
Menyalin dan memilah data calon client (leads) secara manual lewat copy-paste berulang kali membuang banyak waktu. Selain itu, cukup membingungkan untuk memilih data mana yang benar-benar dibutuhkan.

## Solution
Script `ambil_leads.py` menangani proses ini secara otomatis dalam tiga tahap:
1. Mengambil data leads dari REST API memakai HTTP `GET`.
2. Mengecek apakah respons API valid (`status_code == 200`). Jika gagal (misalnya `404`), script menampilkan pesan error tanpa crash. Jika valid, data di-loop dan disaring untuk mengambil 5 lead teratas (`id <= 5`).
3. Menyimpan data yang sudah disaring (`id`, `nama`, `email`, `perusahaan`) ke file `leads_terpilih.json`.

## Tools
- Python 3.12
- `requests`
- `json`

## How to Run
```bash
py ambil_leads.py
```

## Result
Script menghasilkan file `leads_terpilih.json` berisi daftar leads yang rapi dan terstruktur, sehingga datanya siap dipakai lagi tanpa perlu copy-paste manual.
