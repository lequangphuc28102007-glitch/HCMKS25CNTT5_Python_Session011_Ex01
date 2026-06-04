product_info = ("SP001", "Áo polo nam", "Size L", 299000)

product_code = product_info[0]

product_name = product_info[1]

product_length = len(product_info)

product_info = (
    product_info[0],
    product_info[1],
    product_info[2],
    279000
)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)

# Tuple product_info ban đầu có bao nhiêu phần tử?
# 4 phần tử
# Phần tử "SP001" đang nằm ở index nào?
# 0
# Vì sao dòng sau lấy sai mã sản phẩm?
# product_code là phải lất index 0

#  Phần tử "Áo polo nam" đang nằm ở index nào?
# 1
# Vì sao dòng sau lấy sai tên sản phẩm?
#  product_name là phải lất index 1

# Vì sao dòng sau gây lỗi?
# Vì trong Python, tuple không có phương thức length().

# Muốn đếm số phần tử trong tuple, cần dùng hàm nào?
# len

# Vì sao dòng sau không hợp lệ?
# Vì tuple là kiểu dữ liệu bất biến (immutable), nghĩa là sau khi tạo ra thì không thể thay đổi giá trị các phần tử bên trong.
# Muốn cập nhật giá bán từ 299000 thành 279000, cần xử lý như thế nào?
# Cách làm là tạo một tuple mới với giá trị cần thay đổi.
