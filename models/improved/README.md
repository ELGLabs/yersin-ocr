# Yersin OCR · Improved

[Danh mục mô hình](../README.md) · [Trang dự án](../../README.md)

Bản này có 19 nút và 12 tensor khởi tạo. Tệp nhãn giống hệt [Attention](../attention/README.md), trong khi hai tệp ONNX có dung lượng và cấu trúc khác nhau.

Tên `improved` được giữ theo thư mục ban đầu. Chưa có kết quả đo trên cùng bộ dữ liệu để kết luận bản này chính xác hơn các bản khác.

## Thông tin bản xuất

| Thuộc tính | Giá trị |
| --- | --- |
| Thư mục ban đầu | `ocr_model_improved/` |
| Công cụ xuất | PyTorch 2.14.1 |
| Định dạng | ONNX IR 8 · opset 17 |
| Số nút trong đồ thị chính | 19 |
| Số tensor khởi tạo | 12 |

## Đối chiếu tệp cục bộ

| Tệp | Dung lượng (byte) |
| --- | ---: |
| `ocr.onnx` | 2.409.743 |
| `labels.json` | 183 |

**SHA-256**

```text
d69eea9a3cb73b631718dca7d797d1086fca5dfd04cf823537ec12a3c402ff60  ocr.onnx
c1e07e9a6c03e3b999ab92dff2763890586b13bcf65664d317d643283c5766c1  labels.json
```

Hai tệp trên chỉ được lưu cục bộ. Kết quả kiểm tra cấu trúc ONNX không cho biết độ chính xác nhận dạng.
