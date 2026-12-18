# ============= QUEUE - Hàng đợi =============

# Khái niệm: Cấu trúc dữ liệu
# Nguyên tắc hoạt động: FIFO (First In First Out) - Vào trước ra trước

# Ví dụ:
    # Xếp hàng đợi thanh toán trong siêu thị
    # Hàng đợi in tài liệu

# Các thao tác cơ bản:
    # Khởi tạo:
        # Cách 1:
queue1 = []
        # Cách 2:
from collections import deque   
queue2 = deque()

    # enqueue (Thêm phần tử vào cuối hàng đợi):
queue1.append('A')
queue1.append('B')
print('Queue 1:', queue1)

queue2.append('A')
queue2.append('B')
queue2.append('C')
queue2.append('D')
print('Queue 2:', queue2)

    # dequeue (Xóa phần tử ở đầu hàng đợi):
        # Cách 1: tốn thời gian vì phải dịch chuyển các phần tử còn lại
item0 = queue1.pop(0)
print('Item 0:', item0)
print('Queue 1:', queue1)

        # Cách 2: nhanh hơn vì không phải dịch chuyển các phần tử còn lại
item1 = queue2.popleft()
print('Item 1:', item1)
print('Queue 2:', queue2)

    # peek (Xem phần tử ở đầu hàng đợi mà không xóa nó):
print('Peek Queue 1:', queue1[0])
print('Peek Queue 2:', queue2[0])

    # is_empty (Kiểm tra hàng đợi có rỗng hay không):
def is_empty(queue):
    return len(queue) == 0

print('Is Queue 1 empty?', is_empty(queue1))
print('Is Queue 2 empty?', is_empty(queue2))

# Ví dụ: Xếp hàng đợi thanh toán trong siêu thị
    # Khởi tạo hàng đợi
checkout = deque()
    # Thêm khách hàng vào hàng đợi
checkout.append('Nguyên Vũ')
checkout.append('Minh Nhật')
checkout.append('Khải Hoàng')
checkout.append('Bảo Lâm')
checkout.append('Quang Huy')
checkout.append('Xuân Tú')
    # hiển thị danh sách người đang xếp hàng đợi thanh toán
print('\nDanh sách đợi thanh toán:')
if is_empty(checkout):
    print('Không có khách hàng chờ thanh toán.')
else:
    for i in range(len(checkout)):
        print(f'{i + 1}. {checkout[i]}')
    # Phục vụ khách hàng theo thứ tự xếp hàng
while not is_empty(checkout):
    current_customer = checkout.popleft()
    print(f'Phục vụ khách hàng: {current_customer}')
print('Tất cả khách hàng đã được phục vụ.')