def render_fintech_view() -> None:
    st.title("💳 Công nghệ Tài chính & Ngân hàng (FinTech & Banking)")
    st.markdown("*Dữ liệu đòi hỏi độ chính xác tuyệt đối, tính bảo mật cao và tốc độ xử lý cực nhanh.*")

    render_domain_overview(
        goal="Phát hiện gian lận, chấm điểm tín dụng và quản trị rủi ro đầu tư.",
        inputs="Lịch sử giao dịch thẻ, biến động thị trường chứng khoán, hồ sơ vay vốn, hành vi đăng nhập thiết bị.",
        kpis="Tỷ lệ nợ xấu (NPL), Biên lãi ròng (NIM), Độ chính xác mô hình cảnh báo gian lận (Precision/Recall).",
        application="Tự động khóa thẻ trong vài mili-giây khi phát hiện giao dịch ở vị trí lạ; duyệt vay tự động qua dữ liệu thay thế.",
    )

    fintech_df = get_fintech_data().copy()
    fraud_df = fintech_df[fintech_df["Trạng thái"] == "Cảnh báo Gian lận"]
    valid_df = fintech_df[fintech_df["Trạng thái"] == "Hợp lệ"]

    total_tx = max(len(fintech_df), 1)
    fraud_count = len(fraud_df)
    valid_count = len(valid_df)

    # Mọi KPI đều lấy / suy trực tiếp từ bảng fintech_df
    fraud_rate = (fraud_count / total_tx) * 100.0
    valid_rate = (valid_count / total_tx) * 100.0

    avg_amount = float(fintech_df["Giá trị giao dịch (Triệu VNĐ)"].mean())
    fraud_amount_share = (
        float(fraud_df["Giá trị giao dịch (Triệu VNĐ)"].sum())
        / max(float(fintech_df["Giá trị giao dịch (Triệu VNĐ)"].sum()), 1e-6)
        * 100.0
    ) if fraud_count else 0.0

    avg_dist = float(fintech_df["Khoảng cách địa lý bất thường (km)"].mean())
    valid_dist = float(valid_df["Khoảng cách địa lý bất thường (km)"].mean()) if valid_count else 0.0
    dist_delta = avg_dist - valid_dist

    fraud_ms = float(fraud_df["Thời gian xử lý (ms)"].mean()) if fraud_count else 0.0
    valid_ms = float(valid_df["Thời gian xử lý (ms)"].mean()) if valid_count else 0.0
    ms_delta = fraud_ms - valid_ms

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Tỷ lệ cảnh báo gian lận", f"{fraud_rate:.2f}%", f"{fraud_count}/{len(fintech_df)} GD", delta_color="inverse")
    k2.metric("Tỷ trọng giá trị gian lận", f"{fraud_amount_share:.1f}%", f"TB {avg_amount:.2f}M ₫/GD", delta_color="inverse")
    k3.metric("Khoảng cách bất thường TB", f"{avg_dist:.1f} km", f"{dist_delta:+.1f} km vs hợp lệ", delta_color="inverse")
    k4.metric("Tốc độ xử lý TB (Cảnh báo)", f"{fraud_ms:.1f} ms", f"{ms_delta:+.1f} ms vs hợp lệ", delta_color="inverse")

    st.subheader("🛡️ Giám sát Giao dịch & Phát hiện Gian lận Thời gian thực")
    fig_fin = px.scatter(
        fintech_df,
        x="Khoảng cách địa lý bất thường (km)",
        y="Giá trị giao dịch (Triệu VNĐ)",
        color="Trạng thái",
        size="Thời gian xử lý (ms)",
        size_max=18,
        color_discrete_map={"Hợp lệ": "#10B981", "Cảnh báo Gian lận": "#EF4444"},
        hover_data=["Mã giao dịch", "Thời gian xử lý (ms)"],
        height=420,
    )
    fig_fin.update_layout(margin=dict(l=20, r=20, t=30, b=20))
    st.plotly_chart(fig_fin, use_container_width=True)

    st.subheader("🔎 Phân tích Nhanh từ Bảng Giao dịch")
    st.markdown(f"""
- **Tỷ lệ giao dịch hợp lệ:** **{valid_rate:.2f}%** ({valid_count}/{len(fintech_df)} giao dịch).
- **Rủi ro giá trị:** Nhóm cảnh báo gian lận chiếm **{fraud_amount_share:.1f}%** tổng giá trị giao dịch trong bảng.
- **Độ trễ xử lý:** Nhóm cảnh báo mất trung bình **{fraud_ms:.1f} ms** so với **{valid_ms:.1f} ms** của giao dịch hợp lệ.
    """)

    st.subheader("📋 Bảng Dữ liệu Giao dịch Giám sát")
    st.dataframe(fintech_df, use_container_width=True, hide_index=True)
