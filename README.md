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

