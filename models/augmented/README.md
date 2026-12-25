# Yersin OCR · Augmented

[Danh mục mô hình](../README.md) · [Trang dự án](../../README.md)

Cả hai tệp trong thư mục cũ `ocr_model/` trùng từng byte với bản này. Đây là nơi lưu cặp tệp đó sau khi dọn các bản sao.

So với [Augmented 60](../augmented60/README.md), cấu trúc đồ thị và tệp nhãn giống nhau. Cả 10 tensor khởi tạo đều có giá trị khác nhau. Tệp ONNX không ghi lại các phép tăng cường dữ liệu đã dùng.

## Thông tin bản xuất

| Thuộc tính | Giá trị |
| --- | --- |
| Thư mục ban đầu | `ocr_model_augmented/` |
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
6158b6684a52ebb5bf9280b3f05b882f7c1a350fb65a10315e7051939988f594  ocr.onnx
eefa23ed7e2c503a504d74f508f91fe21b4d610b9773556d03df57f9ef00de34  labels.json
```

Hai tệp trên chỉ được lưu cục bộ. Kết quả kiểm tra cấu trúc ONNX không cho biết độ chính xác nhận dạng.
