# ================  DICTIONARY - MAP ==================

# Bài Tập 1: Quản Lý Thông Tin Sinh Viên
# Yêu cầu: Tạo một dictionary lưu trữ thông tin sinh viên với các khóa: name, age, và grade. 
# Thực hiện các thao tác sau:
# 1. Thêm sinh viên với thông tin name = "John", age = 22, và grade = "A".
student = {
    'name': 'John',
    'age': 22,
    'grade': 'A'
}
# 2. Cập nhật grade của sinh viên thành "A+".
student['grade'] = 'A+'
# 3. Xóa thông tin age của sinh viên.
del student['age']
# 4. Kiểm tra xem name có trong dictionary không.
print('name' in student)  # True

# Bài Tập 2: Đếm Số Lần Xuất Hiện Của Từ Trong Chuỗi
# Yêu cầu: Viết chương trình nhận vào một chuỗi và trả về một dictionary đếm số lần xuất hiện của mỗi từ trong chuỗi.
sentence = 'this is a test this is only a test'
def count_words(sentence:str):
    # Tạo danh sách lưu toàn bộ từ trong chuỗi
        # strip(): Xóa khoảng trắng thừa ở đầu và cuối chuỗi
        # split(): Tách chuỗi thành danh sách các từ 
    words = sentence.strip().split()
    # Tạo dictionary để lưu kết quả
    result = {}
    # Duyệt từng từ trong danh sách
    for word in words:
        # Nếu từ chưa có trong dictionary -> thêm vào với giá trị là 1
        if word not in result:
            result[word] = 1
        # Nếu từ đã có trong dictionary -> tăng giá trị lên 1
        else:
            result[word] += 1
    return result
print('Số lần xuất hiện của mỗi từ trong chuỗi:', count_words(sentence))

# Bài Tập 3: Gộp Hai Dictionary
# Yêu cầu: Cho hai dictionary A và B. Viết chương trình gộp chúng lại. Nếu một key xuất hiện ở cả hai dictionary, cộng giá trị của chúng lại.
A = {'a': 100, 'b': 200, 'c': 300}
B = {'b': 250, 'c': 150, 'd': 400}
def merge_dicts(A:dict, B:dict):
    # Copy dict A sang dict result
    result = A.copy()
    # Duyệt từng key trong dict B
    for key in B:
        # Nếu key có trong result -> cộng giá trị của key đó trong dict B vào dict result
        if key in result:
            result[key] += B[key]
        # Nếu key không có trong result -> thêm key và giá trị của key đó trong dict B vào dict result
        else:
            result[key] = B[key]
    return result

print('Kết quả sau khi gộp hai dictionary:', merge_dicts(A, B))

# Bài Tập 4: Tìm Key Có Giá Trị Lớn Nhất
# Yêu cầu: Cho một dictionary có các cặp {key: value}. Viết chương trình để tìm key có giá trị lớn nhất.

# Bài Tập 5: Sắp Xếp Dictionary Theo Giá Trị
# Yêu cầu: Viết chương trình để sắp xếp một dictionary theo giá trị từ cao đến thấp.

# Bài Tập 6: Nhóm Các Phần Tử Theo Giá Trị
# Yêu cầu: Viết chương trình để nhóm các phần tử của một dictionary dựa trên giá trị của chúng. Ví dụ, các phần tử có cùng giá trị sẽ được đưa vào một danh sách.

# Bài Tập 7: Tạo Dictionary Từ Danh Sách
# Yêu cầu: Viết chương trình tạo một dictionary từ hai danh sách: một danh sách chứa key và một danh sách chứa value tương ứng.