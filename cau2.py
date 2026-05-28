count = 0
for i in range(1,4):
    password = int(input('Nhập vào mật khẩu 6 chữ số của bạn: '))
    if (password == 123456):
        print('đăng nhập thành công')
        break
    else:
        count = count + 1
    if (count == 3):
        print('tài khoản của bạn bị khóa')