length = 15
print(length)

prices = [10, 20, 30, 40, 50]
print(prices)

name, price, qty = 'Soap', 12.6, 5
print(name, price, qty)

# id() คือ ฟังก์ชันที่ใช้ในการตรวจสอบตำแหน่งของตัวแปรในหน่วยความจำ
a, b, c = 1, 1, 1
print(id(a), id(b), id(c))

d = e = f = 1
print(id(d), id(e), id(f))