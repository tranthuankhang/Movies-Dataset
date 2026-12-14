# Nhật ký sử dụng LLM

Nhóm sử dụng **OpenAI Codex** cho tất cả các mục trong nhật ký này. Các script và notebook có cả đoạn do nhóm tự viết và đoạn được phát triển từ gợi ý của AI. Nhóm dùng AI để tìm hiểu phương pháp, so sánh cách triển khai và kiểm tra kết quả. Nhật ký cũng ghi rõ những lần AI trực tiếp sửa mã, chạy thử hoặc soạn bản tham khảo theo yêu cầu của nhóm.

Cột **Người phụ trách** ghi thành viên phụ trách nội dung theo phân công của nhóm. Với các mục liên quan đến nhiều câu hỏi, nhóm ghi tên người phụ trách phần chính. Một số ngưỡng lọc, bảng và biểu đồ trong giai đoạn thử nghiệm có thể khác phiên bản cuối.

## Thiết lập dự án

| Ngày | Người phụ trách | Yêu cầu | Phần hỗ trợ của AI và cách nhóm sử dụng |
| --- | --- | --- | --- |
| 05/11/2026 | Trần Thuận Khang | Kiểm tra cách Git bỏ qua CSV gốc và cập nhật đường dẫn tải | Kiểm tra quy tắc trong `.gitignore`, đo số dòng, số cột và dung lượng CSV, rồi cập nhật README và đẩy thay đổi lên GitHub. |
| 05/11/2026 | Trần Thuận Khang | Giải thích yêu cầu về câu hỏi, tiêu chí D1–D6 và phần học máy | Giải thích cách áp dụng các tiêu chí cho nhóm hai người để nhóm cân nhắc khi chọn câu hỏi. |
| 05/11/2026 | Trần Thuận Khang | Chuẩn bị cấu trúc thư mục | Tạo khung dự án, chuyển CSV vào `data/raw/` và viết hướng dẫn chạy. Nhóm yêu cầu bỏ notebook mẫu và trang bìa slide ban đầu. |
| 05/11/2026 | Trần Thuận Khang | Chọn và ghim phiên bản thư viện | Bổ sung các gói cho xử lý dữ liệu, thống kê, học máy và Jupyter, kiểm tra khả năng cài đặt và tạo tệp khóa cho Windows 64-bit. |
| 05/11/2026 | Trần Thuận Khang | Điều chỉnh môi trường cho hai thành viên dùng Ubuntu | Theo lựa chọn của nhóm, AI thay tệp khóa Windows bằng bản Linux x86-64 và bổ sung hướng dẫn tạo môi trường, chọn kernel và tải dữ liệu. |

## Thu thập và khám phá dữ liệu

