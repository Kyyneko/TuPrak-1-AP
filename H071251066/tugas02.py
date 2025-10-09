barang = ["buku", "pensil", "pulpen"]
harga = [20000, 3000, 5000]
jumlah = [2, 5, 3]

total_buku = harga[0] * jumlah[0]
total_pensil = harga[1] * jumlah[1]
total_pulpen = harga[2] * jumlah[2]

total_list = [total_buku, total_pensil, total_pulpen]

total_belenja = total_list[0] + total_list[1] + total_list[2]
total_jumlah = jumlah[0] + jumlah[1] + jumlah[2]
hasil = {
    "buku" : total_buku,
    "pensil" : total_pensil,
    "pulpen" : total_pulpen,
    "total_belanja" : total_belenja
}

test_1 = total_buku > total_pulpen
test_2 = total_belenja > 50000
test_3 = total_jumlah > 5
print(test_1, test_2, test_3)
print(total_buku, total_pensil, total_pulpen, total_jumlah, total_belenja)