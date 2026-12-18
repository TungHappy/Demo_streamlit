import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from data_provider import (
    get_ecommerce_data,
    get_fintech_data,
    get_pitch_heatmap_data,
    get_product_recommendations,
    get_sports_data,
)

st.set_page_config(
    page_title="Data Analytics Hub | Đa Lĩnh Vực",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    div[data-testid="metric-container"] {
        background-color: rgba(99, 102, 241, 0.08);
        border: 1px solid rgba(99, 102, 241, 0.25);
        padding: 15px 20px;
        border-radius: 10px;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.06);
    }
    .info-card {
        background-color: #F8F9FA;
        color: #1F2937;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #4F46E5;
        margin-bottom: 20px;
        height: 100%;
    }
    @media (prefers-color-scheme: dark) {
        .info-card {
            background-color: #1E2530;
            color: #F3F4F6;
            border-left: 5px solid #6366F1;
        }
    }
    .info-title {
        font-weight: 700;
        font-size: 1.05rem;
        margin-bottom: 5px;
        color: #6366F1;
    }
</style>
""", unsafe_allow_html=True)


def render_domain_overview(goal: str, inputs: str, kpis: str, application: str) -> None:
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="info-card">
            <div class="info-title">🎯 Mục tiêu phân tích</div>
            <div>{goal}</div><br>
            <div class="info-title">📥 Dữ liệu đầu vào</div>
            <div>{inputs}</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="info-card">
            <div class="info-title">📊 Chỉ số trọng tâm (KPIs)</div>
            <div>{kpis}</div><br>
            <div class="info-title">🚀 Ứng dụng thực tế</div>
            <div>{application}</div>
        </div>
        """, unsafe_allow_html=True)


def predict_loan_linear_model(telco_score: float, ewallet_tx: float, requested_loan: float) -> dict[str, float]:
    """Mô hình tuyến tính (Linear Score + Sigmoid) dự đoán xác suất duyệt vay."""
    x_telco = (telco_score - 50.0) / 50.0
    x_ewallet = min(ewallet_tx, 200.0) / 200.0
    x_loan = (requested_loan - 5.0) / 95.0

    # Trọng số mô hình tuyến tính: w1=+1.9, w2=+1.2, w3=-1.7, bias=-0.5
    z = -0.5 + (1.9 * x_telco) + (1.2 * x_ewallet) - (1.7 * x_loan)
    approval_prob = float(1.0 / (1.0 + np.exp(-z)))
    credit_score = int(np.clip(300 + approval_prob * 550, 300, 850))

    return {
        "z": float(z),
        "approval_prob": approval_prob,
        "credit_score": float(credit_score),
    }


