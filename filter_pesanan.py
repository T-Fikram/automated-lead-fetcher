pesanan = [
    {
        "id": 101,
        "pelanggan": {"nama": "Andi", "email": "andi@mail.com"},
        "status": "paid",
        "total": 150000
    },
    {
        "id": 102,
        "pelanggan": {"nama": "Budi", "email": "budi@mail.com"},
        "status": "pending",
        "total": 300000
    },
    {
        "id": 103,
        "pelanggan": {"nama": "Citra", "email": "citra@mail.com"},
        "status": "paid",
        "total": 50000
    },
    {
        "id": 104,
        "pelanggan": {"nama": "Dewi", "email": "dewi@mail.com"},
        "status": "paid",
        "total": 250000
    }
]

jumlah = 0

for order in pesanan:
    if order["status"] == "paid" and order["total"] >= 100000:
        print(f"Kirim konfirmasi ke: {order['pelanggan']['nama']} ({order['pelanggan']['email']}) - Rp{order['total']}")
        jumlah = jumlah + 1

print(f"Total lolos: {jumlah} pesanan")