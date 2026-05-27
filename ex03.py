total_invoce = int(input("Nhập vào số lượng hóa đơn"))
max = None
min = None

for i in range(1,total_invoce + 1):
    money = float(input(f"Nhập hóa đơn {i}: "))
    if max is None or money > max :
        max = money
    if min is None or money < min :
        min = money
print(f"hóa đơn có giá trị lớn nhất là: {max}")
print(f"hóa đơn có giá trị nhỏ nhất là: {min}")

