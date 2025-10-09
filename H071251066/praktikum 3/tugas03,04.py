nama_admin = "00112233"
nama_password = "makassar"
Test01 = input("masukkan username: ")
Test01pw = input("masukkan password: ")
if Test01 == nama_admin and Test01pw == nama_password:
    print("login berhasil")
else:
    print("login gagal, coba lagi")
    Test02 = input("masukkan username: ")
    Test02pw = input("masukkan password: ")
    if Test02 == nama_admin and Test02pw == nama_password:
        print("login berhasil")
    else:
        print("login gagal, coba lagi")
        Test03 = input("masukkan username: ")
        Test03pw = input("masukkan password: ")
        if Test03 == nama_admin and Test03pw == nama_password:
            print("login berhasil")
        else:
            print("akun diblokir")