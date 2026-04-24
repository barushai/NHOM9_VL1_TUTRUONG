import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go

# Cấu hình trang Streamlit
st.set_page_config(page_title="Biot-Savart Calculator", layout="wide")

# Tiêu đề chính
st.title("Định Luật Biot-Savart")

# Điều hướng: mở app sẽ vào trang hướng dẫn trước
main_page = st.radio(
    "Chọn trang",
    ["Lý thuyết & Hướng dẫn", "Mô phỏng tương tác"],
    horizontal=True,
)

if main_page == "Lý thuyết & Hướng dẫn":
    st.subheader("Định Luật Biot-Savart")
    st.latex(r"\vec{B} = \frac{\mu_0}{4\pi} \int_C \frac{I \, d\vec{l} \times \vec{r}}{r^3}")

    st.markdown("### Ý nghĩa các đại lượng")
    st.markdown(
        """
        - `B`: cảm ứng từ tại điểm khảo sát (Tesla)
        - `μ₀`: độ từ thẩm chân không (`4π × 10^-7`)
        - `I`: cường độ dòng điện (A)
        - `d𝐥`: phần tử dòng điện rất nhỏ trên vòng dây
        - `𝐫`: vector từ phần tử dòng điện đến điểm khảo sát
        """
    )

    st.markdown("### Thuật toán rời rạc hóa vòng dây")
    st.markdown(
        """
        1. Nhập tham số hình học và dòng điện (`R, I`) cùng tọa độ điểm `M`.
        2. Chia vòng tròn thành `n` đoạn dòng điện thẳng nhỏ.
        3. Với từng đoạn, tính `d𝐥`, `𝐫`, và `d𝐁` theo Biot-Savart.
        4. Cộng tất cả `d𝐁` để nhận `𝐁` tổng tại điểm khảo sát.
        5. Dùng các giá trị đã tính để vẽ đồ thị độ lớn, đường sức 2D/3D.
        """
    )

    st.markdown("### Guide lập trình (Python)")
    st.markdown(
        """
        - Dùng `numpy` để vector hóa phép tính `cross` và `norm`.
        - Viết hàm `compute_B_at_point(point)` để tái sử dụng cho nhiều đồ thị.
        - Dùng `matplotlib` cho biểu đồ 2D (`plot`, `streamplot`).
        - Dùng `plotly` cho mô hình tương tác 3D (`Scatter3d`, `Cone`).
        - Tăng/giảm `num_elements` để cân bằng giữa độ chính xác và tốc độ.
        """
    )

    st.info("Chuyển sang 'Mô phỏng tương tác' để nhập tham số và xem các mô phỏng.")
    st.stop()

# ============ PHẦN MÔ PHỎNG TƯƠNG TÁC ============
col_main, col_formula = st.columns([3, 1])

with col_formula:
    st.subheader("Công Thức & Thuật Toán")
    st.divider()
    st.markdown("### Định Luật Biot-Savart")
    st.latex(r"\vec{B} = \frac{\mu_0}{4\pi} \int_C \frac{I \, d\vec{l} \times \vec{r}}{r^3}")
    st.markdown(
        """
        #### Tóm tắt
        1. Chia vòng dây thành `n` phần tử
        2. Tính `dB` từ từng phần tử
        3. Cộng vector để được `B` tổng
        """
    )

