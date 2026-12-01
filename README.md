# AI Foundation — Buổi 1



Project thực hành tạo môi trường Python, chạy script và notebook.

Bài toán mẫu: tính điểm trung bình bằng NumPy.



## Yêu cầu



Python 3.11.



## Cài đặt



Mở PowerShell tại thư mục project:



```powershell

python -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt

```



## Chạy script



```powershell

python main.py

```



Với danh sách \[8, 4, 6, 10], điểm trung bình là 7.0.



## Chạy notebook



```powershell

python -m ipykernel install --user --name ai-foundation --display-name "Python (ai-foundation)"

jupyter notebook

```



Mở week01\_day01.ipynb và chọn kernel Python (ai-foundation).



## Các file chính



- main.py: chương trình tính điểm trung bình.

- week01_day01.ipynb: notebook thực hành và ghi chú.

- requirements.txt: thư viện cùng phiên bản.

- .gitignore: các mục Git cần bỏ qua.

## Buổi 2 — Xử lý record

Chương trình tạo 100 record mẫu, làm sạch text, loại record
không hợp lệ, loại trùng ID, thống kê và xuất JSON.

### Chạy chương trình

```powershell
.\.venv\Scripts\python.exe day02_records.py
```

Kết quả: 96 record hợp lệ, mỗi category có 32 record.
Báo cáo được lưu tại day02_report.json.

