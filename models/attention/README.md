# Yersin OCR · Attention

[Danh mục mô hình](../README.md) · [Trang dự án](../../README.md)

Bản có nhiều nút nhất trong đợt kiểm kê, 380 nút. Tệp nhãn trùng từng byte với [Improved](../improved/README.md), nhưng hai đồ thị khác nhau cả về số nút lẫn số tensor khởi tạo.

Tên thư mục gợi ý cơ chế attention. Tệp xuất không kèm mô tả về loại attention hay quy trình huấn luyện.

## Thông tin bản xuất

| Thuộc tính | Giá trị |
| --- | --- |
| Thư mục ban đầu | `ocr_model_attention/` |
| Công cụ xuất | PyTorch 2.14.1 |
| Định dạng | ONNX IR 8 · opset 17 |
| Số nút trong đồ thị chính | 380 |
| Số tensor khởi tạo | 26 |

## Đối chiếu tệp cục bộ

| Tệp | Dung lượng (byte) |
| --- | ---: |
| `ocr.onnx` | 5.780.977 |
| `labels.json` | 183 |

**SHA-256**

```text
c1bcd2bd19720d49aabd133f807c5ea34637b53693cdfc0834d6ecfe618ae862  ocr.onnx
c1e07e9a6c03e3b999ab92dff2763890586b13bcf65664d317d643283c5766c1  labels.json
```

Hai tệp trên chỉ được lưu cục bộ. Kết quả kiểm tra cấu trúc ONNX không cho biết độ chính xác nhận dạng.
