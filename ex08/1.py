try:
    a = int(input("Nhap so a: "))
    b = int(input("Nhap so b: "))
    ketqua = a / b
    print("Ket qua:", ketqua)
except ZeroDivisionError:
    print("Loi: Khong the chia cho 0")