def render_ecommerce_view() -> None:
    st.title("🛒 Thương mại điện tử & Bán lẻ (E-commerce & Retail)")
    st.markdown("*Sở hữu lượng dữ liệu hành vi người dùng khổng lồ theo thời gian thực.*")

    render_domain_overview(
        goal="Cá nhân hóa trải nghiệm mua sắm, dự báo nhu cầu tồn kho và tối ưu hóa chiến dịch tiếp thị.",
        inputs="Lịch sử click chuột, giỏ hàng bị bỏ quên, lịch sử giao dịch, đánh giá sản phẩm, dữ liệu nhân khẩu học.",
        kpis="Tỷ lệ chuyển đổi (Conversion Rate), Giá trị vòng đời khách hàng (CLV), Tỷ lệ rời bỏ (Churn Rate), Giá trị đơn hàng trung bình (AOV).",
        application='Hệ thống gợi ý sản phẩm ("Người mua món này cũng mua..."), định giá động (Dynamic Pricing) theo khung giờ cao điểm.',
    )

    ecom_df = get_ecommerce_data()

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Tỷ lệ chuyển đổi (CR)", f"{ecom_df['Tỷ lệ chuyển đổi (%)'].mean():.2f}%", "+0.45%")
    k2.metric("Giá trị vòng đời (CLV)", "4.85M ₫", "+12.3%")
    k3.metric("Tỷ lệ rời bỏ (Churn)", "14.2%", "-1.8%", delta_color="inverse")
    k4.metric("Đơn hàng trung bình (AOV)", "620K ₫", "+35K ₫")

    st.subheader("📈 Mô phỏng Định giá động (Dynamic Pricing) & Lưu lượng truy cập")
    fig_ecom = go.Figure()
    fig_ecom.add_trace(go.Bar(
        x=ecom_df["Khung giờ"],
        y=ecom_df["Lượt truy cập"],
        name="Lượt truy cập",
        marker_color="#6366F1",
        opacity=0.75,
    ))
    fig_ecom.add_trace(go.Scatter(
        x=ecom_df["Khung giờ"],
        y=ecom_df["Giá trung bình (Dynamic Pricing)"],
        name="Chỉ số giá động (%)",
        yaxis="y2",
        line=dict(color="#F59E0B", width=3),
    ))
    fig_ecom.update_layout(
        yaxis=dict(title="Lượt truy cập"),
        yaxis2=dict(title="Mức điều chỉnh giá (%)", overlaying="y", side="right"),
        legend=dict(orientation="h", y=1.12),
        height=400,
        margin=dict(l=20, r=20, t=30, b=20),
    )
    st.plotly_chart(fig_ecom, use_container_width=True)

    st.subheader("🔎 Phân tích Xu hướng Dữ liệu Thương mại điện tử")
    peak_row = ecom_df.loc[ecom_df["Lượt truy cập"].idxmax()]
    low_row = ecom_df.loc[ecom_df["Lượt truy cập"].idxmin()]
    price_corr = ecom_df["Giá trung bình (Dynamic Pricing)"].corr(ecom_df["Lượt truy cập"])
    evening_cr = ecom_df.iloc[19:23]["Tỷ lệ chuyển đổi (%)"].mean()
    night_cr = ecom_df.iloc[0:7]["Tỷ lệ chuyển đổi (%)"].mean()

    st.markdown(f"""
    * **Khung giờ cao điểm:** Đạt đỉnh lưu lượng vào **{peak_row['Khung giờ']}** với **{peak_row['Lượt truy cập']:,} lượt truy cập**, trùng pha với giai đoạn tăng giá động (19h–22h).
    * **Khung giờ thấp điểm:** Thấp nhất vào **{low_row['Khung giờ']}** (**{low_row['Lượt truy cập']:,} lượt truy cập**), phù hợp chạy flash sale hoặc giảm giá để kích cầu.
    * **Tương quan giá động & lưu lượng:** Hệ số tương quan đạt **`{price_corr:.2f}`**, cho thấy chỉ số giá tăng mạnh khi nhu cầu truy cập dâng cao.
    * **Hiệu quả chuyển đổi theo phiên:** Tỷ lệ chuyển đổi trung bình buổi tối (19h–22h) là **{evening_cr:.2f}%** so với **{night_cr:.2f}%** khung đêm (00h–06h).
    """)

    st.subheader("📋 Bảng Dữ liệu Chi tiết theo Khung Giờ")
    st.dataframe(ecom_df, use_container_width=True, hide_index=True)

    st.subheader("🛍️ Demo Hệ thống Gợi ý Sản phẩm (Recommendation Engine)")
    recommendations = get_product_recommendations()
    selected_item = st.selectbox("Chọn sản phẩm khách hàng đang xem:", list(recommendations.keys()))
    cols = st.columns(3)
    for idx, rec in enumerate(recommendations[selected_item]):
        cols[idx].success(f"**Gợi ý #{idx+1}:** {rec}")


