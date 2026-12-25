# Yersin OCR · Augmented 60

[Danh mục mô hình](../README.md) · [Trang dự án](../../README.md)

Bản này có cùng dung lượng và tệp nhãn với [Augmented](../augmented/README.md). Khi đối chiếu theo tên tensor, giá trị của cả 10 tensor khởi tạo đều khác.

Hậu tố `60` được giữ theo tên gốc. Không có nhật ký đi kèm để xác định ý nghĩa hoặc đơn vị của con số này.

## Thông tin bản xuất

| Thuộc tính | Giá trị |
| --- | --- |
| Thư mục ban đầu | `ocr_model_augmented60/` |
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
b10f344742b507c77ecce5854727937446b9426faa36d2097033b730853134cc  ocr.onnx
eefa23ed7e2c503a504d74f508f91fe21b4d610b9773556d03df57f9ef00de34  labels.json
```

Hai tệp trên chỉ được lưu cục bộ. Kết quả kiểm tra cấu trúc ONNX không cho biết độ chính xác nhận dạng.
