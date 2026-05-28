total_number = 0
number_packages = 0

for i in range(100):
    quantity = int(input('nhap so luong tung thung: '))
    if (quantity < 0):
        print('so luong khong hop le bo qua thung này')
    elif (quantity == 0):
        break
    else:
        total_number += number_packages
        number_packages += 1
print('tong so thung hang hop le dã đếm:',total_number)
print('tong so san pham da thu dc',number_packages)