"""Các hàm dùng chung để đọc, làm sạch và xuất tập dữ liệu cho Q1–Q4."""

from pathlib import Path

import pandas as pd

RAW_CSV_RELATIVE_PATH = Path("data/raw/TMDB  IMDB Movies Dataset.csv")
PROCESSED_DIR_RELATIVE_PATH = Path("data/processed")

PERIOD_BINS = [1989, 1999, 2009, 2019, 2024]
PERIOD_LABELS = ["1990–1999", "2000–2009", "2010–2019", "2020–2024"]

QUESTION_COLUMNS = {
    "Q1": [
        "id", "tconst", "status", "release_date", "genres",
        "vote_average", "vote_count", "averageRating", "numVotes",
    ],
    "Q2": [
        "id", "tconst", "status", "release_date", "genres",
        "runtime", "original_language", "averageRating", "numVotes",
    ],
    "Q3": [
        "id", "tconst", "release_date", "status",
        "runtime", "genres", "original_language",
    ],
    "Q4": [
        "id", "tconst", "release_date", "status",
        "budget", "revenue", "genres", "original_language",
    ],
}

PROCESSED_FILES = {
    "q1": "q1_tmdb_imdb_rating_comparison.csv",
    "q2_full": "q2_imdb_rating_prediction_full.csv",
    "q2_train": "q2_imdb_rating_prediction_train.csv",
    "q2_validation": "q2_imdb_rating_prediction_validation.csv",
    "q2_test": "q2_imdb_rating_prediction_test.csv",
    "q3": "q3_movie_runtime_over_time.csv",
    "q4": "q4_movie_revenue_by_genre_and_budget.csv",
}


def find_project_root(start=None):
    """Tìm thư mục gốc repository (thư mục chứa environment.yml)."""
    current = Path(start).resolve() if start is not None else Path.cwd().resolve()
    for folder in [current, *current.parents]:
        if (folder / "environment.yml").is_file():
            return folder
    raise FileNotFoundError("Không tìm thấy thư mục gốc dự án (chứa environment.yml).")


def load_raw_movies(root=None, usecols=None):
    """Đọc CSV gốc với quy ước xử lý giá trị thiếu nhất quán của nhóm."""
    project_root = find_project_root(root)
    raw_path = project_root / RAW_CSV_RELATIVE_PATH
    if not raw_path.is_file():
        raise FileNotFoundError(f"Tải CSV theo README và đặt tại: {raw_path}")
    return pd.read_csv(
        raw_path,
        usecols=usecols,
        low_memory=False,
        keep_default_na=False,
        na_values=["", r"\N"],
    )


def parse_release_year(release_dates):
    """Chuyển chuỗi ngày YYYY-MM-DD sang năm phát hành (NaN nếu không đọc được)."""
    parsed = pd.to_datetime(release_dates, format="%Y-%m-%d", errors="coerce")
    return parsed.dt.year


def assign_period(release_years):
    """Gán giai đoạn phát hành 1990–2024 cho Q3 và Q4."""
    return pd.cut(release_years, bins=PERIOD_BINS, labels=PERIOD_LABELS)


def split_unique_genres(genre_series):
    """Tách chuỗi thể loại theo dấu phẩy, xóa khoảng trắng thừa và loại nhãn lặp trên từng phim."""
    return genre_series.fillna("").str.split(",").map(
        lambda parts: sorted({part.strip() for part in parts if part.strip()})
    )


def build_unique_id_mask(movies):
    """Trả về mask các dòng có đủ id và tconst, mỗi mã chỉ xuất hiện đúng một lần trong CSV gốc."""
    has_id = movies["id"].notna()
    has_tconst = movies["tconst"].notna() & movies["tconst"].astype(str).str.strip().ne("")
    unique_id = ~movies["id"].duplicated(keep=False)
    unique_tconst = ~movies["tconst"].duplicated(keep=False)
    return has_id & has_tconst & unique_id & unique_tconst


def run_selection_steps(df, steps):
    """Áp dụng lần lượt từng điều kiện lọc và trả về (DataFrame sau lọc, bảng đếm số dòng)."""
    keep = pd.Series(True, index=df.index)
    rows = []
    for label, condition in steps:
        before = int(keep.sum())
        keep &= condition
        after = int(keep.sum())
        rows.append([label, before, before - after, after])
    audit = pd.DataFrame(rows, columns=["Điều kiện", "Trước", "Loại ở bước này", "Còn lại"])
    return df.loc[keep].copy(), audit