def render_fintech_view() -> None:
    st.title("💳 Công nghệ Tài chính & Ngân hàng (FinTech & Banking)")
    st.markdown("*Dữ liệu đòi hỏi độ chính xác tuyệt đối, tính bảo mật cao và tốc độ xử lý cực nhanh.*")

    render_domain_overview(
        goal="Phát hiện gian lận, chấm điểm tín dụng và quản trị rủi ro đầu tư.",
        inputs="Lịch sử giao dịch thẻ, biến động thị trường chứng khoán, hồ sơ vay vốn, hành vi đăng nhập thiết bị.",
        kpis="Tỷ lệ nợ xấu (NPL), Biên lãi ròng (NIM), Độ chính xác mô hình cảnh báo gian lận (Precision/Recall).",
        application="Tự động khóa thẻ trong vài mili-giây khi phát hiện giao dịch ở vị trí lạ; duyệt vay tự động qua dữ liệu thay thế.",
    )

    fintech_df = get_fintech_data()

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Tỷ lệ nợ xấu (NPL)", "1.48%", "-0.22%", delta_color="inverse")
    k2.metric("Biên lãi ròng (NIM)", "4.15%", "+0.18%")
    k3.metric("Độ chính xác (Precision)", "99.4%", "+0.3%")
    k4.metric("Tốc độ khóa thẻ TB", f"{fintech_df['Thời gian xử lý (ms)'].mean():.1f} ms", "-4 ms", delta_color="inverse")

    st.subheader("🛡️ Giám sát Giao dịch & Phát hiện Gian lận Thời gian thực")
    fig_fin = px.scatter(
        fintech_df,
        x="Khoảng cách địa lý bất thường (km)",
        y="Giá trị giao dịch (Triệu VNĐ)",
        color="Trạng thái",
        size="Thời gian xử lý (ms)",
        color_discrete_map={"Hợp lệ": "#10B981", "Cảnh báo Gian lận": "#EF4444"},
        hover_data=["Thời gian xử lý (ms)"],
        height=420,
    )
    fig_fin.update_layout(margin=dict(l=20, r=20, t=30, b=20))
    st.plotly_chart(fig_fin, use_container_width=True)

    st.subheader("📋 Bảng Dữ liệu Giao dịch Giám sát")
    st.dataframe(fintech_df, use_container_width=True, hide_index=True)

    st.subheader("⚡ Mô phỏng Duyệt Khoản Vay Tự Động (Mô hình Tuyến tính)")
    c1, c2, c3 = st.columns(3)
    telco_score = c1.slider("Lịch sử thanh toán cước viễn thông đúng hạn (%)", 50, 100, 95)
    ewallet_tx = c2.number_input("Số giao dịch ví điện tử/tháng", 0, 200, 45)
    requested_loan = c3.number_input("Khoản vay đề xuất (Triệu VNĐ)", 5, 100, 25)

    model_out = predict_loan_linear_model(telco_score, ewallet_tx, requested_loan)
    prob_pct = model_out["approval_prob"] * 100
    credit_score = int(model_out["credit_score"])

    st.caption(
        f"Phương trình tuyến tính: `z = -0.5 + 1.9·x_telco + 1.2·x_ewallet - 1.7·x_loan` "
        f"→ `z = {model_out['z']:.2f}` | Xác suất duyệt: **{prob_pct:.1f}%**"
    )

    if model_out["approval_prob"] >= 0.65:
        st.success(
            f"✅ **PHÊ DUYỆT TỰ ĐỘNG** | Điểm tín dụng: **{credit_score}/850** "
            f"| Xác suất duyệt: **{prob_pct:.1f}%**"
        )
    else:
        st.warning(
            f"⚠️ **CẦN THẨM ĐỊNH THỦ CÔNG** | Điểm tín dụng: **{credit_score}/850** "
            f"| Xác suất duyệt: **{prob_pct:.1f}%**"
        )


