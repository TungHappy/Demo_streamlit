import numpy as np
import pandas as pd
import streamlit as st


@st.cache_data
def get_ecommerce_data() -> pd.DataFrame:
    """Tạo dữ liệu mô phỏng cho lĩnh vực Thương mại điện tử & Bán lẻ."""
    rng = np.random.default_rng(42)
    hours = [f"{h:02d}:00" for h in range(24)]
    traffic_multiplier = np.array([0.4 if h < 7 else (1.8 if 19 <= h <= 22 else 1.0) for h in range(24)])
    dynamic_price = [
        100 + (25 if 19 <= h <= 22 else (-10 if h < 7 else 5)) + int(rng.integers(-3, 4))
        for h in range(24)
    ]

    # Tỷ lệ chuyển đổi cao hơn vào khung giờ cao điểm buổi tối, trung bình ~3.23%
    cr_base = np.array([
        2.10, 1.95, 1.85, 1.80, 1.85, 2.05, 2.40, 2.85,
        3.10, 3.25, 3.35, 3.45, 3.55, 3.30, 3.20, 3.30,
        3.50, 3.85, 4.20, 4.55, 4.75, 4.50, 4.10, 3.12,
    ])
    conversion_rate = np.round(np.clip(cr_base + rng.uniform(-0.12, 0.12, 24), 1.5, 5.5), 2)

    return pd.DataFrame({
        "Khung giờ": hours,
        "Lượt truy cập": np.round(rng.integers(500, 5000, 24) * traffic_multiplier).astype(int),
        "Giá trung bình (Dynamic Pricing)": dynamic_price,
        "Tỷ lệ chuyển đổi (%)": conversion_rate,
    })


@st.cache_data
def get_fintech_data(n_tx: int = 300) -> pd.DataFrame:
    """Tạo dữ liệu mô phỏng giao dịch & phát hiện gian lận FinTech."""
    rng = np.random.default_rng(42)
    n_valid = int(n_tx * 0.93)
    n_fraud = n_tx - n_valid

    return pd.DataFrame({
        "Thời gian xử lý (ms)": np.round(rng.exponential(scale=15, size=n_tx) + 5, 1),
        "Giá trị giao dịch (Triệu VNĐ)": np.round(
            np.concatenate([
                rng.lognormal(1.5, 0.8, n_valid),
                rng.uniform(50, 150, n_fraud),
            ]),
            2,
        ),
        "Khoảng cách địa lý bất thường (km)": np.round(
            np.concatenate([
                rng.uniform(0, 30, n_valid),
                rng.uniform(500, 3000, n_fraud),
            ]),
            1,
        ),
        "Trạng thái": ["Hợp lệ"] * n_valid + ["Cảnh báo Gian lận"] * n_fraud,
    })


@st.cache_data
def get_sports_data() -> pd.DataFrame:
    """Tạo dữ liệu phân tích hiệu suất & chấn thương cầu thủ."""
    players = [
        "Nguyễn Quang Hải", "Nguyễn Hoàng Đức", "Phạm Tuấn Hải", "Đỗ Hùng Dũng",
        "Bùi Hoàng Việt Anh", "Vũ Văn Thanh", "Nguyễn Tiến Linh", "Phan Văn Đức",
    ]
    return pd.DataFrame({
        "Cầu thủ": players,
        "xG (Bàn thắng kỳ vọng)": [0.45, 0.32, 0.68, 0.18, 0.12, 0.25, 0.74, 0.41],
        "xA (Kiến tạo kỳ vọng)": [0.58, 0.62, 0.24, 0.49, 0.08, 0.38, 0.19, 0.31],
        "Quãng đường (km)": [11.2, 11.8, 10.9, 12.4, 9.8, 11.5, 9.6, 10.7],
        "Nguy cơ chấn thương (%)": [42, 35, 78, 84, 25, 61, 48, 52],
        "Chuyền tịnh tiến (%)": [82, 88, 71, 85, 79, 76, 68, 74],
    })


@st.cache_data
def get_pitch_heatmap_data() -> np.ndarray:
    """Tạo ma trận bản đồ nhiệt di chuyển trên sân bóng (6x10)."""
    rng = np.random.default_rng(42)
    pitch_z = rng.poisson(lam=4, size=(6, 10))
    pitch_z[2:4, 6:9] += 9
    return pitch_z


def get_product_recommendations() -> dict[str, list[str]]:
    """Danh mục gợi ý sản phẩm mua kèm."""
    return {
        "Laptop Ultrabook X1": [
            "Chuột không dây Ergonomic (Tỷ lệ mua kèm: 68%)",
            "Túi chống sốc cao cấp (Tỷ lệ mua kèm: 54%)",
            "Hub chuyển đổi Type-C (Tỷ lệ mua kèm: 49%)",
        ],
        "Tai nghe Chống ồn Pro": [
            "Hộp đựng bảo vệ cứng (Tỷ lệ mua kèm: 45%)",
            "Cáp sạc nhanh 65W (Tỷ lệ mua kèm: 32%)",
            "Giá treo tai nghe hợp kim (Tỷ lệ mua kèm: 28%)",
        ],
        "Bàn phím Cơ Không dây": [
            "Kê tay gỗ Óc chó (Tỷ lệ mua kèm: 61%)",
            "Bộ Keycap PBT (Tỷ lệ mua kèm: 39%)",
            "Lót chuột cỡ lớn (Tỷ lệ mua kèm: 52%)",
        ],
    }
