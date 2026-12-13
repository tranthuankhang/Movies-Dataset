# TMDB + IMDb Movies Dataset

Dự án cuối kỳ môn **Lập trình cho khoa học dữ liệu**, sử dụng dữ liệu phim kết hợp từ TMDB và IMDb để khám phá mối liên hệ giữa ngân sách, doanh thu, đặc điểm phim và đánh giá của khán giả.

## 1. Giới thiệu dataset

Nhóm sử dụng **TMDB + IMDB Merged Movies Dataset**, được tài khoản **ggtejas** công bố trên [Kaggle](https://www.kaggle.com/datasets/ggtejas/tmdb-imdb-merged-movies-dataset/data).

Theo mô tả của người đăng, bộ dữ liệu kết hợp metadata TMDB từ [dataset của asaniczka](https://www.kaggle.com/datasets/asaniczka/tmdb-movies-dataset-2023-930k-movies) với [IMDb Non-Commercial Datasets](https://developer.imdb.com/non-commercial-datasets/). File kết hợp bổ sung thông tin đạo diễn, biên kịch, diễn viên và đánh giá IMDb bên cạnh các thuộc tính TMDB.

| Đặc điểm | Nội dung |
| --- | --- |
| File sử dụng | `data/raw/TMDB  IMDB Movies Dataset.csv` (hai dấu cách giữa TMDB và IMDB) |
| Quy mô bản CSV đang sử dụng | **443.656 bản ghi, 29 cột**, không tính dòng tiêu đề, trước khi làm sạch |
| Dung lượng | **282.010.663 byte**, khoảng **282,0 MB** (1 MB = 1.000.000 byte) |
| Ngày tải bản dữ liệu đang sử dụng | **05/11/2026** |
| Ý nghĩa mỗi dòng | Một bản ghi thông tin phim sau khi kết hợp hai nguồn; cần kiểm tra tính duy nhất của mã phim khi khám phá dữ liệu |
| Định dạng | CSV |
| Giấy phép công bố trên Kaggle | **CC BY-NC-SA 4.0** |

Số bản ghi, cột và dung lượng được kiểm tra trực tiếp trên bản CSV của nhóm ngày **05/11/2026**. Ngày tải thể hiện thời điểm nhóm lấy bản dữ liệu, không phải ngày cập nhật của toàn bộ dữ liệu trên TMDB/IMDb. Quy mô này đáp ứng điều kiện **tối thiểu khoảng 3.000 dòng và 10 cột** trong đề. Số bản ghi sử dụng cho từng câu hỏi sẽ được báo cáo riêng sau tiền xử lý.

## 2. Tải dữ liệu

**CSV có dung lượng lớn hơn 100 MB nên không được lưu trực tiếp trong repository này.** Nhóm cung cấp file qua Google Drive. Để chạy các notebook đọc dữ liệu gốc, tải CSV riêng sau khi clone repo.

- **[Tải CSV từ Google Drive](https://drive.google.com/file/d/1g1Wy1l1x1INs0JDn8SZuHJy1GsFj5O8D/view?usp=sharing)** — bản dữ liệu nhóm tải ngày **05/11/2026** để thực hiện đồ án.
- **[Trang nguồn trên Kaggle](https://www.kaggle.com/datasets/ggtejas/tmdb-imdb-merged-movies-dataset/data)** — mô tả dataset, nguồn gốc và giấy phép.

Tải file về, đặt trong `data/raw/` và giữ tên `TMDB  IMDB Movies Dataset.csv`. Nếu tên file tải về khác, đổi tên cho khớp hoặc sửa đường dẫn khi đọc dữ liệu. Git bỏ qua CSV gốc trong `data/raw/`. Bảy CSV đã xử lý trong `data/processed/` được lưu cùng repository. Sau khi clone, có thể chạy trực tiếp notebook 03 với các tập Q2 này.

Ví dụ khi chạy từ thư mục gốc repository:

```python
import pandas as pd

movies = pd.read_csv("data/raw/TMDB  IMDB Movies Dataset.csv", low_memory=False)
print(movies.shape)
movies.head()
```

Với máy có bộ nhớ hạn chế, có thể đọc các cột cần dùng bằng `usecols` hoặc đọc theo từng phần bằng `chunksize`. Chỉ cần tải file kết hợp ở trên để thực hiện đồ án.

## 3. Giấy phép và mục đích sử dụng

Kaggle công bố bộ dữ liệu dưới giấy phép **[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/)**. Theo giấy phép công bố, dữ liệu có thể được sử dụng, chia sẻ và xử lý cho **mục đích học tập, nghiên cứu phi thương mại**, với các điều kiện:

- **Ghi công:** dẫn nguồn dataset, người công bố, giấy phép và nêu rõ các thay đổi nếu có.
- **Phi thương mại:** không sử dụng cho mục đích thương mại.
- **Chia sẻ tương tự:** nếu phân phối bản dữ liệu đã chỉnh sửa, áp dụng cùng giấy phép hoặc giấy phép tương thích theo điều khoản CC.

Nguồn trích dẫn: **ggtejas, TMDB + IMDB Merged Movies Dataset, Kaggle**; dữ liệu TMDB do **asaniczka** cung cấp trên Kaggle và dữ liệu IMDb từ **IMDb Non-Commercial Datasets**. Nhóm sử dụng file tải về làm dữ liệu đầu vào; các thay đổi khi làm sạch sẽ được mô tả trong notebook.

Do dữ liệu được kết hợp từ nhiều nguồn, cần đồng thời lưu ý [điều kiện sử dụng dữ liệu IMDb](https://developer.imdb.com/non-commercial-datasets/) và [TMDB](https://developer.themoviedb.org/docs/faq). Nhãn giấy phép của bản tổng hợp không thay thế các điều kiện của nguồn gốc. Đồ án sử dụng dữ liệu cho phân tích học thuật phi thương mại và ghi rõ nguồn.

## 4. Các thuộc tính chính

| Cột | Ý nghĩa |
| --- | --- |
| `id`, `tconst` | Mã định danh TMDB và IMDb |
| `title`, `original_title` | Tên phim và tên gốc |
| `budget`, `revenue` | Ngân sách sản xuất và doanh thu được ghi nhận |
| `vote_average`, `vote_count` | Điểm trung bình và số lượt đánh giá trên TMDB |
| `averageRating`, `numVotes` | Điểm đánh giá và số lượt đánh giá trên IMDb |
| `release_date`, `runtime`, `status` | Ngày phát hành, thời lượng và trạng thái phim |
| `genres`, `keywords` | Thể loại và từ khóa |
| `directors`, `writers`, `cast` | Đạo diễn, biên kịch và diễn viên |
| `production_companies`, `production_countries` | Công ty và quốc gia sản xuất |
| `original_language`, `spoken_languages` | Ngôn ngữ gốc và các ngôn ngữ sử dụng |
| `overview`, `tagline` | Tóm tắt và câu giới thiệu phim |
| `popularity`, `adult` | Chỉ số phổ biến TMDB và cờ nội dung người lớn |
| `homepage`, `poster_path`, `backdrop_path` | Trang chủ và đường dẫn hình ảnh |

## 5. Lý do lựa chọn và sự phù hợp với đồ án

Chủ đề phim ảnh gần gũi và có nhiều câu hỏi thực tế để khám phá. Bộ dữ liệu có đủ quy mô yêu cầu, nhiều loại thuộc tính và đánh giá từ hai nền tảng, giúp nhóm nghiên cứu cả doanh thu lẫn sự đón nhận của khán giả. Các thông tin về thể loại, thời gian phát hành và người tham gia sản xuất còn hỗ trợ phân tích theo nhóm.

Đối chiếu với [đề Final Project](doc/CSC17104_2026_Final_Project.pdf) và điều kiện quy mô của môn học:

| Yêu cầu | Cách triển khai với dataset |
| --- | --- |
| Dữ liệu công khai, nêu nguồn, cách thu thập và giấy phép | Dẫn trang Kaggle, mô tả việc kết hợp TMDB/IMDb và trình bày điều kiện sử dụng |
| Tối thiểu khoảng 3.000 dòng, 10 cột | Bản CSV đang sử dụng có 443.656 bản ghi và 29 cột trước tiền xử lý |
| Khám phá cấu trúc, kiểu dữ liệu, phân phối, giá trị thiếu và trùng | Kiểm tra mã phim, chuyển kiểu ngày/số, khảo sát biến tài chính, đánh giá và biến phân loại |
| Đặt câu hỏi có ý nghĩa, cần nhiều bước để trả lời | Kết hợp lọc mẫu, tạo biến, phân nhóm, so sánh và trực quan hóa |
| Tiền xử lý và phân tích bằng mô tả lẫn code | Trình bày lý do chọn cách xử lý và số mẫu còn lại cho từng câu hỏi trong notebook |
| Reflection và references | Tổng kết khó khăn, bài học và tài liệu tham khảo sau khi thực hiện |
| Hợp tác bằng Git/GitHub | Quản lý notebook và tài liệu trên repo; các thành viên làm trên nhánh riêng và hợp nhất theo quy trình của đề |

README giới thiệu dữ liệu và định hướng. Bốn câu hỏi đã được chốt trong [QUESTIONS.md](doc/QUESTIONS.md). [Notebook 01](notebooks/01_collection_exploration.ipynb) khám phá raw và các mẫu phục vụ từng câu hỏi.

## 6. Câu hỏi phân tích và kết quả chính

| Câu hỏi | Phụ trách & hướng thực hiện | Kết quả chính |
| --- | --- | --- |
| Q1. IMDb và TMDB chấm điểm lệch nhau như thế nào? | **Trần Thuận Khang** (Non-ML: D3, D4, D5, D6). So sánh cặp điểm trên 77.674 phim (≥ 10 lượt/bên), xét 19 thể loại, bootstrap 95% và kiểm tra độ bền ở ngưỡng 100 lượt. | IMDb cao hơn ở **55,27%** số phim; hai điểm lệch trung bình **0,53 điểm** (giảm còn **0,37 điểm** ở ngưỡng 100 lượt). IMDb thường cao hơn ở phim tài liệu (−0,269), còn TMDB cao hơn ở phim kinh dị (+0,337). |
| Q2. Nhìn hồ sơ phim, đoán khán giả IMDb chấm mấy điểm? | **Trần Thuận Khang** (ML). Dự đoán `averageRating` từ thể loại, thời lượng, ngôn ngữ gốc và năm phát hành; chia tập theo thời gian (`<2016` / `2016–2019` / `2020–2024`). | Trên 43.911 phim test, **Random Forest** đạt **MAE 0,883 điểm** (giảm **19,7%** so với baseline trung vị 1,099; 66,2% dự đoán lệch ≤ 1 điểm). Thể loại và thời lượng là hai đặc trưng đóng góp nhiều nhất; mô hình kéo các phim điểm cực cao/thấp về giữa. |
| Q3. Phim có ngày càng dài hơn không? | **Mai Đăng Khánh** (Non-ML: D2, D4, D5, D6). Theo dõi thời lượng trung vị 1990–2024 trên 209.322 tác phẩm, kiểm soát theo thể loại và ngôn ngữ, bootstrap 95% và kiểm tra mốc ≥ 60 phút. | Trung vị giảm từ **91 phút** (1990–1999) xuống **86 phút** (2010–2019) rồi lên **88 phút** (2020–2024) — chênh **−3 phút** (95% CI: `[−4; −3]`). **13/19 thể loại** giảm; ngược lại phim tài liệu tăng **+20 phút** (60 → 80 phút) và phim tiếng Nhật tăng **+15,5 phút**. |
| Q4. Cùng mức ngân sách, thể loại phim nào thường có doanh thu cao hơn? | **Mai Đăng Khánh** (Non-ML: D4, D5, D6). So doanh thu trung vị theo 3 mức ngân sách trong 4 giai đoạn trên 8.049 tác phẩm, bootstrap 95% so với *Drama* và thử đổi cách chia/lọc cực trị. | Với ngân sách **cao**, *Adventure* là thể loại duy nhất vào top 3 ở cả 4 giai đoạn (giai đoạn 2010–2019: *Sci-Fi* 286,15 triệu, *Adventure* 268,43 triệu đơn vị CSV). Ở mức **vừa**, *Horror* dẫn đầu từ 2010 trở đi. Lưu ý: mẫu chỉ chiếm 1,81% CSV và 72,68% là phim tiếng Anh. |

Động cơ, phạm vi dữ liệu, tiêu chí D và giới hạn của từng câu được ghi chi tiết trong [QUESTIONS.md](doc/QUESTIONS.md). Nhóm có **3 câu non-ML và 1 câu ML**, mỗi người phụ trách **2 câu**. Các câu non-ML phủ **5/6 tiêu chí chiều sâu (D2–D6)**, mỗi câu đáp ứng ít nhất 3 tiêu chí.

### Các notebook công khai liên quan và điểm khác biệt của nhóm

Trên [tab Code của dataset trên Kaggle](https://www.kaggle.com/datasets/ggtejas/tmdb-imdb-merged-movies-dataset/code) (và tập TMDB nguồn của `asaniczka`), các notebook cộng đồng chủ yếu tập trung vào hai hướng:

- **Khám phá dữ liệu tổng quan (EDA cơ bản):** thống kê mô tả top phim điểm cao/doanh thu cao, biểu đồ phân phối đơn lẻ theo năm hoặc thể loại.
- **Hệ gợi ý phim (Content-based Recommendation System):** dùng `overview`, `genres`, `cast`, `directors` kết hợp TF-IDF và độ tương đồng cosine để gợi ý phim tương tự.

**Điểm khác biệt của nhóm:** nhóm không tái sử dụng mã hay câu hỏi của các notebook trên, mà tập trung kiểm tra chất lượng ghép nối hai nguồn (`id`/`tconst` trùng, giá trị 0/1/2), đặt câu hỏi đối chiếu trực tiếp hai nền tảng IMDb–TMDB có kiểm soát thể loại, bootstrap 95% và kiểm tra độ bền theo ngưỡng lượt chấm; xây dựng bài toán ML dự đoán điểm IMDb chia theo thời gian nghiêm ngặt để tránh rò rỉ dữ liệu; và phân tích thời lượng, doanh thu có kiểm soát giai đoạn và phân tầng ngân sách.

### Các điểm cần kiểm tra trước phân tích

- Kiểm tra trùng toàn bộ bản ghi và trùng `id`/`tconst`, đặc biệt do dữ liệu được kết hợp từ hai nguồn.
- Kiểm tra giá trị thiếu, kiểu dữ liệu và giá trị bất thường. Không mặc định ngân sách hoặc doanh thu bằng 0 là giá trị thực.
- Xử lý các cột chứa nhiều giá trị theo định dạng thực tế; tránh đếm lặp phim/doanh thu khi tách thể loại.
- Xét điểm đánh giá cùng số lượt chấm của từng nền tảng; không trộn lẫn các cặp cột TMDB và IMDb.
- Với phân tích tài chính, báo cáo số mẫu hợp lệ, phạm vi kết luận và ảnh hưởng của thời gian/lạm phát. Tỷ lệ doanh thu/ngân sách chưa phản ánh lợi nhuận thực vì thiếu các chi phí và khoản phân chia doanh thu khác.

## 7. Tổ chức làm việc

Các thành viên cùng đóng góp trên Git và chịu trách nhiệm nắm vững toàn bộ quy trình để trả lời Q&A.

| Thành viên | MSSV | Câu hỏi phụ trách | Công việc chính |
| --- | --- | --- | --- |
| Trần Thuận Khang | 24127054 | Q1, Q2 (ML) | Khám phá dữ liệu, chuẩn hóa module làm sạch `src/data_prep.py`, phân tích so lệch điểm IMDb–TMDB (Q1), xây dựng mô hình dự đoán điểm IMDb (Q2), slides phần Q1–Q2 |
| Mai Đăng Khánh | 24127419 | Q3, Q4 | Khám phá biến thời lượng & tài chính, phân tích xu hướng thời lượng 1990–2024 (Q3), phân tích doanh thu theo thể loại & mức ngân sách (Q4), slides phần Q3–Q4 |

Xem [kế hoạch nhóm](doc/planning/PLAN.md) để theo dõi việc tiếp theo, phân công và bàn giao.

## 8. Cấu trúc repository và cách chạy

```text
MoviesDataset/
├── README.md
├── environment.yml
├── LLM_USAGE.md
├── data/
│   ├── raw/
│   │   └── TMDB  IMDB Movies Dataset.csv  # tải riêng, không commit
│   └── processed/                       # các CSV đã xử lý cho Q1–Q4
├── src/                                 # các hàm Python dùng chung
│   ├── __init__.py
│   └── data_prep.py                     # đọc, làm sạch và xuất các tập Q1–Q4
├── notebooks/
│   ├── 01_collection_exploration.ipynb   # khám phá và xuất các tập dữ liệu
│   ├── 02_analysis.ipynb                 # phân tích Q1, Q3, Q4 (đọc từ data/raw/)
│   └── 03_ml_question.ipynb              # dự đoán điểm IMDb (Q2)
├── slides.pdf                           # bản xuất PDF của slides trình bày
└── doc/
    ├── CSC17104_2026_Final_Project.pdf
    └── planning/
        ├── PLAN.md
        └── data-exploration/
            └── task.md
```

[Notebook 01](notebooks/01_collection_exploration.ipynb) khám phá dữ liệu gốc (31 cell code, 5 hình) và gọi `src/data_prep.py` để làm sạch, xuất 7 tập CSV vào `data/processed/` (`q1`, `q2_full`, `q2_train`, `q2_validation`, `q2_test`, `q3`, `q4`).

[Notebook 02](notebooks/02_analysis.ipynb) chạy độc lập khi có CSV gốc trong `data/raw/`. Ô đầu tiên đọc các cột cần thiết và gọi `prepare_question_datasets()` để tạo các mẫu và bảng đếm số dòng qua từng bước lọc cho Q1, Q3, Q4. Notebook xử lý trong bộ nhớ, không đọc hay ghi đè các CSV trong `data/processed/`.

[Notebook 03](notebooks/03_ml_question.ipynb) đọc các tập Q2 có sẵn trong `data/processed/` và có thể chạy ngay sau khi clone repository. Nếu đổi CSV gốc, chạy notebook 01 để tạo lại các tập Q2 trước khi chạy notebook 03.

Notebook 01 tự tìm thư mục gốc repository, giữ nguyên CSV và lưu bảng/biểu đồ trong file `.ipynb`. Khi đã kích hoạt `movies-dataset`, có thể chạy lại toàn bộ bằng:

```bash
PYTHONNOUSERSITE=1 python -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=300 notebooks/01_collection_exploration.ipynb
```

`PYTHONNOUSERSITE=1` tránh nạp lẫn thư viện Python cài riêng ngoài Conda. Trên PowerShell, đặt `$env:PYTHONNOUSERSITE = '1'` trước rồi chạy lệnh `python -m nbconvert ...` tương tự. Khi mở JupyterLab, có thể dùng `PYTHONNOUSERSITE=1 python -m jupyterlab` và chọn kernel **Python (movies-dataset)**.

### Thiết lập Miniconda trên Ubuntu

Chạy mọi notebook, script Python và ví dụ Python của dự án trong môi trường Conda `movies-dataset` được khai báo ở `environment.yml`. Khi làm việc từ terminal, kích hoạt bằng `conda activate movies-dataset` trước khi chạy Python hoặc mở JupyterLab. Khi tạo hoặc mở notebook trong JupyterLab hay VS Code, chọn kernel **Python (movies-dataset)** trước khi chạy cell.

`environment.yml` ghim phiên bản Python và các thư viện trực tiếp theo nhóm chức năng, có chú thích cho từng package. Bộ thư viện phục vụ dữ liệu bảng, làm sạch, EDA, thống kê, hồi quy/phân loại, cross-validation, Pipeline và diễn giải mô hình. Các mô hình tuyến tính, cây, random forest và gradient boosting đã có trong scikit-learn.

Hai thành viên dùng **Miniconda trên Ubuntu**. Hướng dẫn chính dưới đây dành cho máy Intel/AMD 64-bit (`x86_64`), ví dụ Ubuntu 22.04/24.04. Miniconda có sẵn lệnh `conda`; không cần cài thêm Anaconda hoặc micromamba.

**1. Kiểm tra Miniconda và kiến trúc máy**

```bash
conda --version
uname -m
```

Nếu Bash chưa nhận lệnh `conda`, với Miniconda được cài ở vị trí mặc định:

```bash
source "$HOME/miniconda3/etc/profile.d/conda.sh"
conda init bash
```

Sau đó mở terminal mới. Nếu dùng thư mục cài khác, sửa đường dẫn tương ứng; nếu dùng Zsh, thay `bash` bằng `zsh`. Nếu chưa có Miniconda, xem [hướng dẫn cài trên Linux của Conda](https://docs.conda.io/projects/conda/en/stable/user-guide/install/linux.html).

**2. Mở repository**

Nếu chưa clone:

```bash
git clone https://github.com/tranthuankhang/Movies-Dataset.git MoviesDataset
cd MoviesDataset
```

Nếu đã clone, chỉ cần `cd` vào thư mục đang chứa `README.md` và `environment.yml`. Chạy các lệnh còn lại từ thư mục này.

**3. Tạo môi trường dùng chung — chỉ làm một lần trên mỗi máy**

Từ thư mục gốc repository, tạo môi trường bằng `environment.yml` nếu máy chưa có `movies-dataset`.

```bash
conda env create -f environment.yml
conda activate movies-dataset
```

Nếu đã có môi trường `movies-dataset`, chạy `conda activate movies-dataset` và kiểm tra phiên bản ở bước 5. YAML ghim 24 gói trực tiếp. Conda tự chọn các phụ thuộc gián tiếp và build phù hợp trên từng máy.

**4. Tải dữ liệu và đăng ký kernel**

Tải CSV từ link Google Drive ở mục 2. Đặt tại `data/raw/TMDB  IMDB Movies Dataset.csv` (hai dấu cách giữa TMDB và IMDB). Ví dụ file vừa tải nằm trong `~/Downloads`:

```bash
mkdir -p data/raw data/processed
mv "$HOME/Downloads/TMDB  IMDB Movies Dataset.csv" data/raw/
python -m ipykernel install --user --name movies-dataset --display-name "Python (movies-dataset)"
```

Nếu CSV đã nằm đúng chỗ thì bỏ qua lệnh `mv`; điều chỉnh đường dẫn Downloads nếu máy dùng vị trí tải khác.

**5. Kiểm tra môi trường và mở JupyterLab**

```bash
python --version
python -c "import numpy, pandas, scipy, sklearn, matplotlib, seaborn, statsmodels, pyarrow, imblearn; print('Import OK'); print('pandas:', pandas.__version__); print('scikit-learn:', sklearn.__version__)"
conda list
jupyter lab
```

Python cần là **3.11.13**, pandas **2.2.3** và scikit-learn **1.6.1**. Trong JupyterLab hoặc VS Code, chọn kernel **Python (movies-dataset)**. Ví dụ đọc dữ liệu ở mục 2 giả định thư mục làm việc là gốc repository; nếu chạy từ `notebooks/`, điều chỉnh đường dẫn về `../data/raw/`. Để xem toàn bộ quy trình, chạy theo thứ tự **01 → 02 → 03**. Nếu chỉ phân tích Q1, Q3 và Q4, có thể chạy thẳng **02** sau khi tải CSV gốc.

**6. Những lần làm việc tiếp theo**

Mở terminal tại thư mục repository rồi chạy:

```bash
conda activate movies-dataset
jupyter lab
```

Kết thúc Jupyter bằng `Ctrl+C` trong terminal; thoát môi trường bằng `conda deactivate`.

Khi nhóm thống nhất đổi thư viện, cập nhật phiên bản trong `environment.yml` và dùng `conda env update -n movies-dataset -f environment.yml` để áp dụng trên mỗi máy. Dùng cùng bản CSV, quy tắc chia dữ liệu và giá trị `random_state` để kết quả có thể tái lập. Duy trì nhật ký sử dụng LLM trong `LLM_USAGE.md`.

## 9. Tổng kết và Reflection

### 9.1. Các phát hiện chính (Key findings)

1. **Hai nền tảng IMDb và TMDB lệch trung bình khoảng 0,53 điểm trên cùng một phim (Q1):** Trên 77.674 phim có ít nhất 10 lượt chấm mỗi bên, IMDb cao hơn ở **55,27%** số phim, TMDB cao hơn ở **41,92%** và bằng nhau **2,81%**. Khi nâng ngưỡng lên 100 lượt/bên (18.056 phim), khoảng cách trung bình thu hẹp còn **0,369 điểm**. Hướng lệch phân hóa rõ theo thể loại: IMDb dẫn mạnh ở phim tài liệu (*Documentary*, 70,3% phim, TB −0,269 điểm), còn TMDB dẫn mạnh ở phim kinh dị (*Horror*, 62,7% phim, TB +0,337 điểm).
2. **Hồ sơ phim chỉ đủ để ước lượng sơ bộ điểm IMDb, không thay thế việc tra cứu điểm thực tế (Q2):** Trên 43.911 phim test phát hành 2020–2024, **Random Forest** (dùng thể loại, thời lượng, ngôn ngữ gốc, năm phát hành) đạt **MAE 0,883 điểm**, giảm **19,7%** so với baseline trung vị (1,099 điểm), với **66,2%** dự đoán lệch tối đa 1 điểm. Thể loại (+0,256 MAE khi xáo trộn trên toàn bộ 53.924 phim validation) và thời lượng (+0,129) là hai tín hiệu mạnh nhất, nhưng mô hình kéo các phim điểm cực cao (≥ 8) và cực thấp (< 4) về giữa (lệch trung bình −1,81 và +2,04 điểm).
3. **Thời lượng phim toàn mẫu không dài thêm mà giảm nhẹ từ 91 xuống 88 phút giai đoạn 1990–2024 (Q3):** Trên 209.322 tác phẩm, trung vị giảm từ 91 phút (1990–1999) xuống thấp nhất 86 phút (2010–2019, lúc tỷ lệ tác phẩm < 60 phút cao nhất ở mức 28,0%) rồi nhích lên 88 phút (2020–2024), chênh **−3 phút** (95% CI: `[−4; −3]`). Kết luận giảm vẫn giữ nguyên khi lọc riêng tác phẩm ≥ 60 phút (−2 phút).
4. **Cùng mức ngân sách, thể loại có doanh thu trung vị dẫn đầu phụ thuộc rõ vào phân khúc (Q4):** Trên 8.049 tác phẩm có đủ số liệu tài chính dương (1990–2024), ở nhóm **ngân sách cao**, *Adventure* là thể loại duy nhất giữ vị trí top 3 ở cả bốn giai đoạn (giai đoạn 2010–2019: *Science Fiction* 286,15 triệu, *Adventure* 268,43 triệu đơn vị CSV). Ở nhóm **ngân sách vừa**, *Horror* vươn lên đứng đầu từ năm 2010 trở đi; còn ở **ngân sách thấp**, không có một thể loại dẫn đầu xuyên suốt.

> **Phát hiện bất ngờ nhất:** Trái với cảm nhận phổ biến rằng phim ngày nay ngày càng dài hơn, **13/19 thể loại** trong mẫu 1990–2024 lại có thời lượng trung vị giảm — nhưng riêng **phim tài liệu (*Documentary*)** lại tăng liên tục qua cả bốn giai đoạn, từ **60 phút lên 80 phút (+20 phút)** (và phim tiếng Nhật tăng **+15,5 phút**). Tương tự ở Q1, dù IMDb chấm cao hơn ở quá nửa số phim (55,3%), trung bình toàn mẫu lại nghiêng nhẹ về TMDB (+0,006 điểm) vì mỗi khi TMDB dẫn thì biên độ dẫn lớn hơn (0,636 so với 0,471 điểm).

### 9.2. Giới hạn (Limitations)

- **Về dữ liệu:**
  - Bộ CSV ghép thiếu cột `titleType` của IMDb nên không tách rạch ròi được phim điện ảnh chiếu rạp với phim ngắn, phim tài liệu ngắn hay tác phẩm truyền hình.
  - Dữ liệu tài chính (`budget`, `revenue`) chỉ dương đồng thời ở **1,81%** tổng số dòng (8.049 tác phẩm), trong đó **72,68%** có ngôn ngữ gốc tiếng Anh (`en`), đồng thời chưa xác minh được đồng tiền theo từng dòng, phạm vi thị trường doanh thu và chưa điều chỉnh lạm phát; thiếu chi phí phát hành/chia sẻ phòng vé nên không suy ra lợi nhuận thực.
  - Điểm và số lượt chấm chỉ là ảnh chụp tại một thời điểm (snapshot), không có lịch sử biến động theo thời gian hay thông tin nhóm người chấm.
- **Về phương pháp:**
  - Với dữ liệu đa nhãn (`genres`), một tác phẩm góp mặt ở nhiều nhóm thể loại nên các nhóm có phần phim giao nhau.
  - Ở Q2, mô hình cây (`Random Forest`) không ngoại suy được theo xu hướng của `release_year` ngoài miền huấn luyện (`≤ 2015` trên validation và `≤ 2019` trên test), đồng thời chỉ mới dùng 4 đặc trưng hồ sơ cơ bản.
- **Về phạm vi:** Các kết luận chỉ áp dụng cho tập tác phẩm `Released`, có cặp mã `id` và `tconst` duy nhất trong bản CSV v578; không suy rộng sang toàn bộ lịch sử điện ảnh hay các phim chưa phát hành / có mã trùng.

### 9.3. Hướng phát triển (Future work)

- **Bổ sung dữ liệu:** Ghép thêm bảng `title.basics` từ IMDb Non-Commercial Datasets qua khóa `tconst` để lấy `titleType` (lọc riêng `movie` chiếu rạp), và bổ sung dữ liệu tỷ giá/chỉ số lạm phát (CPI) để quy đổi ngân sách và doanh thu về cùng mặt bằng giá thực.
- **Mở rộng mô hình Q2:** Thử thêm các đặc trưng có sẵn trước khi phát hành như lịch sử điểm của đạo diễn/diễn viên chính (tính strictly theo thời gian để tránh rò rỉ), trích xuất đặc trưng văn bản từ `overview`/`tagline`, và so sánh thêm với `HistGradientBoostingRegressor` hoặc `LightGBM`.
- **Mở rộng câu hỏi:** Phân tích sâu nguyên nhân lệch điểm IMDb–TMDB theo quốc gia sản xuất hoặc năm phát hành, và kiểm tra riêng phân khúc phim tiếng Anh cho Q4 để loại trừ nhiễu quy đổi nội tệ.

### 9.4. Reflection cá nhân (Individual reflection)

#### Trần Thuận Khang (`24127054` — phụ trách Q1, Q2)

> *(Khang đọc lại và chỉnh sửa lại bằng lời văn của mình trước khi nộp bài.)*

- **Khó khăn gặp phải và cách vượt qua:**
  - *Dữ liệu thực tế nhiễu và nặng (~282 MB):* Gặp tình trạng trùng mã `id`/`tconst` (một mã IMDb nối nhiều mã TMDB) và các giá trị `0`, `1`, `2` không rõ nghĩa ở thời lượng, tài chính. Cách xử lý là kiểm tra độ nhất quán theo từng khóa, đối chiếu thủ công một số phim thực tế với nguồn ngoài, rồi tách quy chuẩn làm sạch dùng chung vào `src/data_prep.py` và xuất các tập sạch trong `data/processed/`.
  - *Tránh rò rỉ dữ liệu trong bài toán ML (Q2):* Dễ vô tình đưa các cột hậu phát hành (`vote_average`, `vote_count`, `popularity`, `numVotes`, `revenue`) hoặc tính trung vị thời lượng trước khi chia tập. Đã khắc phục bằng cách chia tập nghiêm ngặt theo năm phát hành, xây dựng `Pipeline`/`ColumnTransformer` để mọi bước học tham số chỉ chạy trên tập huấn luyện của từng fold.
- **Bài học rút ra:** Hiểu rõ hơn tầm quan trọng của việc kiểm tra chất lượng dữ liệu trước khi phân tích, phân biệt giữa so sánh trung bình có dấu vs. khoảng cách tuyệt đối (Q1), cách ước lượng bất định bằng bootstrap theo đúng đơn vị phim, và cách tổ chức môi trường Conda (`environment.yml`) + Git để hai thành viên tái lập cùng kết quả.
- **Cách sử dụng công cụ LLM:** Dùng LLM để giải thích khái niệm thống kê/ML (bootstrap, `ColumnTransformer`, `CountVectorizer` cho đa nhãn, `permutation_importance`), gỡ lỗi môi trường/code và gợi ý cấu trúc trình bày; toàn bộ số liệu được chạy kiểm chứng trực tiếp trong môi trường `movies-dataset` và ghi nhận lại trong [LLM_USAGE.md](LLM_USAGE.md).

#### Mai Đăng Khánh (`24127419` — phụ trách Q3, Q4)

- **Khó khăn gặp phải và cách vượt qua:**
  - *Thời lượng phim (Q3).* Khi thấy thời lượng trung vị giảm 3 phút, em tự hỏi liệu nguyên nhân có phải do tỷ lệ phim ngắn thay đổi giữa các giai đoạn. Vì dữ liệu thiếu cột `titleType`, em thử tính lại trên các tác phẩm dài từ 60 phút trở lên. Mức giảm còn 2 phút. Cách kiểm tra này giúp em thấy xu hướng giảm vẫn còn dù chưa thể tách chính xác phim điện ảnh khỏi các loại tác phẩm khác.
  - *Doanh thu theo thể loại (Q4).* Hai phim cùng thuộc nhóm ngân sách cao vẫn có thể chênh nhau nhiều lần về kinh phí. Em thử chia ngân sách trong từng giai đoạn thành bốn mức thay vì ba rồi so lại thứ hạng doanh thu trung vị. Chỉ 5 trong 8 nhóm có thể đối chiếu giữ nguyên thể loại dẫn đầu.
- **Bài học rút ra:** Điều khiến em nhớ nhất là ở nhóm ngân sách cao nhất giai đoạn 2010–2019, *Adventure* thay *Science Fiction* ở vị trí đầu khi em đổi cách chia nhóm. Từ đó, em học được cách kiểm tra xem kết luận nào còn đúng khi thay đổi điều kiện lọc hoặc cách phân nhóm, đồng thời nêu rõ những điều kiện này khi trình bày kết quả.
- **Cách sử dụng công cụ LLM:** Em dùng OpenAI Codex để rà soát Q3 và Q4, gợi ý cách trình bày chênh lệch thời lượng theo nhóm và hỗ trợ đếm số nhóm giữ nguyên thể loại dẫn đầu. Codex cũng hỗ trợ chạy lại phân tích trên CSV gốc để em có kết quả đối chiếu. Chi tiết được ghi trong [LLM_USAGE.md](LLM_USAGE.md).

## Tài liệu tham khảo

- [ggtejas — TMDB + IMDB Merged Movies Dataset](https://www.kaggle.com/datasets/ggtejas/tmdb-imdb-merged-movies-dataset/data).
- [asaniczka — bộ dữ liệu TMDB nguồn](https://www.kaggle.com/datasets/asaniczka/tmdb-movies-dataset-2023-930k-movies).
- [IMDb Non-Commercial Datasets](https://developer.imdb.com/non-commercial-datasets/).
- [TMDB API FAQ](https://developer.themoviedb.org/docs/faq).
- [Creative Commons CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- [Final Project](doc/CSC17104_2026_Final_Project.pdf) — tài liệu yêu cầu đồ án do giảng viên cung cấp.
