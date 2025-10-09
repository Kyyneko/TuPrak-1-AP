buku = [
    {"id" : 1, "judul" : "belajar python", "stok" : 1, "harga" : 85000},
    {"id" : 2, "judul" : "algoritma dasar", "stok" : 3, "harga" : 120000},
    {"id" : 3, "judul" : "struktur data", "stok" : 2, "harga" : 95000}
]
print("=== Menu Inventori Buku ===")
print("1. Tampilkan semua buku")
print("2. Tambah semua buku")
print("3. Ubah stok baru")
print("4. Buku dengan stok < 5")
print("5. Hitung total nilai inventori")
menu= int(input("masukkan menu: "))

if menu == 1:
    print("daftar buku: ")
    print(buku[0])
    print(buku[1])
    print(buku[2])
    # print(f"id: {buku[0]["id"]}, judul: {buku[0]}, stok: {buku[0]}, harga: {buku[0]}" )
    # print(f"id: {buku[1]["id"]}, judul: {buku[1]}, stok: {buku[1]}, harga: {buku[1]}" )
    # print(f"id: {buku[2]}, judul: {buku[2]}, stok: {buku[2]}, harga: {buku[2]}" )
elif menu == 2:
    id_baru = int(input("masukkan id: "))
    judul_baru = (input("masukkan judul: "))
    stok_baru = int(input("masukkan stok: "))
    harga_baru = int(input("masukkan harga: "))
    buku_baru = {"id": id_baru,"judul": judul_baru, "stok": stok_baru, "harga": harga_baru}
    buku.append(buku_baru)
    print("buku berhasil ditambahkan!")
    print(f"id: {buku[0]['id']} | judul: {buku[0]['judul']} | stok: {buku[0]['stok']} | harga: {buku[0]['harga']}")
    print(f"id: {buku[1]['id']} | judul: {buku[1]['judul']} | stok: {buku[1]['stok']} | harga: {buku[1]['harga']}")
    print(f"id: {buku[2]['id']} | judul: {buku[2]['judul']} | stok: {buku[2]['stok']} | harga: {buku[2]['harga']}")
    print(f"id: {buku[3]['id']} | judul: {buku[3]['judul']} | stok: {buku[3]['stok']} | harga: {buku[3]['harga']}")
elif menu == 3:
    id_edit = int(input("masukkan ID buku: "))
    stok_baru = int(input("masukkan stok baru: "))
    if id_edit == buku[0]['id']:
        buku[0]['stok'] = stok_baru
    elif  id_edit == buku[1]['id']:
        buku[1]['stok'] = stok_baru
    elif id_edit == buku[2]['id']:
        buku[2]['stok'] = stok_baru
    else:
        print("ID tidak ditemukan")
    print("data update buku stok:")
    print(f"id: {buku[0]['id']} | judul: {buku[0]['judul']} | stok: {buku[0]['stok']} | harga: {buku[0]['harga']}")
    print(f"id: {buku[1]['id']} | judul: {buku[1]['judul']} | stok: {buku[1]['stok']} | harga: {buku[1]['harga']}")
    print(f"id: {buku[2]['id']} | judul: {buku[2]['judul']} | stok: {buku[2]['stok']} | harga: {buku[2]['harga']}")
elif menu == 4:
    print("buku dengan stok < 5:")
    if buku[0]['stok'] < 5:
        print(f"id: {buku[0]['id']} | judul: {buku[0]['judul']} | stok: {buku[0]['stok']} | harga: {buku[0]['harga']}")
    if buku[1]['stok'] < 5:
        print(f"id: {buku[1]['id']} | judul: {buku[1]['judul']} | stok: {buku[1]['stok']} | harga: {buku[1]['harga']}")
    if buku[2]['stok'] < 5:
        print(f"id: {buku[2]['id']} | judul: {buku[2]['judul']} | stok: {buku[2]['stok']} | harga: {buku[2]['harga']}")
elif menu == 5:
    total_nilai = (buku[0]['stok'] * buku[0]['harga'] + buku[1]['stok'] * buku[1]['harga'] + buku[2]['stok'] * buku[2]['harga'] ) 
    print(f"Total Nilai Inventori: Rp {total_nilai}")
else:
    print("menu tidak valid")
