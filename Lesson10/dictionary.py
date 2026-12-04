# =============== DICTIONARY ===============

# Đặc điểm
    # Là 1 cấu trúc dữ liệu
    # key - value

# Create - Khởi tạo
    # Tạo dict rỗng
dict1 = {}
    # Tạo dict có sẵn dữ liệu
dict2 = {
    # key: value
    'name': 'Minh Nhật',
    'age': 14,
    'city': 'Hà Nội',
    'school': 'MindX Technology School'
}

# Read - Đọc dữ liệu
    # Truy cập bằng key
print('Name:', dict2['name'])
    # Truy cập bằng get()
print('Age:', dict2.get('age'))