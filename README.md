# Máy Tính Định Luật Biot-Savart

Ứng dụng Streamlit tính toán cảm ứng từ từ một vòng dây dẫn theo định luật Biot-Savart.

## Cài Đặt

### Bước 1: Cài đặt các gói phụ thuộc
```bash
pip install -r requirements.txt
```

### Bước 2: Chạy ứng dụng
```bash
streamlit run app_biot_savart.py
```

Ứng dụng sẽ mở trên trình duyệt mặc định tại địa chỉ `http://localhost:8501`

## Tính Năng

- **Nhập Tham Số**: Điều chỉnh cường độ dòng, bán kính vòng, và khoảng cách
- **Tính Toán Chính Xác**: Sử dụng tích phân số để tính toán cảm ứng từ
- **Visualize Kết Quả**: 
  - Biểu đồ độ lớn cảm ứng từ từng phần tử
  - Biểu đồ vector từ trường
- **Công Thức & Thuật Toán**: Hiển thị rõ ràng trong góc phải
- **Comment Tiếng Việt**: Toàn bộ code được giải thích bằng tiếng Việt

## Công Thức Biot-Savart

$$B = \frac{\mu_0}{4\pi} \int \frac{Id\vec{l} \times \vec{r}}{r^3}$$

### Giải Thích Biến:
- **B**: Cảm ứng từ (đơn vị: Tesla)
- **μ₀**: Hằng số từ = 4π×10⁻⁷ (T·m/A)
- **I**: Cường độ dòng điện (đơn vị: A)
- **dl**: Phần tử dây dẫn vi phân
- **r**: Vectơ từ phần tử dl đến điểm khảo sát
- **r³**: Bình phương khoảng cách mũ 3/2

## Sử Dụng

1. Điều chỉnh **cường độ dòng** (Ampere)
2. Đặt **bán kính vòng** (mét)
3. Chọn **khoảng cách từ tâm** (mét) - điểm khảo sát
4. Tăng **độ chính xác** bằng cách tăng số phần tử
5. Xem kết quả trực tiếp và các biểu đồ

## Giải Thích Code

- **Phần Công Thức**: Sidebar phải hiển thị công thức và thuật toán
- **Phần Nhập Liệu**: 3 input chính + slider cho độ chính xác
- **Phần Tính Toán**: Dùng vòng lặp để tính tích chép và tích phân số
- **Phần Visualization**: 2 biểu đồ - một cho độ lớn, một cho vector
- **Phần Chi Tiết**: Expander để xem thông tin chi tiết các biến

## Yêu Cầu

- Python 3.8+
- Streamlit
- NumPy
- Matplotlib
- SciPy

## Lưu Ý

- Không sử dụng icon, toàn bộ là text
- Mỗi dòng code có comment giải thích bằng tiếng Việt
- Công thức hiển thị rõ ràng trong góc riêng
