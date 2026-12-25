# Yersin University Login CAPTCHA OCR Lab

Kho lưu trữ dữ liệu và các phiên bản mô hình OCR liên quan đến CAPTCHA đăng nhập của Yersin University. Phần mã trong `yersin_ocr_lab/` kiểm tra cấu trúc mô hình ONNX ngoại tuyến. Dự án độc lập, không phải sản phẩm chính thức của trường.

## Chạy ví dụ

Nếu máy đã có môi trường `.venv` với các thư viện của dự án, chạy từ thư mục gốc trên macOS hoặc Linux.

```bash
.venv/bin/python example.py
```

Khi cài lần đầu, dùng Python 3.10 trở lên. Các lệnh dưới đây dùng Python 3.13.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install .
python example.py
```

Ví dụ tạo một mô hình ONNX nhỏ ngay trong bộ nhớ. Mô hình tính trung bình bốn mức xám 0, 64, 128 và 192, nên bạn có thể kiểm tra môi trường mà không cần tải ảnh hay trọng số.

```text
Độ sáng trung bình của 4 điểm ảnh: 96.0
```

## Kiểm tra một tệp ONNX

Các lệnh dùng `python` bên dưới giả định bạn đã chạy `source .venv/bin/activate`. Thay đường dẫn mẫu bằng đường dẫn đến tệp ONNX có sẵn trên máy. Tệp cần chứa các trọng số bên trong.

```bash
python example.py --check models/ctc/ocr.onnx
```

Lệnh `--check` dùng bộ kiểm tra của ONNX để xác thực đồ thị và in phiên bản IR, số nút, số đầu vào và số đầu ra. Mã thoát là `0` khi hợp lệ và `1` khi thiếu tệp hoặc tệp không hợp lệ. Kết quả này không đo độ chính xác OCR. Ví dụ không đọc CAPTCHA hay kết nối cổng đăng nhập.

## Cấu trúc thư mục

```text
.
├── data/
│   ├── samples/           # 20 ảnh mẫu đã có trong Git
│   └── raw/               # Dữ liệu cục bộ
│       ├── original/      # Ảnh còn lại trong data/ cũ
│       └── additional/    # Trước đây là new_data/
├── models/                # Mỗi phiên bản có ocr.onnx và labels.json
├── yersin_ocr_lab/        # Hàm kiểm tra tệp ONNX
├── tests/                 # Kiểm thử bằng dữ liệu giả lập
├── legacy/                # Bản lưu cục bộ của hai script gốc
├── example.py             # Ví dụ và lệnh kiểm tra tệp
├── LICENSE                # GNU Affero General Public License v3
└── pyproject.toml         # Tên gói, phiên bản Python và thư viện
```

Git bỏ qua `data/raw/`, các bản xuất trong `models/` và thư mục lưu trữ `legacy/`. Một bản clone mới có 20 ảnh mẫu và thư mục mô hình trống. Hãy sao lưu riêng các thư mục cục bộ trước khi chuyển máy hoặc xóa các tệp bị Git bỏ qua.

Các thư mục `ocr_model_*` cũ nằm trong `models/` và được bỏ tiền tố `ocr_model_`. Tệp `ocr.onnx` ở thư mục gốc trùng với `models/ctc/ocr.onnx`. Cặp tệp trong `ocr_model/` trùng với cặp trong `models/augmented/`. Mỗi bản trùng chỉ được giữ ở một nơi.

Hai tệp trong `legacy/` giữ nguyên các đường dẫn tương đối và phụ thuộc của bố cục cũ. Gói Python hiện tại không cài đặt hoặc chạy các script này.

## Kiểm thử

```bash
python -m unittest discover -s tests -v
```

Các bài kiểm thử chạy trong thư mục tạm, bao gồm ví dụ tính độ sáng và các trường hợp tệp ONNX hợp lệ, thiếu, rỗng hoặc hỏng.

## Giấy phép

Mã nguồn của dự án được phát hành theo [GNU Affero General Public License, phiên bản 3](LICENSE) (`AGPL-3.0-only`).

- Khi phân phối bản sửa đổi thuộc phạm vi giấy phép, bạn phải giữ giấy phép AGPLv3 và cung cấp mã nguồn tương ứng theo các điều khoản áp dụng.
- Theo [điều 13](https://spdx.org/licenses/AGPL-3.0-only.html), nếu người dùng tương tác qua mạng với bản bạn đã sửa đổi, bạn phải cho họ thấy rõ cách tải miễn phí mã nguồn tương ứng của phiên bản đó.

Giấy phép mã nguồn không tự động cấp quyền sử dụng ảnh, dữ liệu, trọng số mô hình hoặc nhãn hiệu của bên thứ ba.
