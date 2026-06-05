import streamlit as st

st.title("Đánh giá chất lượng Prompt")

prompt = st.text_area("Nhập Prompt")

if st.button("Đánh giá"):

    score = 0

    if "lớp" in prompt:
        score += 20

    if "ví dụ" in prompt:
        score += 20

    if "giải thích" in prompt:
        score += 20

    if "từng bước" in prompt:
        score += 20

    if len(prompt.split()) > 10:
        score += 20

    st.metric("Điểm chất lượng", f"{score}/100")
