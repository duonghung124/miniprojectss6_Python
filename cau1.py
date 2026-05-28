
price = float(input('nhập vào đơn giá của sản phẩm: '))
quantity = int(input('nhập vào số lượng sản phẩm: '))

total = price * quantity
if (total >= 1000000):
    total = total * 0.9
print('số tiền cuối cùng:',total)



