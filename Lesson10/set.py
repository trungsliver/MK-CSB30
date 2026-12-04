# ============= SET =============

# Đặc điểm:
    # Là 1 cấu trúc dữ liệu
    # Không có thứ tự (unordered)
    # Không cho phép phần tử trùng lặp

# Create - Khởi tạo
    # Tạo set rỗng
set1 = set()
    # Tạo set có sẵn dữ liệu
set2 = {1, 2, 3, 4, 5}

# Các thao tác cơ bản
    # Thêm phần tử - add()
set2.add(6)
    # Xóa phần tử - remove(): nếu không có phần tử sẽ báo lỗi
set2.remove(3)
    # Xóa phần tử - discard(): nếu không có phần tử sẽ không báo lỗi
set2.discard(10)
    # Duyệt phần tử trong set
print('Các phần tử trong set2:')
for item in set2:
    print(item)

# Các thao tác khác
set3 = {1, 2, 3, 4, 5}
set4 = {4, 5, 6, 7, 8}

    # intersection (phép giao): lấy phần tử chung
print('\nIntersection:', set3.intersection(set4))
print('Intersection (dùng &):', set3 & set4)

    # union (phép hợp): lấy tất cả phần tử
print('\nUnion:', set3.union(set4))
print('Union (dùng |):', set3 | set4)

    # difference (phép hiệu): lấy phần tử chỉ có ở set3
print('\nDifference:', set3.difference(set4))
print('Difference (dùng -):', set3 - set4)