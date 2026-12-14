# TMDB + IMDb Movies Dataset

Đồ án cuối kỳ môn **Lập trình cho khoa học dữ liệu** của Trần Thuận Khang (24127054) và Mai Đăng Khánh (24127419). Nhóm phân tích chênh lệch điểm TMDB và IMDb, dự đoán điểm IMDb từ hồ sơ phim, khảo sát thời lượng theo thời gian và so sánh doanh thu theo thể loại trong cùng mức ngân sách.

[Tải CSV gốc](https://drive.google.com/file/d/1g1Wy1l1x1INs0JDn8SZuHJy1GsFj5O8D/view?usp=sharing) · [Hướng dẫn chạy](#8-cấu-trúc-repository-và-cách-chạy) · [Slide thuyết trình](slides.pdf) · [Nhật ký sử dụng LLM](LLM_USAGE.md)

## 1. Giới thiệu dataset

Nhóm sử dụng **TMDB + IMDB Merged Movies Dataset**, được **Tejas Garg** (`ggtejas`) công bố trên [Kaggle](https://www.kaggle.com/datasets/ggtejas/tmdb-imdb-merged-movies-dataset/data).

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

## 2. Tải dữ liệu

1. [Tải bản CSV nhóm sử dụng từ Google Drive](https://drive.google.com/file/d/1g1Wy1l1x1INs0JDn8SZuHJy1GsFj5O8D/view?usp=sharing). Bản này trùng khớp với [bản v578 trên Kaggle, ngày 05/11/2026](https://www.kaggle.com/api/v1/datasets/download/ggtejas/tmdb-imdb-merged-movies-dataset?datasetVersionNumber=578). Nếu tải từ Kaggle, giải nén file ZIP để lấy CSV. [Nguồn trên Kaggle](https://www.kaggle.com/datasets/ggtejas/tmdb-imdb-merged-movies-dataset/data) được cập nhật thường xuyên nên phiên bản mới hơn có thể cho kết quả khác.
2. Đặt file tại `data/raw/TMDB  IMDB Movies Dataset.csv`. Tên file có **hai dấu cách** giữa `TMDB` và `IMDB`. Chỉ cần tải một file CSV gốc.
3. Từ thư mục gốc, chạy lệnh sau để kiểm tra đúng bản dữ liệu trên Ubuntu. Kết quả mong đợi là `OK`.

```bash
echo 'f1c78500acd6a953492bdaa2413015b54baa082a213628e8ecd96be4e5dfe5f4  data/raw/TMDB  IMDB Movies Dataset.csv' | sha256sum -c -
```

CSV gốc có 443.656 dòng dữ liệu và 29 cột. `01_collection_exploration.ipynb` tạo lại bảy file CSV trong `data/processed/`. Cách thiết lập môi trường và thứ tự chạy nằm ở [mục 8](#8-cấu-trúc-repository-và-cách-chạy).

## 3. Giấy phép và mục đích sử dụng

Kaggle công bố bộ dữ liệu dưới giấy phép **[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/)**. Theo giấy phép công bố, dữ liệu có thể được sử dụng, chia sẻ và xử lý cho **mục đích học tập, nghiên cứu phi thương mại**, với các điều kiện:

- **Ghi công:** dẫn nguồn dataset, người công bố, giấy phép và nêu rõ các thay đổi nếu có.
- **Phi thương mại:** không sử dụng cho mục đích thương mại.
- **Chia sẻ tương tự:** nếu phân phối bản dữ liệu đã chỉnh sửa, áp dụng cùng giấy phép hoặc giấy phép tương thích theo điều khoản CC.

Nguồn trích dẫn: **ggtejas, TMDB + IMDB Merged Movies Dataset, Kaggle**; dữ liệu TMDB do **asaniczka** cung cấp trên Kaggle và dữ liệu IMDb từ **IMDb Non-Commercial Datasets**. Nhóm sử dụng file tải về làm dữ liệu đầu vào; các bước làm sạch được mô tả trong [01_collection_exploration.ipynb](notebooks/01_collection_exploration.ipynb).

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

[01_collection_exploration.ipynb](notebooks/01_collection_exploration.ipynb) trình bày cách thu thập dữ liệu, các vấn đề về chất lượng và quy tắc chọn mẫu theo từng câu hỏi.

## 6. Câu hỏi phân tích và kết quả chính

| Câu hỏi | Phụ trách & hướng thực hiện | Kết quả chính |
| --- | --- | --- |
| Q1. IMDb và TMDB chấm điểm lệch nhau như thế nào? | **Trần Thuận Khang** (Non-ML: D3, D4, D5, D6). So sánh cặp điểm trên 77.674 phim (≥ 10 lượt/bên), xét 19 thể loại, bootstrap 95% và kiểm tra độ bền ở ngưỡng 100 lượt. | IMDb cao hơn ở **55,27%** số phim; khoảng cách tuyệt đối trung bình giữa hai điểm là **0,53 điểm** (giảm còn **0,37 điểm** ở ngưỡng 100 lượt). IMDb thường cao hơn ở phim tài liệu (−0,269), còn TMDB cao hơn ở phim kinh dị (+0,337). |
| Q2. Nhìn hồ sơ phim, đoán khán giả IMDb chấm mấy điểm? | **Trần Thuận Khang** (ML). Dự đoán `averageRating` từ thể loại, thời lượng, ngôn ngữ gốc và năm phát hành; chia tập theo thời gian (train trước 2016, validation 2016–2019, test 2020–2025). Tập test thực tế có phim đến hết 2024. | Trên 43.911 phim test, **Random Forest** đạt **MAE 0,883 điểm** (giảm **19,7%** so với baseline trung vị 1,099; 66,2% dự đoán lệch ≤ 1 điểm). Thể loại và thời lượng là hai đặc trưng đóng góp nhiều nhất; mô hình kéo các phim điểm cực cao/thấp về giữa. |
| Q3. Phim có ngày càng dài hơn không? | **Mai Đăng Khánh** (Non-ML: D2, D4, D5, D6). Theo dõi thời lượng trung vị 1990–2024 trên 209.322 tác phẩm, kiểm soát theo thể loại và ngôn ngữ, bootstrap 95% và kiểm tra mốc ≥ 60 phút. | Trung vị giảm từ **91 phút** (1990–1999) xuống **86 phút** (2010–2019) rồi lên **88 phút** (2020–2024) — chênh **−3 phút** (95% CI: `[−4; −3]`). **13/19 thể loại** giảm; ngược lại phim tài liệu tăng **+20 phút** (60 → 80 phút) và phim tiếng Nhật tăng **+15,5 phút**. |
| Q4. Cùng mức ngân sách, thể loại phim nào thường có doanh thu cao hơn? | **Mai Đăng Khánh** (Non-ML: D4, D5, D6). So doanh thu trung vị theo 3 mức ngân sách trong 4 giai đoạn trên 8.049 tác phẩm, bootstrap 95% so với *Drama* và thử đổi cách chia/lọc cực trị. | Với ngân sách **cao**, *Adventure* là thể loại duy nhất vào top 3 ở cả 4 giai đoạn (giai đoạn 2010–2019: *Sci-Fi* 286,15 triệu, *Adventure* 268,43 triệu đơn vị CSV). Ở mức **vừa**, *Horror* dẫn đầu từ 2010 trở đi. Lưu ý: mẫu chỉ chiếm 1,81% CSV và 72,68% là phim tiếng Anh. |

Xem phân tích Q1, Q3 và Q4 trong [02_analysis.ipynb](notebooks/02_analysis.ipynb) và mô hình dự đoán cho Q2 trong [03_ml_question.ipynb](notebooks/03_ml_question.ipynb). Nhóm có **3 câu non-ML và 1 câu ML**, mỗi người phụ trách **2 câu**. Các câu non-ML phủ **5/6 tiêu chí chiều sâu (D2–D6)**, mỗi câu đáp ứng ít nhất 3 tiêu chí.

### Các notebook công khai liên quan và điểm khác biệt của nhóm

Các notebook sau sử dụng bộ dữ liệu của `ggtejas`. Nhóm đối chiếu phạm vi câu hỏi và thông tin đầu vào với hai công trình này.

| Notebook công khai | Nội dung | Điểm khác của đồ án |
| --- | --- | --- |
| [Movie-Recommender của Vanshtyagi582](https://github.com/Vanshtyagi582/Movie-Recommender/blob/main/main.ipynb) | Ghép dữ liệu với MovieLens để gợi ý phim cho từng người dùng. | Q1 so sánh hai điểm tổng hợp trên cùng tác phẩm. Q2 dự đoán điểm IMDb của tác phẩm, không cá nhân hóa theo người xem. |
| [Netflix Content Analysis của AhmetEfeAydogdu](https://github.com/AhmetEfeAydogdu/netflix-content-analysis/blob/main/analysis.ipynb) | Phần học máy cũng dự đoán điểm IMDb, có sử dụng điểm, số lượt chấm và mức độ phổ biến trên TMDB. | Q2 chỉ dùng thể loại, thời lượng, ngôn ngữ gốc và năm phát hành. Nhóm kiểm định theo thời gian để đánh giá dự đoán trên phim mới hơn. |

Q3 và Q4 xét riêng sự thay đổi thời lượng trong từng nhóm và thứ hạng doanh thu khi đã phân tầng theo giai đoạn và ngân sách. Xem thêm [danh mục notebook trên Kaggle](https://www.kaggle.com/datasets/ggtejas/tmdb-imdb-merged-movies-dataset/code).

## 7. Tổ chức làm việc

Các thành viên cùng đóng góp trên Git và chịu trách nhiệm nắm vững toàn bộ quy trình để trả lời Q&A.

| Thành viên | MSSV | Câu hỏi phụ trách | Công việc chính |
| --- | --- | --- | --- |
| Trần Thuận Khang | 24127054 | Q1, Q2 (ML) | Khám phá dữ liệu, chuẩn hóa module làm sạch `src/data_prep.py`, phân tích chênh lệch điểm IMDb–TMDB (Q1), xây dựng mô hình dự đoán điểm IMDb (Q2), slides phần Q1–Q2 |
| Mai Đăng Khánh | 24127419 | Q3, Q4 | Khám phá biến thời lượng & tài chính, phân tích xu hướng thời lượng 1990–2024 (Q3), phân tích doanh thu theo thể loại & mức ngân sách (Q4), slides phần Q3–Q4 |

## 8. Cấu trúc repository và cách chạy

```text
MoviesDataset/
├── README.md
├── environment.yml
├── LLM_USAGE.md
├── data/
│   ├── raw/                              # đặt CSV gốc tại đây
│   └── processed/                        # ZIP có sẵn 3 CSV của Q2
├── src/
│   ├── __init__.py
│   └── data_prep.py
├── notebooks/
│   ├── 01_collection_exploration.ipynb
│   ├── 02_analysis.ipynb
│   └── 03_ml_question.ipynb
└── slides.pdf
```

Bản ZIP có sẵn ba tập train, validation và test của Q2 nên có thể chạy riêng `03_ml_question.ipynb` ngay sau khi thiết lập môi trường. Để chạy `01_collection_exploration.ipynb` và `02_analysis.ipynb`, tải [CSV gốc](#2-tải-dữ-liệu) rồi đặt vào `data/raw/`.

### Bước 1. Mở thư mục dự án

Nếu nhận file ZIP, giải nén rồi mở terminal trong thư mục chứa `environment.yml`. Nếu lấy từ GitHub, chạy hai lệnh sau.

```bash
git clone https://github.com/tranthuankhang/Movies-Dataset.git MoviesDataset
cd MoviesDataset
```

### Bước 2. Tạo môi trường Conda

Nhóm dùng [Miniconda trên Ubuntu](https://docs.conda.io/projects/conda/en/stable/user-guide/install/linux.html). File [environment.yml](environment.yml) ghim 24 gói trực tiếp, gồm Python 3.11.13, pandas 2.2.3 và scikit-learn 1.6.1. Chỉ cần tạo môi trường và đăng ký kernel một lần.

```bash
conda env create -f environment.yml
conda activate movies-dataset
python -m ipykernel install --user --name movies-dataset --display-name "Python (movies-dataset)"
```

### Bước 3. Tải CSV và chạy các notebook

[Tải CSV gốc](https://drive.google.com/file/d/1g1Wy1l1x1INs0JDn8SZuHJy1GsFj5O8D/view?usp=sharing), đặt đúng đường dẫn ở [mục 2](#2-tải-dữ-liệu) và chạy `jupyter lab` trong môi trường `movies-dataset`. Mở từng notebook theo thứ tự dưới đây, chọn kernel **Python (movies-dataset)** rồi chọn **Run → Run All Cells**. Đợi mỗi notebook chạy xong trước khi mở notebook tiếp theo.

| Tên file theo thứ tự chạy | Đầu vào | Kết quả |
| --- | --- | --- |
| [01_collection_exploration.ipynb](notebooks/01_collection_exploration.ipynb) | CSV gốc | Khám phá dữ liệu và tạo hoặc ghi đè 7 CSV trong `data/processed/`. Giữ nguyên CSV gốc. |
| [02_analysis.ipynb](notebooks/02_analysis.ipynb) | CSV gốc | Phân tích Q1, Q3 và Q4. Tạo mẫu và bảng đếm trong bộ nhớ bằng [quy trình dùng chung](src/data_prep.py). Có thể chạy độc lập. |
| [03_ml_question.ipynb](notebooks/03_ml_question.ipynb) | Ba CSV `q2_imdb_rating_prediction_train.csv`, `q2_imdb_rating_prediction_validation.csv` và `q2_imdb_rating_prediction_test.csv` trong `data/processed/` | Huấn luyện mô hình cho Q2, kiểm định theo năm và so sánh sai số dự đoán. Nếu thiếu bất kỳ tập nào, `03_ml_question.ipynb` tự tạo lại cả 7 CSV từ CSV gốc. Nếu thay CSV gốc khi đã có đủ ba tập, chạy lại `01_collection_exploration.ipynb` trước để cập nhật dữ liệu. |

Có thể chạy cả ba từ terminal thay cho JupyterLab. Lệnh sau lưu bản chạy mới trong `runs/` và giữ nguyên các file `.ipynb` gốc.

```bash
conda activate movies-dataset
python -m nbconvert --to notebook --execute --ExecutePreprocessor.kernel_name=movies-dataset --ExecutePreprocessor.timeout=1200 --output-dir=runs notebooks/01_collection_exploration.ipynb notebooks/02_analysis.ipynb notebooks/03_ml_question.ipynb
```

Kết quả đối chiếu với bản v578 gồm 77.674 phim ở Q1, 407.278 tác phẩm ở Q2 (309.443 train, 53.924 validation, 43.911 test), 209.322 tác phẩm có thể loại ở Q3 và 8.049 tác phẩm ở Q4.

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
  - Có **10.425 dòng** có cả ngân sách và doanh thu dương. Sau khi áp dụng thêm các điều kiện về mã, trạng thái, năm phát hành và thể loại, mẫu Q4 còn **8.049 tác phẩm (1,81% CSV)**, trong đó **72,68%** có ngôn ngữ gốc tiếng Anh. CSV thiếu thông tin về đồng tiền và phạm vi thị trường của từng phim. Doanh thu chưa điều chỉnh lạm phát và không đủ để suy ra lợi nhuận.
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
