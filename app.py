import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Cấu hình trang web rộng rãi
st.set_page_config(page_title="Hệ Thống Quản Lý Điểm", layout="wide")

st.title("📊 HỆ THỐNG QUẢN LÝ & THỐNG KÊ ĐIỂM SINH VIÊN")
st.markdown("---")

# Khởi tạo dữ liệu
danh_sach_sv = [
    ('Bảo', 8.5, 8.0, 8.5),
    ('Châu', 7.0, 6.5, 7.0),
    ('Đạt', 9.0, 8.5, 9.0),
    ('Giang', 6.5, 5.5, 6.0),
    ('Huy', 8.0, 7.5, 8.0),
    ('Khánh', 9.5, 9.0, 9.5),
    ('Linh', 7.5, 7.0, 7.5),
    ('My', 5.5, 5.0, 4.5),
    ('Nghĩa', 8.5, 8.0, 7.5),
    ('Tâm', 9.0, 8.5, 8.5)
]

bang_diem = pd.DataFrame(danh_sach_sv, columns=['Sinh viên', 'Chuyên cần', 'Giữa kỳ', 'Cuối kỳ'])
bang_diem['Tổng kết'] = (bang_diem['Chuyên cần'] * 0.2 + bang_diem['Giữa kỳ'] * 0.3 + bang_diem['Cuối kỳ'] * 0.5).round(2)

dieu_kien = [
    bang_diem['Tổng kết'] >= 8.5,
    bang_diem['Tổng kết'] >= 7.0,
    bang_diem['Tổng kết'] >= 5.0
]
bang_diem['Xếp loại'] = np.select(dieu_kien, ['Giỏi', 'Khá', 'Trung bình'], default='Yếu')

# Thanh bên trái (Sidebar) để tra cứu từng sinh viên
st.sidebar.header("🔍 Tra cứu cá nhân")
ten_chon = st.sidebar.selectbox("Chọn tên sinh viên:", bang_diem['Sinh viên'])
du_lieu_sv = bang_diem[bang_diem['Sinh viên'] == ten_chon].iloc[0]

st.sidebar.markdown(f"### Hồ sơ: **{ten_chon}**")
st.sidebar.write(f"- Chuyên cần: **{du_lieu_sv['Chuyên cần']}**")
st.sidebar.write(f"- Giữa kỳ: **{du_lieu_sv['Giữa kỳ']}**")
st.sidebar.write(f"- Cuối kỳ: **{du_lieu_sv['Cuối kỳ']}**")
st.sidebar.info(f"**Tổng kết:** {du_lieu_sv['Tổng kết']} ({du_lieu_sv['Xếp loại']})")

# Hiển thị các chỉ số thống kê tổng quan ở trên cùng
st.subheader("📌 Thống kê tổng quan lớp học")
tb_lop = bang_diem['Tổng kết'].mean()
sv_max = bang_diem.sort_values(by='Tổng kết', ascending=False).iloc[0]
sv_min = bang_diem.sort_values(by='Tổng kết', ascending=True).iloc[0]
so_dat = len(bang_diem.query('`Tổng kết` >= 5.0'))

m1, m2, m3, m4 = st.columns(4)
m1.metric("Điểm TB cả lớp", f"{tb_lop:.2f}")
m2.metric("Điểm cao nhất", f"{sv_max['Tổng kết']} ({sv_max['Sinh viên']})")
m3.metric("Điểm thấp nhất", f"{sv_min['Tổng kết']} ({sv_min['Sinh viên']})")
m4.metric("Sinh viên đạt", f"{so_dat} / {len(bang_diem)}")

# Chia 2 cột hiển thị Bảng điểm và Biểu đồ song song
col_left, col_right = st.columns([1.1, 1.2])

with col_left:
    st.subheader("📋 Bảng điểm chi tiết")
    st.dataframe(bang_diem, use_container_width=True, hide_index=True)

with col_right:
    st.subheader("📈 Biểu đồ điểm tổng kết")
    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(bang_diem['Sinh viên'], bang_diem['Tổng kết'], color='#20B2AA', width=0.55)
    for bar in bars:
        yval = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, yval + 0.15, f"{yval:.2f}", ha='center', fontsize=9)
    ax.set_ylabel("Điểm tổng kết")
    ax.set_ylim(0, 10.5)
    ax.grid(axis='y', linestyle=':', alpha=0.6)
    st.pyplot(fig)

# Thông tin sinh viên thực hiện ở cuối trang
st.markdown("---")
st.caption("Sinh viên thực hiện: Mai Đức Trí - MSSV:051208012337")
