import numpy as np
import pandas as pd


def get_ecommerce_data() -> pd.DataFrame:
    """Tạo dữ liệu mô phỏng 24 khung giờ cho Thương mại điện tử."""
    hours = [f"{h:02d}:00" for h in range(24)]

    # Đường cong lưu lượng theo giờ: thấp vào đêm, tăng trưa, đỉnh cao điểm 19h-22h
    traffic_pattern = np.array([
        420, 290, 210, 175, 190, 310, 640, 1180,
        1650, 1980, 2240, 2410, 2580, 2320, 2150, 2290,
        2540, 2920, 3480, 4120, 4680, 4490, 3690, 1420,
    ], dtype=float)

    # Chỉ số định giá động (%) tăng khi nhu cầu cao
    dynamic_pricing = np.array([
        94.0, 92.5, 92.0, 91.5, 92.0, 94.5, 97.0, 100.0,
        102.0, 103.5, 105.0, 106.5, 108.0, 105.5, 104.0, 105.0,
        107.5, 111.0, 115.5, 120.0, 124.5, 122.0, 116.0, 103.0,
    ], dtype=float)

    # Tỷ lệ chuyển đổi (%) sao cho trung bình xấp xỉ 3.23% và cao hơn vào buổi tối
    conversion_rate = np.array([
        1.85, 1.65, 1.50, 1.40, 1.45, 1.80, 2.25, 2.75,
        3.05, 3.20, 3.35, 3.50, 3.60, 3.30, 3.15, 3.25,
        3.55, 3.90, 4.35, 4.85, 5.10, 4.75, 4.15, 3.02,
    ], dtype=float)

    # Giá trị đơn hàng trung bình theo giờ (Nghìn VNĐ), trung bình ~620K ₫
    aov_k = np.round(540 + (dynamic_pricing - 91.5) * 3.8, 0).astype(int)

    df = pd.DataFrame({
        "Khung giờ": hours,
        "Lượt truy cập": traffic_pattern.astype(int),
        "Tỷ lệ chuyển đổi (%)": conversion_rate,
        "Giá trung bình (Dynamic Pricing)": dynamic_pricing,
        "AOV ước tính (Nghìn VNĐ)": aov_k,
    })
    return df


def get_product_recommendations() -> dict[str, list[str]]:
    """Dữ liệu gợi ý sản phẩm theo mặt hàng đang xem."""
    return {
        "Tai nghe Bluetooth chống ồn ANC": [
            "Đế sạc không dây 3-in-1",
            "Túi đựng cứng chống sốc cho tai nghe",
            "Cáp sạc nhanh USB-C bọc dù 1.5m",
        ],
        "Bàn phím cơ không dây 75%": [
            "Keycap PBT xuyên LED bộ 120 nút",
            "Kê tay gỗ óc chó công thái học",
            "Chuột không dây cảm biến 26,000 DPI",
        ],
        "Máy pha cà phê espresso mini": [
            "Cà phê hạt rang mộc Arabica - Robusta (500g)",
            "Ca đánh sữa inox 304 có vạch chia ml",
            "Cân điện tử có hẹn giờ chiết xuất cà phê",
        ],
        "Áo khoác gió thể thao chống nước": [
            "Quần jogger vải dù co giãn 4 chiều",
            "Bình giữ nhiệt thể thao 750ml",
            "Mũ lưỡi trai chạy bộ thoáng khí",
        ],
    }


def get_fintech_data() -> pd.DataFrame:
    """Dữ liệu mô phỏng giao dịch thẻ & cảnh báo gian lận thời gian thực."""
    return pd.DataFrame({
        "Mã giao dịch": [f"TX-{1001 + i}" for i in range(10)],
        "Khoảng cách địa lý bất thường (km)": [2.5, 14.0, 420.0, 5.2, 890.0, 1.8, 65.0, 1240.0, 8.4, 310.0],
        "Giá trị giao dịch (Triệu VNĐ)": [1.2, 4.5, 48.0, 2.8, 125.0, 0.9, 19.5, 86.0, 3.6, 34.0],
        "Thời gian xử lý (ms)": [18, 22, 14, 19, 11, 16, 25, 12, 20, 15],
        "Trạng thái": [
            "Hợp lệ",
            "Hợp lệ",
            "Cảnh báo Gian lận",
            "Hợp lệ",
            "Cảnh báo Gian lận",
            "Hợp lệ",
            "Hợp lệ",
            "Cảnh báo Gian lận",
            "Hợp lệ",
            "Cảnh báo Gian lận",
        ],
    })


def get_sports_data() -> pd.DataFrame:
    """Dữ liệu hiệu suất thi đấu và nguy cơ chấn thương của cầu thủ."""
    return pd.DataFrame({
        "Cầu thủ": [
            "Nguyễn Hoàng",
            "Trần Minh",
            "Lê Quốc",
            "Phạm Dũng",
            "Đỗ Khải",
            "Vũ Nam",
            "Bùi Long",
            "Ngô Huy",
        ],
        "Vị trí": ["RW", "ST", "CM", "CAM", "LW", "CDM", "RB", "LB"],
        "xG (Bàn thắng kỳ vọng)": [0.48, 0.72, 0.14, 0.31, 0.41, 0.08, 0.11, 0.09],
        "xA (Kiến tạo kỳ vọng)": [0.36, 0.18, 0.44, 0.52, 0.29, 0.22, 0.27, 0.21],
        "Chuyền tịnh tiến (%)": [74, 58, 86, 82, 71, 89, 77, 75],
        "Nguy cơ chấn thương (%)": [82, 64, 78, 45, 88, 52, 61, 49],
    })


def get_pitch_heatmap_data() -> np.ndarray:
    """Ma trận mật độ di chuyển trên sân bóng (12 hàng x 18 cột)."""
    rng = np.random.default_rng(42)
    y_grid, x_grid = np.mgrid[0:12, 0:18]

    # Tạo 2 vùng hoạt động mạnh ở khu vực trung lộ & cánh phải phần sân đối phương
    cluster_1 = np.exp(-((x_grid - 12.5) ** 2 / 14.0 + (y_grid - 5.5) ** 2 / 7.0))
    cluster_2 = np.exp(-((x_grid - 9.0) ** 2 / 18.0 + (y_grid - 2.5) ** 2 / 5.5))
    noise = rng.uniform(0.05, 0.22, size=(12, 18))

    heatmap = (cluster_1 * 0.85 + cluster_2 * 0.65 + noise) * 100
    return np.round(heatmap, 1)