| Ngày | Người phụ trách | Yêu cầu | Phần hỗ trợ của AI và cách nhóm sử dụng |
| --- | --- | --- | --- |
| 15/11/2026 | Trần Thuận Khang | So sánh các cách chọn mẫu khi khám phá CSV | Tạo notebook ban đầu với mã kiểm tra nguồn, cấu trúc, mã trùng, dữ liệu thiếu và phân phối. Nhóm giữ dữ liệu gốc để kiểm tra, chọn các mã duy nhất khi xét quan hệ và chỉ dùng giá trị tài chính dương. Các ngưỡng lượt chấm được cân nhắc ban đầu là 10, 100 và 1.000. |
| 16/11/2026 | Trần Thuận Khang | Rà soát notebook 01 và phiên bản dữ liệu | Đối chiếu SHA-256 với bản Kaggle v578, chạy notebook trong môi trường `movies-dataset` và bổ sung nhận xét ở mục 2–7 về kết quả khám phá và cách chọn mẫu. |
| 17/11/2026 | Mai Đăng Khánh | Đối chiếu notebook 01 với bốn câu hỏi nhóm đã chọn | Bổ sung bảng sử dụng cột và số dòng qua từng bước lọc. Các kiểm tra tập trung vào thời điểm chia dữ liệu Q2, thời lượng Q3 và độ phủ tài chính Q4. Đơn vị tiền tệ chưa xác minh được ghi riêng. |
| 17/11/2026 | Mai Đăng Khánh | So sánh IQR với z-score và thử biểu đồ tương quan | Bổ sung phép tính trên cùng mẫu của mỗi cột, giải thích ảnh hưởng của phân phối lệch và thử bản đồ nhiệt tương quan Spearman trên tám biến của mẫu tài chính. |
| 19/11/2026 | Trần Thuận Khang | Kiểm tra cách đếm thể loại, đối chiếu mã phim và rút gọn các ô code dài | Sửa cách đếm nhãn, thêm kiểm tra theo cả mã TMDB và IMDb, cập nhật các bảng lượt chấm, thời lượng và dữ liệu thiếu. Bản thử được chạy lại sau khi lọc trạng thái `Released` cho Q1 và Q2. |
| 19/11/2026 | Trần Thuận Khang | Kiểm tra nội dung khám phá theo mục 3.2 | Bổ sung hướng xử lý 29 cột, thử bỏ điểm TMDB bằng 0 ở Q1 và đối chiếu trung vị thời lượng Q3 khi giữ thêm phim thiếu thể loại. |
| 19/11/2026 | Mai Đăng Khánh | Tìm hiểu các giá trị tài chính 0, 1 và 2 | Đối chiếu mô tả Kaggle với tài liệu phát hành và số liệu phòng vé, rồi bổ sung nguồn và bảng đếm. Nhóm dùng các ví dụ để xem xét từng trường hợp trước khi chọn quy tắc lọc. |
| 19/11/2026 | Mai Đăng Khánh | Rút gọn phần ngoại lệ theo phương án của nhóm | Thay ba bảng cực trị bằng các ví dụ đã đối chiếu và ghi lại đề xuất của nhóm về rà soát thủ công khi có dưới 10 trường hợp, kết hợp kiểm tra độ nhạy. |
| 19/11/2026 | Mai Đăng Khánh | Tìm thêm ví dụ về ngân sách và doanh thu bất thường | Đối chiếu bốn phim với Sundance Institute, Box Office Mojo và báo chí. Bảng ở mục 3.4 ghi các trường hợp khớp và khác với nguồn ngoài. |
| 19/11/2026 | Mai Đăng Khánh | Rút gọn nội dung khám phá trong notebook 01 | Giúp sắp xếp lại biểu đồ, bảng chéo và thống kê nhóm. Phần xử lý dữ liệu thiếu được gộp vào phần tiền xử lý. |
| 19/11/2026 | Trần Thuận Khang | Thử phạm vi ngày phát hành rộng hơn cho Q1 và Q2 | Theo yêu cầu của nhóm, AI thử giữ phim thiếu ngày hoặc phát hành đến hết 2026 và đếm riêng phim thiếu năm khi chia tập Q2. Đây là phương án thử nghiệm. |
| 19/11/2026 | Trần Thuận Khang | Cập nhật quy tắc chọn mẫu sau khi thử các mốc thời gian | Nhóm chọn phim `Released` có ngày đọc được và năm phát hành đến hết 2025 cho Q1 và Q2. AI cập nhật bảng lọc, tài liệu câu hỏi và kiểm tra số dòng. |
| 19/11/2026 | Mai Đăng Khánh | Rà chú thích biểu đồ ở mục 6 | Đối chiếu hình với bảng kết quả, bổ sung nhận xét mô tả theo từng mẫu và lược các câu dẫn trùng lặp. |
| 19/11/2026 | Trần Thuận Khang | Trình bày cách xử lý cột và khảo sát đầu vào Q2 | Bổ sung bảng xử lý cột và thử biểu đồ điểm IMDb theo thể loại, ngôn ngữ và năm phát hành trên mẫu trước 2020. |
| 19/11/2026 | Trần Thuận Khang | Kiểm tra khoảng năm của tập test Q2 | Lập bảng theo năm từ 2020 đến 2025, kiểm tra vì sao năm 2025 không còn phim đủ điều kiện và tách các biểu đồ theo năm để dễ đọc. |

## Phân tích và học máy

