# Yersin OCR · Cropped

[Danh mục mô hình](../README.md) · [Trang dự án](../../README.md)

Bản này mang tên `cropped` trong bộ thử nghiệm gốc. Cấu trúc đồ thị trùng với [Cropped 80](../cropped80/README.md) và [Augmented](../augmented/README.md) khi bỏ qua giá trị của các tensor khởi tạo.

Cả 10 tensor khởi tạo đều khác so với Cropped 80. Tên thư mục gợi ý thử nghiệm cắt ảnh, nhưng tệp xuất không ghi rõ vùng cắt hay quy trình tạo dữ liệu.

## Thông tin bản xuất

| Thuộc tính | Giá trị |
| --- | --- |
| Thư mục ban đầu | `ocr_model_cropped/` |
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
e8fc767abccfa9f5f540618823b8e22babdbb3a51fa8f4dfddc98ce35a8f2404  ocr.onnx
eefa23ed7e2c503a504d74f508f91fe21b4d610b9773556d03df57f9ef00de34  labels.json
```

Hai tệp trên chỉ được lưu cục bộ. Kết quả kiểm tra cấu trúc ONNX không cho biết độ chính xác nhận dạng.
