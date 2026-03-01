# Thuật toán mã hóa Playfair (Playfair Cipher)

Dự án này cài đặt thuật toán mã hóa đối xứng **Playfair** phục vụ cho môn học **Cơ sở an toàn thông tin**.

## 1. Thông tin sinh viên
- **Họ và tên:** Nguyen Duc Long 20234021
- **Ví dụ kiểm thử:** "Do you like to study a cryptography course"

## 2. Cách hoạt động
Thuật toán sử dụng ma trận $5 \times 5$ để mã hóa các cặp ký tự (bigrams).
- Loại bỏ ký tự đặc biệt và khoảng trắng.
- Thay thế 'J' bằng 'I'.
- Chèn ký tự độn 'X' cho các cặp trùng hoặc thông điệp lẻ.

## 3. Hướng dẫn chạy chương trình
Yêu cầu máy tính đã cài đặt **Python 3**.

1. Mở Terminal/CMD tại thư mục dự án.
2. Chạy lệnh:
   ```bash
   python playfair.py