| Ngày | Người phụ trách | Yêu cầu | Phần hỗ trợ của AI và cách nhóm sử dụng |
| --- | --- | --- | --- |
| 21/11/2026 | Trần Thuận Khang | Minh họa cách trình bày Q1 theo mục 3.4 | Tạo khung Q1, dùng lại quy tắc chọn mẫu của notebook 01 và minh họa cách tính chênh lệch bằng bốn phim giả định. |
| 21/11/2026 | Trần Thuận Khang | Xem một bản triển khai Q1 trên CSV thật | Theo yêu cầu của Khang, AI viết bản tham khảo gồm mã tính toán, hai biểu đồ, phần diễn giải và bảng đối chiếu với yêu cầu của đề. |
| 21/11/2026 | Trần Thuận Khang | Làm rõ cách đọc các chỉ số của Q1 | Rà soát bản tham khảo và giải thích sự khác nhau giữa tỷ lệ phim, chênh lệch có dấu và khoảng cách tuyệt đối, cách lấy mẫu bootstrap và giới hạn khi thay ngưỡng lượt chấm. |
| 22/11/2026 | Trần Thuận Khang | Đối chiếu kết quả theo 19 thể loại | Bổ sung diễn giải dựa trên bảng đã tính, trong đó có hai trường hợp tỷ lệ phim và chênh lệch trung bình nghiêng về hai phía khác nhau là Comedy và Mystery. |
| 24/11/2026 | Mai Đăng Khánh | Rà cách trình bày Q3 và Q4 | Bổ sung bảng chênh lệch thời lượng, bảng thể loại dẫn đầu theo ngân sách và phép đếm nhóm giữ nguyên thứ hạng. AI chạy lại trên CSV gốc để Khánh có kết quả đối chiếu. |
| 30/11/2026 | Trần Thuận Khang | Xuất bốn tập dữ liệu sau khi lọc mẫu | Thêm bước xuất CSV trong notebook 01. Mẫu Q3 giữ cả phim thiếu thể loại để kiểm tra độ nhạy. Với Q2, các bước cần học từ dữ liệu được đặt trong Pipeline sau khi chia tập. |
| 30/11/2026 | Trần Thuận Khang | Chia Q2 theo năm phát hành | Bổ sung bước xuất ba tập train, validation và test, rồi đối chiếu cách chia với yêu cầu của câu hỏi học máy. |
| 30/11/2026 | Trần Thuận Khang | Xem cách tổ chức notebook học máy và các CSV của Q2 | Viết notebook tham khảo so sánh mô hình trung vị, Ridge và Random Forest, có kiểm định theo năm, bảng sai số và biểu đồ. AI cũng kiểm tra ba tập con với tập đầy đủ. |
| 04/12/2026 | Trần Thuận Khang | Đối chiếu nhận xét của Khang về mức điểm quanh 6 | Khang nêu nhận xét ban đầu. AI kiểm tra trung vị trên train và test, sau đó soạn bản nháp kết luận ở mục 8 dựa trên nhận xét này và các bảng đánh giá. |
| 04/12/2026 | Trần Thuận Khang | Phân biệt phim bị loại với phim được giữ lại và xử lý | Thêm bảng đếm theo tập, bảng trung vị điểm thật và dự đoán theo thể loại, thời lượng, rồi chạy lại notebook và chỉnh phần kết luận theo yêu cầu của Khang. |
| 04/12/2026 | Trần Thuận Khang | Kiểm tra cách xử lý thời lượng và lựa chọn giữ phim thiếu thể loại | Gộp các trường hợp thời lượng trống, không đọc được hoặc âm và chạy thử hai cách huấn luyện Random Forest. Hai mô hình được so trên cùng các phim validation có nhãn. Sai số của nhóm thiếu nhãn được kiểm tra riêng. |

## Rà soát mã và khả năng tái lập

| Ngày | Người phụ trách | Yêu cầu | Phần hỗ trợ của AI và cách nhóm sử dụng |
| --- | --- | --- | --- |
| 13/12/2026 | Trần Thuận Khang | Thay bảng đếm nhập tay trong notebook 02 | Khang chọn cách đọc trực tiếp CSV gốc. AI dùng lại `prepare_question_datasets()` để lấy mẫu và bảng đếm cho Q1, Q3, Q4, rồi chạy thử khi không có các CSV đã xử lý. |
| 14/12/2026 | Trần Thuận Khang | Đơn giản hóa cách tính bảng Q1 và kiểm tra điều kiện bằng điểm | Khang chọn cách viết tường minh từng bước tổng hợp theo thể loại và lọc theo lượt chấm. AI áp dụng vào notebook 02, giải thích cách so sánh điểm gốc và cách làm tròn khi hiển thị. |
| 14/12/2026 | Trần Thuận Khang | Tách các đoạn mã khó đọc và thêm chú thích tiếng Việt trong notebook 03 | Đề xuất cách chia ô, sửa mã theo yêu cầu và chạy lại notebook. Đối chiếu 12 bảng và 3 biểu đồ với bản trước. |
| 14/12/2026 | Trần Thuận Khang | Kiểm tra khả năng tái lập và cấu trúc bài nộp | Đối chiếu CSV từ Drive với Kaggle v578, chạy lại ba notebook, kiểm tra bảng và biểu đồ, cập nhật hướng dẫn README và bổ sung liên kết đến các notebook công khai liên quan. |
| 14/12/2026 | Trần Thuận Khang | Kiểm tra cách so sánh sai số của các nhóm phim ở Q2 | Sau khi xem kết quả đối chiếu, Khang chọn bỏ các so sánh giữa MAE từng nhóm với baseline toàn tập. AI chỉnh năm vị trí trong phần nhận xét và thêm lệnh đếm số dòng trước và sau khi tách nhãn thể loại. |
| 14/12/2026 | Trần Thuận Khang | Kiểm tra hai chỉnh sửa của Khánh về phim Enea và bảng ngôn ngữ Q3 | Khánh sửa ghi chú về Enea và chuyển bảng Q3 từ 8 lên 9 ngôn ngữ phổ biến nhất. AI kiểm tra điều kiện lọc Q4 và đối chiếu bảng Q3 với slide 28B. |
| 14/12/2026 | Trần Thuận Khang | Cho notebook 03 chạy khi thiếu tập dữ liệu Q2 và thu gọn các ô code | Khang chọn cách dùng lại ba CSV nếu đã có đủ. AI thêm kiểm tra file, gọi hàm xuất dữ liệu có sẵn khi thiếu file và thu gọn các ô code của cả ba notebook. |
