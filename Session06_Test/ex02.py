# Câu 2: Vận dụng - Hệ thống đăng nhập bảo mật (4 điểm)
# password = False
# count = 1

# while password == True:
#     input_password = int(input("Bạn hãy nhập mật khẩu: "))
#     if input_password == 123456:
#         print("Đúng mật khẩu!!")
#         password = True
#     else:
#         print("Bạn nhập không đúng mật khẩu")
#         count += 1
#         count2 = 4 - count
#         print(f"Bạn còn {count2} lần nhập")
        
#     if count == 3:
#         print("Bạn đã quá số lần nhập mật khẩu")
#         password = True


password = "123456"
count = 0
max_input = 3

while count < max_input:
    input_password = input("Bạn hãy nhập mật khẩu: ")
    if input_password == password:
        print("Đúng mật khẩu!!")
        break
    else:
        print("Bạn nhập không đúng mật khẩu")
        count += 1
        count2 = 4 - count
        print(f"Bạn còn {count2} lần")
        
if count == max_input:
    print("Bạn hết số lần nhập")
