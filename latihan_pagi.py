pesan_masuk = [
    {"pengirim": "Rina", "pesan": "Kak, paket saya belum sampai", "dibalas": False},
    {"pengirim": "Doni", "pesan": "Terima kasih barangnya bagus", "dibalas": True},
    {"pengirim": "Sari", "pesan": "Bisa COD ke Medan?", "dibalas": False}
]

belum_dibalas = 0

for p in pesan_masuk:
    if p["dibalas"] == False:
        print(f"Segera balas {p['pengirim']}: {p['pesan']}")
        belum_dibalas = belum_dibalas + 1

print(f"Total belum dibalas: {belum_dibalas} pesan")