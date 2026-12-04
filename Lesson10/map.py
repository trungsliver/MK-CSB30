# ============ MAP ============

# Tác dụng: biến đổi hoàng loạt phần tử của 1 tập hợp dữ liệu

# Hàm map(fuction, iterable)
    # function: hàm xử lý từng phần tử
    # iterable: tập hợp dữ liệu (list, tuple, set, dict, string)

# Ví dụ: cho 1 danh sách tên học sinh viết hoa lộn xộn
# Yêu cầu: Dùng map biến đổi tất cả các tên học sinh thành chữ hoa
students = ['mInH NHaT', 'kHAi hOaNg', 'quAnG HuY', 'nGuYEn vU', 'XuAN tu', 'bAo lAM']

    # Cách 1: Dùng hàm xác định (hàm thông thường)
def to_upper(name):
    return name.upper()
upper_students_1 = map(to_upper, students)
print('Cách 1:', list(upper_students_1))

    # Cách 2: Dùng lambda function (hàm không xác định / hàm không tên)
upper_students_2 = map(lambda name: name.upper(), students)
print('Cách 2:', list(upper_students_2))