with col_main:
    st.markdown("---")
    
    # Phần nhập liệu
    st.subheader("Nhập Tham Số")
    
    # Tạo 5 cột để nhập liệu gọn gàng
    col1, col2, col3, col4, col5 = st.columns(5)
    
    # Cường độ dòng điện (A)
    with col1:
        current = st.number_input(
            label="Cường độ dòng (A)",
            value=1.0,
            min_value=0.1,
            step=0.1
        )
    
    # Bán kính vòng lặp (m)
    with col2:
        radius = st.number_input(
            label="Bán kính vòng (m)",
            value=0.1,
            min_value=0.01,
            step=0.01
        )
    
    # Tọa độ z của điểm khảo sát M
    with col3:
        distance = st.number_input(
            label="Tọa độ z của M (m)",
            value=0.05,
            min_value=-1.0,
            max_value=1.0,
            step=0.01
        )

    # Tọa độ x của điểm khảo sát M
    with col4:
        point_x_input = st.number_input(
            label="Tọa độ x của M (m)",
            value=0.0,
            min_value=-1.0,
            max_value=1.0,
            step=0.01
        )

    # Tọa độ y của điểm khảo sát M
    with col5:
        point_y_input = st.number_input(
            label="Tọa độ y của M (m)",
            value=0.0,
            min_value=-1.0,
            max_value=1.0,
            step=0.01
        )
    
    # Số phần tử để chia dây
    num_elements = st.slider(
        label="Số phần tử chia (độ chính xác)",
        min_value=50,
        max_value=500,
        value=200
    )
    
    st.divider()
    
    # ============ TÍNH TOÁN ============
    # Hằng số Biot-Savart (μ₀ / 4π) đơn vị T·m/A
    mu_0_over_4pi = 1.0e-7

    # Tạo mảng góc từ 0 đến 2π chia thành num_elements phần
    angles = np.linspace(0, 2 * np.pi, num_elements, endpoint=False)

    # Tính delta_angle (góc giữa 2 phần tử liên tiếp)
    delta_angle = 2 * np.pi / num_elements

    # Tiền xử lý các phần tử dây để tái sử dụng khi tính tại nhiều điểm
    wire_points = np.column_stack(
        (radius * np.cos(angles), radius * np.sin(angles), np.zeros(num_elements))
    )
    dl_vectors = np.column_stack(
        (-radius * np.sin(angles) * delta_angle, radius * np.cos(angles) * delta_angle, np.zeros(num_elements))
    )

    def compute_dB_vectors_at_point(target_point):
        r_vectors = target_point - wire_points
        r_magnitudes = np.linalg.norm(r_vectors, axis=1)

        # Tránh chia cho 0 khi điểm đánh giá nằm quá gần dây dẫn
        safe_r = np.where(r_magnitudes < 1e-12, np.inf, r_magnitudes)
        cross_products = np.cross(dl_vectors, r_vectors)
        return mu_0_over_4pi * current * cross_products / (safe_r[:, None] ** 3)

    def compute_B_at_point(target_point, return_dB_magnitudes=False):
        dB_vectors = compute_dB_vectors_at_point(target_point)
        B_vector = dB_vectors.sum(axis=0)

        if return_dB_magnitudes:
            return B_vector, np.linalg.norm(dB_vectors, axis=1)
        return B_vector

    # Điểm M do người dùng chọn
    point_m = np.array([point_x_input, point_y_input, distance])
    B_total, B_magnitudes = compute_B_at_point(point_m, return_dB_magnitudes=True)
    dB_vectors_at_m = compute_dB_vectors_at_point(point_m)
    dBz_values = dB_vectors_at_m[:, 2]
    cumulative_Bz = np.cumsum(dBz_values)
    
    # Tính độ lớn của từ trường tổng
    B_magnitude = np.linalg.norm(B_total)
    
    # ============ HIỂN THỊ KẾT QUẢ ============
    st.subheader("Kết Quả Tính Toán")
    
    # Tạo 3 cột hiển thị kết quả
    result_col1, result_col2, result_col3 = st.columns(3)
    
    # Hiển thị độ lớn từ trường tổng
    with result_col1:
        st.metric(
            label="Từ Trường Tổng (B)",
            value=f"{B_magnitude:.6e}",
            delta="Tesla"
        )
    
    # Hiển thị thành phần B theo trục z (thường là chủ yếu)
    with result_col2:
        st.metric(
            label="Thành phần Bz",
            value=f"{B_total[2]:.6e}",
            delta="Tesla"
        )
    
    # Hiển thị số phần tử
    with result_col3:
        st.metric(
            label="Số Phần Tử",
            value=num_elements
        )
    
    st.divider()
    
    # ============ VẼĐỒ THỊ ============
    st.subheader("Visualize Kết Quả")
    
    # Tạo 4 tab trực quan
    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "Độ Lớn B Tại Các Phần Tử",
            "Mô Hình 3D Tương Tác",
            "Đường Sức Từ",
            "Đường Sức Từ 3D",
        ]
    )
    
    # Tab 1: Biểu đồ độ lớn B
    with tab1:
        fig1, ax1 = plt.subplots(figsize=(10, 5))
        
        # Vẽ biểu đồ đường
        ax1.plot(range(len(B_magnitudes)), B_magnitudes, linewidth=2, color='blue')
        ax1.fill_between(range(len(B_magnitudes)), B_magnitudes, alpha=0.3, color='lightblue')
        
        # Nhãn trục
        ax1.set_xlabel('Chỉ số phần tử', fontsize=12)
        ax1.set_ylabel('Độ lớn dB (Tesla)', fontsize=12)
        ax1.set_title('Phân bố cảm ứng từ từng phần tử', fontsize=14)
        ax1.grid(True, alpha=0.3)
        
        # Hiển thị biểu đồ
        st.pyplot(fig1)

        fig1b, ax1b = plt.subplots(figsize=(10, 4))
        ax1b.plot(range(len(dBz_values)), dBz_values, linewidth=1.8, color="darkgreen")
        ax1b.axhline(0, color="gray", linestyle="--", linewidth=1)
        ax1b.set_xlabel("Chỉ số phần tử", fontsize=11)
        ax1b.set_ylabel("dBz (Tesla)", fontsize=11)
        ax1b.set_title("Thành phần dBz có dấu theo từng phần tử", fontsize=13)
        ax1b.grid(True, alpha=0.3)
        st.pyplot(fig1b)

        fig1c, ax1c = plt.subplots(figsize=(10, 4))
        ax1c.plot(range(len(cumulative_Bz)), cumulative_Bz, linewidth=2, color="purple")
        ax1c.set_xlabel("Số phần tử đã cộng", fontsize=11)
        ax1c.set_ylabel("Bz tích lũy (Tesla)", fontsize=11)
        ax1c.set_title("Hội tụ của Bz khi cộng dần các phần tử", fontsize=13)
        ax1c.grid(True, alpha=0.3)
        st.pyplot(fig1c)
    
    # Tab 2: Mô hình 3D tương tác
    with tab2:
        st.caption("Có thể xoay, zoom và pan trực tiếp bằng chuột.")

        # Tạo đường tròn dây dẫn trong mặt phẳng xy
        circle_angles = np.linspace(0, 2 * np.pi, 200)
        circle_x = radius * np.cos(circle_angles)
        circle_y = radius * np.sin(circle_angles)
        circle_z = np.zeros_like(circle_x)

        # Scale vector để dễ quan sát nhưng vẫn giữ hướng đúng
        vector_norm = np.linalg.norm(B_total)
        vector_scale = max(radius * 0.8, 0.02)
        if vector_norm > 0:
            vector_direction = B_total / vector_norm
        else:
            vector_direction = np.array([0.0, 0.0, 1.0])
        vector_end = point_m + vector_direction * vector_scale

        fig3d = go.Figure()

        # Dây dẫn vòng tròn
        fig3d.add_trace(
            go.Scatter3d(
                x=circle_x,
                y=circle_y,
                z=circle_z,
                mode="lines",
                name="Dây dẫn",
                line=dict(color="black", width=6),
            )
        )

        # Điểm quan sát M
        fig3d.add_trace(
            go.Scatter3d(
                x=[point_m[0]],
                y=[point_m[1]],
                z=[point_m[2]],
                mode="markers+text",
                name="Điểm M",
                marker=dict(size=6, color="blue"),
                text=["M"],
                textposition="top center",
            )
        )

        # Vector B tại điểm M
        fig3d.add_trace(
            go.Scatter3d(
                x=[point_m[0], vector_end[0]],
                y=[point_m[1], vector_end[1]],
                z=[point_m[2], vector_end[2]],
                mode="lines+markers",
                name="Hướng B tại M",
                line=dict(color="red", width=8),
                marker=dict(size=[2, 5], color="red"),
            )
        )

        # Trục z để người dùng định hướng không gian
        axis_limit = max(radius * 1.5, abs(distance) * 1.5, 0.1)
        fig3d.add_trace(
            go.Scatter3d(
                x=[0, 0],
                y=[0, 0],
                z=[-axis_limit, axis_limit],
                mode="lines",
                name="Trục z",
                line=dict(color="gray", width=3, dash="dash"),
            )
        )

        fig3d.update_layout(
            title="Mô phỏng không gian 3D của vòng dây và vector B",
            scene=dict(
                xaxis_title="X (m)",
                yaxis_title="Y (m)",
                zaxis_title="Z (m)",
                aspectmode="cube",
            ),
            margin=dict(l=0, r=0, b=0, t=40),
            legend=dict(
                orientation="v",
                yanchor="top",
                y=0.98,
                xanchor="right",
                x=0.98,
                bgcolor="rgba(255,255,255,0.7)",
            ),
        )

        st.plotly_chart(fig3d, use_container_width=True)

    # Tab 3: Đường sức từ có mũi tên trên mặt cắt x-z (y = 0)
    with tab3:
        st.caption("Mũi tên biểu diễn hướng đường sức từ trên mặt cắt x-z (tại y = 0).")

        grid_size = 17
        axis_limit_2d = max(2.0 * radius, 2.0 * abs(distance), 0.12)
        x_values = np.linspace(-axis_limit_2d, axis_limit_2d, grid_size)
        z_values = np.linspace(-axis_limit_2d, axis_limit_2d, grid_size)
        X, Z = np.meshgrid(x_values, z_values)

        Bx = np.zeros_like(X)
        Bz = np.zeros_like(Z)
        Bmag_plane = np.zeros_like(X)

        # Tính B tại từng điểm lưới bằng tổng đóng góp của các đoạn dây
        for i in range(grid_size):
            for j in range(grid_size):
                sample_point = np.array([X[i, j], 0.0, Z[i, j]])
                B_vec = compute_B_at_point(sample_point)
                Bx[i, j] = B_vec[0]
                Bz[i, j] = B_vec[2]
                Bmag_plane[i, j] = np.linalg.norm(B_vec)

        # Chuẩn hóa để độ dài mũi tên dễ nhìn, màu vẫn mang thông tin độ lớn
        eps = 1e-20
        U = Bx / (Bmag_plane + eps)
        W = Bz / (Bmag_plane + eps)

        fig_stream, ax_stream = plt.subplots(figsize=(10, 6))
        color_values = np.log10(Bmag_plane + 1e-18)
        ax_stream.streamplot(
            X,
            Z,
            U,
            W,
            color=color_values,
            cmap="plasma",
            density=1.2,
            linewidth=1.1,
            arrowsize=1.1,
        )

        # Đánh dấu vị trí tâm và hai điểm giao của vòng dây với mặt cắt x-z
        ax_stream.scatter([0], [0], color="black", s=30, label="Tâm vòng dây")
        ax_stream.scatter([-radius, radius], [0, 0], color="cyan", s=35, label="Mặt cắt vòng dây")
        ax_stream.scatter([0], [distance], color="red", s=35, label="Điểm M")

        ax_stream.set_title("Đường sức từ trên mặt cắt x-z (mũi tên thể hiện hướng B)", fontsize=13)
        ax_stream.set_xlabel("X (m)")
        ax_stream.set_ylabel("Z (m)")
        ax_stream.grid(True, alpha=0.25)
        ax_stream.axis("equal")
        ax_stream.legend(loc="upper right")

        st.pyplot(fig_stream)

    # Tab 4: Đường sức từ 3D dạng mũi tên (cone plot)
    with tab4:
        st.caption("Mô hình 3D mũi tên từ trường trong không gian. Có thể xoay/zoom/pan.")

        grid_3d = 6
        axis_limit_3d = max(1.8 * radius, 1.8 * abs(distance), 0.1)
        sample_values = np.linspace(-axis_limit_3d, axis_limit_3d, grid_3d)
        X3, Y3, Z3 = np.meshgrid(sample_values, sample_values, sample_values)

        x_flat = X3.flatten()
        y_flat = Y3.flatten()
        z_flat = Z3.flatten()
        u_flat = np.zeros_like(x_flat)
        v_flat = np.zeros_like(y_flat)
        w_flat = np.zeros_like(z_flat)
        bmag_flat = np.zeros_like(x_flat)

        # Tính B tại mỗi điểm lưới 3D
        for idx in range(x_flat.size):
            sample_point = np.array([x_flat[idx], y_flat[idx], z_flat[idx]])
            B_vec = compute_B_at_point(sample_point)
            u_flat[idx], v_flat[idx], w_flat[idx] = B_vec
            bmag_flat[idx] = np.linalg.norm(B_vec)

        # Chuẩn hóa để mũi tên dễ nhìn (hướng giữ nguyên, màu giữ độ lớn thật)
        eps = 1e-20
        u_dir = u_flat / (bmag_flat + eps)
        v_dir = v_flat / (bmag_flat + eps)
        w_dir = w_flat / (bmag_flat + eps)
        bmag_log = np.log10(bmag_flat + 1e-18)

        fig_cone = go.Figure()
        fig_cone.add_trace(
            go.Cone(
                x=x_flat,
                y=y_flat,
                z=z_flat,
                u=u_dir,
                v=v_dir,
                w=w_dir,
                colorscale="Turbo",
                cmin=np.min(bmag_log),
                cmax=np.max(bmag_log),
                colorbar=dict(title="log10(|B|)"),
                showscale=True,
                sizemode="scaled",
                sizeref=0.18,
                anchor="tail",
                opacity=0.75,
                name="Đường sức 3D",
            )
        )

        # Thêm vòng dây để tham chiếu hình học
        circle_angles_3d = np.linspace(0, 2 * np.pi, 200)
        fig_cone.add_trace(
            go.Scatter3d(
                x=radius * np.cos(circle_angles_3d),
                y=radius * np.sin(circle_angles_3d),
                z=np.zeros_like(circle_angles_3d),
                mode="lines",
                name="Dây dẫn",
                line=dict(color="black", width=6),
            )
        )

        fig_cone.update_layout(
            title="Đường sức từ 3D (mũi tên vector B trong không gian)",
            scene=dict(
                xaxis_title="X (m)",
                yaxis_title="Y (m)",
                zaxis_title="Z (m)",
                aspectmode="cube",
            ),
            margin=dict(l=0, r=0, b=0, t=40),
            legend=dict(
                orientation="v",
                yanchor="top",
                y=0.98,
                xanchor="right",
                x=0.98,
                bgcolor="rgba(255,255,255,0.7)",
            ),
        )

        st.plotly_chart(fig_cone, use_container_width=True)
    
    st.divider()
    
    # ============ THÔNG TIN CHI TIẾT ============
    st.subheader("Thông Tin Chi Tiết")
    
    # Hiển thị trong một expander để gọn gàng
    with st.expander("Xem chi tiết các tham số"):
        col_detail1, col_detail2 = st.columns(2)
        
        # Cột 1
        with col_detail1:
            st.write(f"**Cường độ dòng:** {current} A")
            st.write(f"**Bán kính vòng:** {radius} m")
            st.write(f"**Tọa độ M:** ({point_x_input}, {point_y_input}, {distance}) m")
        
        # Cột 2
        with col_detail2:
            st.write(f"**Số phần tử:** {num_elements}")
            st.write(f"**Delta góc:** {delta_angle:.6f} rad")
            st.write(f"**μ₀/4π:** {mu_0_over_4pi} T·m/A")
    
    # Hiển thị vector B đầy đủ
    with st.expander("Xem thành phần vector B"):
        st.write(f"**Bx:** {B_total[0]:.6e} Tesla")
        st.write(f"**By:** {B_total[1]:.6e} Tesla")
        st.write(f"**Bz:** {B_total[2]:.6e} Tesla")
        st.write(f"**Độ lớn B:** {B_magnitude:.6e} Tesla")

# ============ FOOTER ============
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray; font-size: 12px;'>
    Ứng dụng tính toán Định Luật Biot-Savart | Created with Streamlit
</div>
""", unsafe_allow_html=True)
