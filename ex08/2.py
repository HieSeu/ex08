try:
    n = input("Nhap mot so nguyen: ")
    if not n.isdigit():
        raise ValueError("Day khong phai so nguyen")
    n = int(n)
    print("Ban da nhap:", n)
except ValueError as e:
    print("Loi:", e)
