# Yersin OCR · CTC

[Danh mục mô hình](../README.md) · [Trang dự án](../../README.md)

Đây là bản từng được lưu dưới tên `ocr.onnx` ở thư mục gốc của dự án. Hai tệp trùng từng byte nên chỉ giữ lại bản trong `models/ctc/`.

Chỉ bản CTC có tệp nhãn dài 273 byte. Nội dung tệp này khác với tệp nhãn của sáu bản còn lại. Tên CTC được giữ theo thư mục cũ.

## Thông tin bản xuất

| Thuộc tính | Giá trị |
| --- | --- |
| Thư mục ban đầu | `ocr_model_ctc/` |
| Công cụ xuất | PyTorch 2.14.1 |
| Định dạng | ONNX IR 8 · opset 17 |
| Số nút trong đồ thị chính | 51 |
| Số tensor khởi tạo | 13 |

## Đối chiếu tệp cục bộ

| Tệp | Dung lượng (byte) |
| --- | ---: |
| `ocr.onnx` | 3.624.377 |
| `labels.json` | 273 |

**SHA-256**

```text
b0b62c3ac0cc4d686ed1b45c3fa9061a57a86aabceed23a5063fb2e16e1f6069  ocr.onnx
1315bb22feea7891d5404d1bde2db0061e953456b3de7c58817e042fa8f26a1e  labels.json
```

Hai tệp trên chỉ được lưu cục bộ. Kết quả kiểm tra cấu trúc ONNX không cho biết độ chính xác nhận dạng.
