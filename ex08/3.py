try:
    a = input("Nhap so thu nhat: ")
    b = input("Nhap so thu hai: ")
    if not (a.replace('.', '', 1).isdigit() and b.replace('.', '', 1).isdigit()):
        raise TypeError("Chi duoc nhap so")
    a = float(a)
    b = float(b)
    print("Tong hai so =", a + b)
except TypeError as e:
    print("Loi:", e)
