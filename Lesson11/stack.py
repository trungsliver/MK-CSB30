# =============== STACK - Ngăn xếp ===============

# Khái niệm: cấu trúc dữ liệu
# Nguyên tắc hoạt động: LIFO (Last In First Out) - Vào sau ra trước

# Ví dụ: 
    # Xếp đĩa chồng lên nhau
    # Lịch sử trình duyệt web

# Các thao tác cơ bản:
    # Create: tạo stack
stack = []
stack1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    # push/append: thêm phần tử vào cuối stack
stack.append(1)
stack.append(2)
stack.append(3)
print("stack:", stack) 

    # pop: loại bỏ phần tử cuối stack và trả về phần tử đó
removed_element = stack.pop()
print("Sau khi xóa:", stack)
print("Phần tử đã xóa:", removed_element)

    # peek: Xem phần tử ở đỉnh stack mà không xóa
print("Phần tử ở đỉnh stack:", stack[-1])
print("Phần tử ở đỉnh stack:", stack[(len(stack) - 1)])

    # is_empty: kiểm tra stack có rỗng hay không
def is_empty(stack):
    return len(stack) == 0

print("Stack có rỗng không?", is_empty(stack))
print("Stack1 có rỗng không?", is_empty(stack1))