def prepare_question_datasets(movies):
    """Lọc dữ liệu gốc thành các tập sạch cho Q1–Q4 và trả về kèm bảng đếm số dòng."""
    unique_keys = build_unique_id_mask(movies)
    release_years = parse_release_year(movies["release_date"])
    periods = assign_period(release_years)
    genre_lists = split_unique_genres(movies["genres"])
    has_genre = genre_lists.str.len().gt(0)

    released = movies["status"].eq("Released")
    year_through_2025 = release_years.le(2025)
    year_1990_2024 = release_years.between(1990, 2024)
    valid_imdb = movies["averageRating"].between(1, 10) & movies["numVotes"].gt(0)
    valid_pair = movies["vote_average"].between(0, 10) & valid_imdb & movies["vote_count"].gt(0)

    question_steps = {
        "Q1": [
            ("Có đủ hai mã, mỗi mã xuất hiện một lần trong CSV", unique_keys),
            ("Trạng thái Released", released),
            ("Có ngày phát hành đọc được và năm ≤ 2025", year_through_2025),
            ("Hai điểm trong thang và có lượt chấm ở cả hai bên", valid_pair),
            ("Ít nhất 10 lượt ở mỗi nền tảng", movies["vote_count"].ge(10) & movies["numVotes"].ge(10)),
        ],
        "Q2": [
            ("Có đủ hai mã, mỗi mã xuất hiện một lần trong CSV", unique_keys),
            ("Trạng thái Released", released),
            ("Có ngày phát hành đọc được và năm ≤ 2025", year_through_2025),
            ("Có điểm IMDb từ 1 đến 10 và có lượt chấm", valid_imdb),
        ],
        "Q3_all_runtime": [
            ("Có đủ hai mã, mỗi mã xuất hiện một lần trong CSV", unique_keys),
            ("Trạng thái Released", released),
            ("Năm 1990–2024", year_1990_2024),
            ("Thời lượng dương", movies["runtime"].gt(0)),
        ],
        "Q4": [
            ("Có đủ hai mã, mỗi mã xuất hiện một lần trong CSV", unique_keys),
            ("Trạng thái Released", released),
            ("Năm 1990–2024", year_1990_2024),
            ("Ngân sách dương", movies["budget"].gt(0)),
            ("Doanh thu dương", movies["revenue"].gt(0)),
            ("Có thể loại", has_genre),
        ],
    }

    cleaned = {}
    audits = {}
    for key, steps in question_steps.items():
        q_code = "Q3" if key == "Q3_all_runtime" else key
        filtered, audit = run_selection_steps(movies, steps)
        columns = ["title", *QUESTION_COLUMNS[q_code]]
        out = filtered.loc[:, columns].copy()
        out["genres"] = genre_lists.loc[filtered.index].str.join(", ")
        out["release_year"] = release_years.loc[filtered.index].astype(int)
        if q_code in ("Q3", "Q4"):
            out["period"] = periods.loc[filtered.index]
        cleaned[q_code] = out
        audits[q_code] = audit

    return cleaned, audits


def export_processed_datasets(root=None, movies=None):
    """Chạy làm sạch Q1–Q4 và xuất đầy đủ 7 file CSV vào data/processed/."""
    project_root = find_project_root(root)
    processed_dir = project_root / PROCESSED_DIR_RELATIVE_PATH
    processed_dir.mkdir(parents=True, exist_ok=True)

    if movies is None:
        movies = load_raw_movies(project_root)

    cleaned, audits = prepare_question_datasets(movies)

    export_map = [
        ("Q1", PROCESSED_FILES["q1"]),
        ("Q2", PROCESSED_FILES["q2_full"]),
        ("Q3", PROCESSED_FILES["q3"]),
        ("Q4", PROCESSED_FILES["q4"]),
    ]
    export_summary = []
    for q_code, filename in export_map:
        frame = cleaned[q_code]
        frame.to_csv(processed_dir / filename, index=False, encoding="utf-8")
        export_summary.append([q_code, filename, len(frame)])

    # Chia tập Q2 theo năm phát hành: train (<2016), validation (2016–2019), test (2020–2025)
    q2_full = pd.read_csv(
        processed_dir / PROCESSED_FILES["q2_full"],
        keep_default_na=False,
        na_values=[""],
        float_precision="round_trip",
    )
    q2_year = q2_full["release_year"]
    q2_splits = [
        (PROCESSED_FILES["q2_train"], q2_year.lt(2016)),
        (PROCESSED_FILES["q2_validation"], q2_year.between(2016, 2019)),
        (PROCESSED_FILES["q2_test"], q2_year.between(2020, 2025)),
    ]
    split_summary = []
    for filename, mask in q2_splits:
        part = q2_full.loc[mask]
        part.to_csv(processed_dir / filename, index=False, encoding="utf-8")
        split_summary.append([
            filename,
            len(part),
            int(part["release_year"].min()),
            int(part["release_year"].max()),
        ])

    return (
        pd.DataFrame(export_summary, columns=["Câu hỏi", "File", "Số tác phẩm"]),
        pd.DataFrame(split_summary, columns=["File", "Số phim", "Năm sớm nhất", "Năm muộn nhất"]),
        audits,
    )


def load_processed_dataset(name, root=None, usecols=None, keep_empty_strings=False):
    """Đọc nhanh một tập dữ liệu đã làm sạch từ thư mục data/processed/."""
    project_root = find_project_root(root)
    filename = PROCESSED_FILES.get(name, name)
    path = project_root / PROCESSED_DIR_RELATIVE_PATH / filename
    if not path.is_file():
        raise FileNotFoundError(
            f"Không tìm thấy {path}. Hãy chạy notebook 01 hoặc export_processed_datasets() trước."
        )
    if keep_empty_strings:
        return pd.read_csv(path, usecols=usecols, keep_default_na=False)
    return pd.read_csv(path, usecols=usecols, keep_default_na=False, na_values=[""])
