\# AI Foundation — Buổi 1



Project thực hành tạo môi trường Python, chạy script và notebook.

Bài toán mẫu: tính điểm trung bình bằng NumPy.



\## Yêu cầu



Python 3.11.



\## Cài đặt



Mở PowerShell tại thư mục project:



```powershell

python -m venv .venv

.\\.venv\\Scripts\\Activate.ps1

python -m pip install -r requirements.txt

```



\## Chạy script



```powershell

python main.py

```



Với danh sách \[8, 4, 6, 10], điểm trung bình là 7.0.



\## Chạy notebook



```powershell

python -m ipykernel install --user --name ai-foundation --display-name "Python (ai-foundation)"

jupyter notebook

```



Mở week01\_day01.ipynb và chọn kernel Python (ai-foundation).



\## Các file chính



\- main.py: chương trình tính điểm trung bình.

\- week01\_day01.ipynb: notebook thực hành và ghi chú.

\- requirements.txt: thư viện cùng phiên bản.

\- .gitignore: các mục Git cần bỏ qua.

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