# Yersin OCR · Cropped 80

[Danh mục mô hình](../README.md) · [Trang dự án](../../README.md)

Tệp ONNX có cùng số byte và số nút với [Cropped](../cropped/README.md). Tệp nhãn cũng giống hệt. Hai bản có mã SHA-256 khác nhau vì giá trị của cả 10 tensor khởi tạo đều khác.

Tài liệu đi kèm không định nghĩa hậu tố `80`. Không thể suy ra đơn vị hoặc thông số huấn luyện từ tên này.

## Thông tin bản xuất

| Thuộc tính | Giá trị |
| --- | --- |
| Thư mục ban đầu | `ocr_model_cropped80/` |
| Công cụ xuất | PyTorch 2.14.1 |
| Định dạng | ONNX IR 8 · opset 17 |
| Số nút trong đồ thị chính | 18 |
| Số tensor khởi tạo | 10 |

## Đối chiếu tệp cục bộ

| Tệp | Dung lượng (byte) |
| --- | ---: |
| `ocr.onnx` | 977.212 |
| `labels.json` | 232 |

**SHA-256**

```text
0d4fe0375c5ee258dc6ba40cff2a543ab61833b1fd0c4fac50740f3b0ae1fea0  ocr.onnx
eefa23ed7e2c503a504d74f508f91fe21b4d610b9773556d03df57f9ef00de34  labels.json
```

Hai tệp trên chỉ được lưu cục bộ. Kết quả kiểm tra cấu trúc ONNX không cho biết độ chính xác nhận dạng.