### Chạy kiểm thử

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_records.py -v
```

Có 5 test: đầu vào rỗng, thiếu category, category không hợp lệ,
giữ record đầu khi trùng ID và giữ nguyên dữ liệu gốc.
## Buổi 3 — Hàm, module và CLI

- text_utils.py: chuẩn hóa văn bản và làm sạch danh sách tên.
- io_utils.py: đọc và ghi báo cáo JSON.
- day03_main.py: nhận đường dẫn từ dòng lệnh, xử lý lỗi và điều phối chương trình.

Chạy:
`python day03_main.py --input day02_report.json --output day03_report.json`

Xem hướng dẫn:
`python day03_main.py --help`

Chạy toàn bộ test:
`python -m pytest tests -v`

## Buổi 4 — OOP, pathlib và logging

- models.py: các dataclass Document, Query và SearchResult.
- day04_oop.py: sử dụng object và composition.
- day04_paths.py: tạo thư mục, ghi và đọc văn bản UTF-8.
- day04_logging.py: ghi log INFO, WARNING, ERROR và xử lý file không tồn tại.
- tests/test_models.py: kiểm tra đếm từ, nội dung rỗng và composition.

Chạy ví dụ:
`python day04_oop.py`
`python day04_paths.py`
`python day04_logging.py`

Dòng ERROR khi đọc missing.txt là tình huống thử nghiệm có chủ ý.

## Buổi 5 — Đọc và chuẩn hóa dữ liệu

- day05_json.py: đọc JSON dạng danh sách.
- day05_csv.py: đọc CSV và chuyển ID thành số nguyên.
- day05_ingest.py: đọc JSONL, bỏ dòng trắng và cảnh báo dữ liệu lỗi.
- ingest_utils.py: chuẩn hóa record, giữ text gốc và nguồn file.
- text_utils.py: chuẩn hóa Unicode NFC và khoảng trắng.
- tests/test_ingest.py: kiểm tra Unicode, dữ liệu gốc và metadata.

Chạy:
`python day05_json.py`
`python day05_csv.py`
`python day05_ingest.py`

Đầu ra nằm trong outputs/day05:
- from_json.json: 2 record.
- from_csv.json: 2 record.
- from_jsonl.json: 3 record.

Dữ liệu mẫu có lỗi được tạo có chủ ý để kiểm tra cảnh báo và bỏ qua.
## Buổi 6 — Kiểm thử và Git workflow

- Dùng parametrization để kiểm tra nhiều bộ dữ liệu.
- Dùng fixture và tmp_path để chuẩn bị dữ liệu, thư mục tạm.
- Dùng pytest.raises để kiểm tra lỗi dự kiến.
- Đã tạo commit trên week01_tests và merge về master.

### Kiểm tra cài đặt trong môi trường mới

```powershell
python -m venv .venv-check
.\.venv-check\Scripts\python.exe -m pip install -r requirements.txt
.\.venv-check\Scripts\python.exe -m pytest tests -v
.\.venv-check\Scripts\python.exe main.py
```

Đã xác nhận trên Windows với Python 3.11.9:
- 19 test pass.
- main.py chạy được, điểm trung bình là 7.0.

## Buổi 7 — Mảng NumPy

Notebook: `notebooks/week02_day01.ipynb`.

- Mảng 1D, 2D, 3D và các thuộc tính ndim, shape, size, dtype.
- Lấy phần tử và slicing theo hàng, cột.
- Reshape giữ nguyên số phần tử; chuyển vị mảng 2D hoán đổi hàng và cột.
- Tính tổng và trung bình theo axis; axis là chiều được cộng gộp.
- Slicing cơ bản tạo view chia sẻ dữ liệu; copy tạo bản sao dữ liệu số độc lập.
- Bài tổng hợp: tính điểm trung bình từng sinh viên và sao chép hai cột đầu.

### Mở notebook

```powershell
.\.venv\Scripts\Activate.ps1
jupyter notebook
```

Mở `notebooks/week02_day01.ipynb`, chọn kernel của môi trường ai-foundation.
Để kiểm tra chạy lại: khởi động lại kernel, chạy tất cả các ô rồi lưu notebook.

Đã xác nhận notebook chạy từ đầu không lỗi trong môi trường `.venv`.
Bài tổng hợp có shape (3, 4), 12 phần tử, trung bình từng sinh viên [8.0, 7.0, 7.5].
Sửa bản sao hai cột đầu vẫn giữ điểm gốc grades[0, 0] bằng 8.0.

## Buổi 8 — Vectorization, broadcasting và xử lý ma trận

Notebook: `notebooks/week02_day02_numpy_vectorization.ipynb`.

- Viết phép tính trên cả mảng, lọc phần tử và hàng bằng boolean mask.
- Broadcasting so sánh shape từ phải sang trái; mỗi cặp kích thước phải bằng nhau hoặc có một bên bằng 1.
- Phân biệt nhân từng phần tử bằng `*` và nhân ma trận/vector bằng `@`.
- Chuẩn hóa từng feature theo cột, dùng axis=0; cột không đổi được đưa về 0 bằng mẫu số an toàn.
- Dữ liệu giả lập có 1.000 mẫu, 10 features, dtype float64, seed 42; cột cuối cố định bằng 5.0.
- Cosine similarity dùng tích vô hướng chia cho tích độ dài; hàm kiểm tra vector 1D cùng shape và từ chối vector 0.
- Pairwise distance nhận A shape (n, d) và B shape (m, d), trả về D shape (n, m).

### Hiểu shape trong pairwise distance

- A được reshape thành (n, 1, d), B thành (1, m, d).
- Phép trừ tạo diff shape (n, m, d): mỗi cặp mẫu giữ một vector chênh lệch features.
- Tính norm theo axis=2 gộp features thành khoảng cách, cho D shape (n, m).
- diff[i, j] là vector chênh lệch; D[i, j] là một số khoảng cách.

### Đối chiếu và benchmark

- Chuẩn hóa vectorized khớp bản dùng vòng lặp theo kiểm tra np.allclose.
- Hai bản đều tính trung bình và độ lệch chuẩn bằng NumPy; bản loop lặp theo từng phần tử ở bước biến đổi.
- timeit.repeat đo 5 đợt, mỗi đợt 10 lần gọi; lấy đợt nhanh nhất, chia cho 10 rồi đổi sang ms/lần.
- Dữ liệu được tạo trước khi đo; các lệnh in kết quả nằm ngoài phần đo.
- Thời gian và tỉ số cụ thể được lưu trong đầu ra ô benchmark, phụ thuộc lần chạy và môi trường đo.
- Pairwise distance được kiểm tra với bảng khoảng cách tính tay và bản vòng lặp trên hai nhóm 5 và 4 mẫu, mỗi mẫu có 10 features.

Đã chạy toàn bộ các ô Python theo thứ tự trong một tiến trình mới với Python 3.11.9 và NumPy 2.4.6, không lỗi.
Để kiểm tra trong Jupyter: khởi động lại kernel, chạy tất cả các ô rồi lưu notebook.
