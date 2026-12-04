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
        # key không tồn tại -> None
print('Cash:', dict2.get('cash'))
        # key không tồn tại -> giá trị mặc định
print('Website:', dict2.get('website', 'Không có dữ liệu'))

    # Duyệt dictionary
        # Duyệt key
print('\nCác key trong dict2:')
for key in dict2.keys():
    print(key, end=' ')
        # Duyệt value
print('\n\nCác value trong dict2:')
for value in dict2.values():
    print(value, end=' ')
        # Duyệt cả key và value
print('\n\nCác key và value trong dict2:')
for key, value in dict2.items():
    print(key, ':', value)

# Update - Chỉnh sửa
    # Thêm mới
dict2['laptop'] = 'ASUS TUF Gaming'
dict2['hobbies'] = ['Playing game', 'Traveling']
    # Chỉnh sửa
dict2['school'] = 'THCS Ngô Quyền'
print('\nSau chỉnh sửa:', dict2)

# Delete - Xóa
    # Xóa theo key - del
del dict2['age']
    # Xóa theo key và return value - pop()
value = dict2.pop('laptop')
print('Giá trị vừa xóa:', value)

# Kiểm tra key có tồn tại hay không
print('name' in dict1) # False
print('name' in dict2) # True 