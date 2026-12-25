# Danh mục mô hình Yersin OCR

[← Trang dự án](../README.md)

Có **7 bản xuất ONNX khác nhau** trong kho lưu trữ cục bộ. Chọn tên một bản để xem nguồn gốc, kích thước chính xác và mã SHA-256 của hai tệp đi kèm. Trên GitHub, mỗi thư mục chỉ chứa tài liệu.

| Phiên bản | ONNX (byte) | Số nút | SHA-256 của ONNX¹ | Đặc điểm để nhận diện |
| --- | ---: | ---: | --- | --- |
| [Attention](attention/README.md) | 5.780.977 | 380 | `c1bcd2bd1972` | Cùng tệp nhãn với Improved |
| [Augmented](augmented/README.md) | 977.212 | 18 | `6158b6684a52` | Trùng với bản lưu trong `ocr_model/` trước đây |
| [Augmented 60](augmented60/README.md) | 977.212 | 18 | `b10f344742b5` | Cùng cấu trúc với Augmented, khác giá trị tensor |
| [Cropped](cropped/README.md) | 977.212 | 18 | `e8fc767abccf` | Bản mang tên `cropped` không có hậu tố |
| [Cropped 80](cropped80/README.md) | 977.212 | 18 | `0d4fe0375c5e` | Cùng cấu trúc với Cropped, khác giá trị tensor |
| [CTC](ctc/README.md) | 3.624.377 | 51 | `b0b62c3ac0cc` | Trùng với tệp `ocr.onnx` từng nằm ở thư mục gốc |
| [Improved](improved/README.md) | 2.409.743 | 19 | `d69eea9a3cb7` | Cùng tệp nhãn với Attention |

¹ Bảng hiển thị 12 ký tự đầu của mã SHA-256. Mỗi trang chi tiết ghi đủ 64 ký tự cho cả `ocr.onnx` và `labels.json`.

## Vì sao có bốn tệp cùng dung lượng?

Augmented, Augmented 60, Cropped và Cropped 80 có cùng cấu trúc đồ thị và cùng nội dung `labels.json`. Khi so sánh từng cặp, cả 10 tensor khởi tạo đều có giá trị khác nhau. Vì vậy, chỉ nhìn tên tệp và dung lượng sẽ không phân biệt được bốn bản này.

## Phạm vi kiểm tra

Cả 7 tệp đều ghi nhận PyTorch 2.14.1, ONNX IR 8 và opset 17. Các đồ thị đã qua kiểm tra cấu trúc bằng `onnx.checker` và các tệp nhãn đều đọc được dưới dạng JSON.

Các tên phiên bản được giữ theo thư mục ban đầu. Không có nhật ký đi kèm giải thích hậu tố `60`, `80` hay kết quả đánh giá trên cùng một tập kiểm thử. Số nút và dung lượng tệp không đủ để xếp hạng độ chính xác của các bản.
