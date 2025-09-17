try:
    a = int(input("Nhap so a: "))
    b = int(input("Nhap so b: "))
    ketqua = a / b
    print("Ket qua:", ketqua)
except ArithmeticError as e:
    print("Loi toan hoc:", e)
