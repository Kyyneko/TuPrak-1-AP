data = {
    "nama01" : "Andi", "nilai01" : 85,
    "nama02" : "budi", "nilai02" : 70,
    "nama03" : "chika", "nilai03" : 90
}
nama_siswa = [data["nama01"], data["nama02"], data["nama03"]]
nilai_siswa = [data["nilai01"], data["nilai02"], data["nilai03"]]
rata_rata_kelas = data["nilai01"] + data["nilai02"] + data["nilai03"]/3
nilai_tertinggi = max(nilai_siswa)
nilai_terendah = min(nilai_siswa)
if nilai_siswa[0] >= 85:
    print(f"{nama_siswa[0]} : {nilai_siswa[0]} : lulus")
elif 70 < nilai_siswa[0] <= 84:
    print(f"{nama_siswa[0]} : {nilai_siswa[0]} : lulus")
elif 50 < nilai_siswa[0] <= 69:
    print(f"{nama_siswa[0]} : {nilai_siswa[0]} : lulus")
else:
    print(f"{nama_siswa[0]} : {nilai_siswa[0]} : gagal")
if nilai_siswa[1] >= 85:
    print(f"{nama_siswa[1]} : {nilai_siswa[1]} : lulus")
elif 70 < nilai_siswa[1] <= 84:
    print(f"{nama_siswa[1]} : {nilai_siswa[1]} : lulus")
elif 50 < nilai_siswa[1] <= 69:
    print(f"{nama_siswa[1]} : {nilai_siswa[1]} : lulus")
else:
    print(f"{nama_siswa[1]} : {nilai_siswa[1]} : gagal")
if nilai_siswa[2] >= 85:
    print(f"{nama_siswa[2]} : {nilai_siswa[2]} : lulus")
elif 70 < nilai_siswa[2] <= 84:
    print(f"{nama_siswa[2]} : {nilai_siswa[2]} : lulus")
elif 50 < nilai_siswa[2] <= 69:
    print(f"{nama_siswa[2]} : {nilai_siswa[2]} : lulus")
else:
    print(f"{nama_siswa[2]} : {nilai_siswa[2]} : gagal")
print(f"rata-rata kelas adalah {rata_rata_kelas}")
print(f"nilai tertinggi adalah {nilai_tertinggi}")
print(f"nilai terendah adalah {nilai_terendah}")

