import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "Họ tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [9, 8, 7, 9.5, 8.5, 6, 7.5, 5, 8, 9.5],
    "Giữa kỳ": [8.5, 7.5, 6.5, 9, 7, 5, 6, 4, 7.5, 9],
    "Cuối kỳ": [9, 8, 5.5, 9, 7.5, 4.5, 6.5, 4.5, 8, 8.5],
}

df = pd.DataFrame(data)
df["Tổng kết"] = 0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

st.dataframe(df)

diem_tb = df["Tổng kết"].mean()
cao_nhat = df[df["Tổng kết"] == df["Tổng kết"].max()]
thap_nhat = df[df["Tổng kết"] == df["Tổng kết"].min()]
so_dat = (df["Tổng kết"] >= 5).sum()

st.write("Điểm trung bình lớp:", round(diem_tb, 2))
st.write("Sinh viên điểm cao nhất:", cao_nhat["Họ tên"].values[0], "-", cao_nhat["Tổng kết"].values[0])
st.write("Sinh viên điểm thấp nhất:", thap_nhat["Họ tên"].values[0], "-", thap_nhat["Tổng kết"].values[0])
st.write("Số sinh viên đạt:", so_dat)

ten = st.selectbox("Chọn sinh viên:", df["Họ tên"])
sv = df[df["Họ tên"] == ten]

st.write("Chuyên cần:", sv["Chuyên cần"].values[0])
st.write("Giữa kỳ:", sv["Giữa kỳ"].values[0])
st.write("Cuối kỳ:", sv["Cuối kỳ"].values[0])
st.write("Điểm tổng kết:", sv["Tổng kết"].values[0])
st.write("Xếp loại:", sv["Xếp loại"].values[0])

fig, ax = plt.subplots()
ax.barh(df["Họ tên"], df["Tổng kết"])
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
st.pyplot(fig)

st.caption("Nguyễn Quỳnh Chi - MSSV: 051308006216")

