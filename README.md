# Yersin OCR

[**ELGLabs**](https://github.com/ELGLabs) · Python 3.10+ · ONNX · [Giấy phép MIT](LICENSE) · [GitHub Releases](https://github.com/ELGLabs/yersin-ocr/releases)

**Yersin OCR** là bộ công cụ Python để kiểm tra cấu trúc mô hình nhận dạng ký tự quang học (OCR) ở định dạng ONNX. Dự án xuất phát từ nghiên cứu độc lập về CAPTCHA trên cổng đăng nhập của Đại học Yersin Đà Lạt.

Bạn có thể kiểm tra tệp ONNX ngay trên máy để xem phiên bản IR, số nút, số đầu vào và số đầu ra. Ví dụ đi kèm dùng ảnh giả lập và chạy ngoại tuyến.

> [!NOTE]
> **[Danh mục 7 phiên bản](models/README.md)** ghi lại nguồn gốc, cấu trúc và mã SHA-256 của từng bản. Git và [GitHub Releases](https://github.com/ELGLabs/yersin-ocr/releases) chưa có tệp mô hình hoặc nhãn. Ví dụ bên dưới chạy độc lập.

## Chạy thử

Từ thư mục gốc của dự án, tạo môi trường ảo với Python 3.10 trở lên.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
python example.py
```

<details>
<summary>Windows PowerShell</summary>

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install .
python example.py
```

</details>

[Ví dụ](example.py) tạo một mô hình ONNX trong bộ nhớ để tính trung bình bốn điểm ảnh có mức xám 0, 64, 128 và 192. Nếu môi trường đã sẵn sàng, bạn sẽ thấy kết quả sau.

```text
Độ sáng trung bình của 4 điểm ảnh: 96.0
```

## Kiểm tra mô hình ONNX trên máy

Thay đường dẫn mẫu bằng đường dẫn đến tệp ONNX chứa đầy đủ trọng số.

```bash
python example.py --check models/example.onnx
```

Lệnh `--check` kiểm tra đồ thị mà không chạy suy luận. Khi tệp hợp lệ, lệnh in phiên bản IR của ONNX, số nút, số đầu vào và số đầu ra. Kết quả này không đánh giá độ chính xác OCR.

| Mã thoát | Ý nghĩa |
| --- | --- |
| `0` | Tệp đã qua kiểm tra cấu trúc. |
| `1` | Không thể đọc tệp hoặc cấu trúc ONNX không hợp lệ. |

## Kiểm thử

Bộ kiểm thử dùng dữ liệu giả lập trong thư mục tạm. Bạn có thể chạy ngay sau khi cài đặt.

```bash
python -m unittest discover -s tests -v
```

## Tác giả và giấy phép

**[Trần Nguyễn Tuấn Anh (@dopaemon)](https://github.com/dopaemon)** · **[ELGLabs](https://github.com/ELGLabs)**

[Giấy phép MIT](LICENSE) cho phép sử dụng, sửa đổi và phân phối phần mềm, kể cả trong sản phẩm thương mại. Khi sao chép toàn bộ hoặc một phần đáng kể của phần mềm, hãy giữ nguyên thông báo bản quyền và nội dung cấp phép trong tệp `LICENSE`.

Yersin OCR không đại diện cho Đại học Yersin Đà Lạt. Giấy phép phần mềm không cấp quyền đối với dữ liệu, trọng số hay nhãn hiệu của bên thứ ba.
