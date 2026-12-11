# Bài 1: Tạo Stack và thực hiện push/pop
# Yêu cầu:
# 	- Tạo Stack
stack = []
# 	- Thêm các số: 1, 2, 3
stack.append(1)
stack.append(2)
stack.append(3)
# 	- Lấy ra 1 phần tử
top_element = stack.pop()
print("Phần tử lấy ra:", top_element)
# 	- In Stack
print("Stack hiện tại:", stack)

# Bài 2: Đảo ngược chuỗi bằng Stack
# Yêu cầu:
# 	- Nhập chuỗi "python"
# 	- Dùng Stack để đảo ngược
input_string = "python"
stack = []
# Thêm từng ký tự vào stack
for char in input_string:
    stack.append(char)
print("Stack sau khi thêm các ký tự:", stack)
    # Lấy từng ký tự để ghéo thành string mới
reversed_string = ""
while len(stack) > 0:
    reversed_string += stack.pop()
print("Chuỗi đảo ngược:", reversed_string)

# Bài 3: Kiểm tra dấu ngoặc hợp lệ
# Chuỗi được gọi là hợp lệ nếu:
#     	1. Các dấu ngoặc mở và ngoặc đóng khớp với nhau đúng thứ tự: () [] {}
#     	2. Mỗi dấu ngoặc mở phải có dấu ngoặc đóng tương ứng
# Gợi ý:
#     	- Dùng stack để lưu các dấu ngoặc mở.
#     	- Khi gặp dấu ngoặc đóng, kiểm tra xem nó có khớp với dấu ngoặc mở trên cùng của stack không.
def is_valid_parentheses(s:str):
    stack = []
    # Duyệt từng ký tự trong chuỗi
    for char in s:
        # Nếu là dấu ngoặc mở -> thêm vào stack
        if char in "([{":
            stack.append(char)
        # Nếu là dấu ngoặc đóng -> kiểm tra stack
        elif char in ")]}":
            if len(stack) == 0:
                return False
            else:
                top = stack.pop()
                if char == ")" and top != "(":
                    return False
                elif char == "]" and top != "[":
                    return False
                elif char == "}" and top != "{":
                    return False
    # Nếu stack còn phần tử thì chuỗi không hợp lệ
    return len(stack) == 0

str1 = "([]){}"     # True
print("str1:", is_valid_parentheses(str1))

str2 = "([))]"      # False
print("str2:", is_valid_parentheses(str2))

str3 = "}([]){"     # False
print("str3:", is_valid_parentheses(str3))

str4 = "([{)}]"    # False
print("str4:", is_valid_parentheses(str4))

# Bài 4: Đóng vai trò là 1 lập trình viên xây dựng ứng dụng web đơn giản. Hãy phát triển 2 chức năng:
# 	- Back: quay lại trang web trước đó
# 	- Forward: tiến tới trang web bạn vừa quay lại
# Yêu cầu: xây dựng lớp Browser có 3 phương thức (visit_page, back, forward)
# Gợi ý: sử dụng 2 stack để lưu lịch sử back và lịch sử forward

class Browser:
    def __init__(self):
        # Stack lưu lịch sử các trang đã truy cập (back)
        self.back_stack = []
        # Stack lưu lịch sử các trang đã quay lại (forward)
        self.forward_stack = []

    # Phương thức truy cập website mới
    def visit_page(self, url):
        # Thêm url vào back_stack
        self.back_stack.append(url)
        # Khi truy cập trang mới, forward_stack sẽ bị xóa
        self.forward_stack.clear()
        print(f"\nĐang truy cập: {url}")

    # Phương thức quay lại trang trước đó
    def back(self):
        if len(self.back_stack) > 1:
            # Xóa trang hiện tại khỏi back_stack và thêm vào forward_stack
            current_page = self.back_stack.pop()
            self.forward_stack.append(current_page)
            print(f"\nQuay lại: {self.back_stack[-1]}")
        else:
            print("\nKhông thể quay lại, đây là trang đầu tiên.")

    # Phương thức tiến tới trang vừa quay lại
    def forward(self):
        if len(self.forward_stack) > 0:
            # Lấy trang từ forward_stack và thêm vào back_stack
            next_page = self.forward_stack.pop()
            self.back_stack.append(next_page)
            print(f"\nTiến tới: {next_page}")
        else:
            print("\nKhông thể tiến tới, không có trang nào trong forward.")

# ================ TEST =================
    # Khởi tạo trình duyệt
browser = Browser()
    # Truy cập các trang web
browser.visit_page("www.google.com")
browser.visit_page("www.facebook.com")
browser.visit_page("www.youtube.com")
browser.visit_page("www.github.com")
browser.visit_page('www.tiktok.com')

while True:
    print("============ MENU ============")
    print("1. Truy cập trang web mới")
    print("2. Quay lại trang trước đó")
    print("3. Tiến tới trang vừa quay lại")
    print("4. Thoát")
    print('==============================')
    choice = input("Chọn chức năng (1-4): ")
    if choice == '1':
        url = input("Nhập URL trang web: ")
        browser.visit_page(url)
    elif choice == '2':
        browser.back()
    elif choice == '3':
        browser.forward()
    elif choice == '4':
        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")