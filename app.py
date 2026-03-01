import streamlit as st

st.set_page_config(page_title="Chatbot Hướng nghiệp", page_icon="🎓")
st.title("🎓 Trợ lý Hướng nghiệp Future Guide")

with st.sidebar:
    st.header("Thông tin nhóm")
    st.write("Nhóm: Cẩm Phả 6")
    st.write("Thành viên: Thế Anh & Hoàng Anh")

st.info("Chào bạn! Hãy trả lời 3 câu hỏi nhanh để AI tư vấn ngành nghề phù hợp nhé.")

# Kịch bản khảo sát
q1 = st.selectbox("1. Bạn thích làm việc với gì nhất?", ["Máy tính & Công nghệ", "Con người & Giao tiếp", "Hình ảnh & Sáng tạo"])
q2 = st.selectbox("2. Môn học bạn tự tin nhất?", ["Toán & Tin học", "Ngữ văn & Ngoại ngữ", "Vẽ & Thiết kế"])
q3 = st.selectbox("3. Bạn muốn làm việc ở đâu?", ["Văn phòng hiện đại", "Sự kiện, thực tế ngoài trời", "Studio sáng tạo"])

if st.button("Xem kết quả tư vấn"):
    # Logic phân loại đơn giản
    if "Máy tính" in q1 or "Toán" in q2:
        st.success("🎯 Gợi ý: Bạn rất phù hợp với ngành **Công nghệ thông tin** hoặc **AI**!")
    elif "Con người" in q1 or "Văn" in q2:
        st.success("🎯 Gợi ý: Bạn có tố chất làm **Marketing** hoặc **Quản trị kinh doanh**!")
    else:
        st.success("🎯 Gợi ý: Ngành **Thiết kế đồ họa** hoặc **Truyền thông** là dành cho bạn!")
