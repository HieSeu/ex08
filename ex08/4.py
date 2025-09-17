mylist = [10, 20, 30]
try:
    idx = int(input("Nhap vi tri index: "))
    print("Gia tri:", mylist[idx])
except IndexError:
    print("Loi: Index nam ngoai pham vi")