def render_sports_view() -> None:
    st.title("⚽ Thể thao & Giải trí (Sports Analytics)")
    st.markdown("*Thay đổi hoàn toàn cách các đội bóng chuyên nghiệp tuyển trạch cầu thủ và xây dựng chiến thuật.*")

    render_domain_overview(
        goal="Đánh giá hiệu suất vận động viên, phòng ngừa chấn thương và tối ưu hóa sơ đồ chiến thuật.",
        inputs="Dữ liệu cảm biến GPS gắn trên áo đấu, camera theo dõi quỹ đạo bóng (Optical Tracking), nhịp tim, quãng đường di chuyển.",
        kpis="Bàn thắng kỳ vọng (xG), Kiến tạo kỳ vọng (xA), Bản đồ nhiệt di chuyển (Heatmap), Tỷ lệ chuyền bóng tịnh tiến.",
        application="Cảnh báo nguy cơ căng cơ để thay người kịp thời; tuyển trạch cầu thủ bị định giá thấp dựa trên đóng góp thực tế.",
    )

    sports_df = get_sports_data().copy()
    sports_df["Chuyền tịnh tiến (%)"] = pd.to_numeric(sports_df["Chuyền tịnh tiến (%)"], errors="coerce").fillna(0)
    sports_df["Nguy cơ chấn thương (%)"] = pd.to_numeric(sports_df["Nguy cơ chấn thương (%)"], errors="coerce").fillna(0)
    safe_size = sports_df["Chuyền tịnh tiến (%)"].clip(lower=1.0)

    high_risk_count = int((sports_df["Nguy cơ chấn thương (%)"] >= 75).sum())

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Tổng xG toàn đội", f"{sports_df['xG (Bàn thắng kỳ vọng)'].sum():.2f}", "+0.65")
    k2.metric("Tổng xA toàn đội", f"{sports_df['xA (Kiến tạo kỳ vọng)'].sum():.2f}", "+0.40")
    k3.metric("Chuyền tịnh tiến TB", f"{sports_df['Chuyền tịnh tiến (%)'].mean():.1f}%", "+3.2%")
    k4.metric("Cảnh báo chấn thương", f"{high_risk_count} Cầu thủ", "Cần theo dõi sát", delta_color="off")

    col_chart1, col_chart2 = st.columns(2)
    with col_chart1:
        st.subheader("🎯 Đóng góp Tấn công (xG vs xA)")
        fig_sport1 = px.scatter(
            sports_df,
            x="xG (Bàn thắng kỳ vọng)",
            y="xA (Kiến tạo kỳ vọng)",
            text="Cầu thủ",
            size=safe_size,
            color="Chuyền tịnh tiến (%)",
            color_continuous_scale="Viridis",
            height=400,
        )
        fig_sport1.update_traces(textposition="top center")
        st.plotly_chart(fig_sport1, use_container_width=True)

    with col_chart2:
        st.subheader("🔥 Bản đồ nhiệt Di chuyển (Optical Tracking)")
        pitch_z = get_pitch_heatmap_data()
        fig_heat = px.imshow(
            pitch_z,
            labels=dict(x="Chiều dài sân (Phòng ngự -> Tấn công)", y="Chiều rộng sân", color="Mật độ"),
            color_continuous_scale="YlOrRd",
            height=400,
        )
        st.plotly_chart(fig_heat, use_container_width=True)

    st.subheader("🩺 Bảng Thống kê & Giám sát Nguy cơ Chấn thương (GPS Vest)")
    try:
        styled_sports = sports_df.style.background_gradient(
            subset=["Nguy cơ chấn thương (%)"], cmap="Reds", vmin=0, vmax=100
        ).format({"Nguy cơ chấn thương (%)": "{:.0f}%", "Chuyền tịnh tiến (%)": "{:.0f}%"})
        st.dataframe(styled_sports, use_container_width=True, hide_index=True)
    except Exception:
        st.dataframe(sports_df, use_container_width=True, hide_index=True)


def main() -> None:
    with st.sidebar:
        st.markdown("## 📊 Data Analytics Hub")
        st.caption("Hệ thống phân tích dữ liệu đa ngành theo thời gian thực")
        st.divider()

        selected_domain = st.radio(
            "Chọn lĩnh vực phân tích:",
            [
                "🛒 Thương mại điện tử & Bán lẻ",
                "💳 Công nghệ Tài chính & Ngân hàng",
                "⚽ Thể thao & Giải trí (Sports)",
            ],
        )
        st.divider()
        st.info("💡 **Mẹo:** Tương tác trực tiếp với các biểu đồ và bộ lọc bên phải để mô phỏng kịch bản thực tế.")

    if selected_domain == "🛒 Thương mại điện tử & Bán lẻ":
        render_ecommerce_view()
    elif selected_domain == "💳 Công nghệ Tài chính & Ngân hàng":
        render_fintech_view()
    elif selected_domain == "⚽ Thể thao & Giải trí (Sports)":
        render_sports_view()


if __name__ == "__main__":
    main()
