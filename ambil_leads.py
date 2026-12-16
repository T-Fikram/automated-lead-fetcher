import requests
import json

response = requests.get("https://jsonplaceholder.typicode.com/users")
print(response.status_code)

if response.status_code == 200:
    data = response.json()
    hasil =[]
    for user in data:
        if user["id"] <= 5:
            hasil.append({
                "id": user["id"],
                "nama": user["name"],
                "email": user["email"],
                "perusahaan": user["company"]["name"]
            })
            print(f"Lead #{user['id']}: {user['name']} ({user['email']}) - Perusahaan: {user['company']['name']}")

    with open("leads_terpilih.json", "w") as file:
        json.dump(hasil, file, indent=2)

    print(f"Berhasil menyimpan {len(hasil)} lead ke leads_terpilih.json")

else:
    print(f"Gagal ambil data! Status code: {response.status_code}")

