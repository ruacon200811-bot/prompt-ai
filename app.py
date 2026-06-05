import streamlit as st

st.title("Đánh giá chất lượng Prompt học tập")

prompt = st.text_area("Nhập Prompt")

if st.button("Đánh giá"):

    score = 0
    suggestions = []

    # Tiêu chí 1
    if "lớp" in prompt:
        score += 20
    else:
        suggestions.append(
            "Nên thêm đối tượng học (ví dụ: học sinh lớp 10)"
        )

    # Tiêu chí 2
    if "ví dụ" in prompt:
        score += 20
    else:
        suggestions.append(
            "Nên yêu cầu ví dụ minh họa"
        )

    # Tiêu chí 3
    if "giải thích" in prompt:
        score += 20
    else:
        suggestions.append(
            "Nên nêu rõ yêu cầu như: giải thích, phân tích, tóm tắt..."
        )

    # Tiêu chí 4
    if "từng bước" in prompt:
        score += 20
    else:
        suggestions.append(
            "Nên yêu cầu AI trình bày từng bước"
        )

    # Tiêu chí 5
    if len(prompt.split()) > 10:
        score += 20
    else:
        suggestions.append(
            "Prompt quá ngắn, nên mô tả chi tiết hơn"
        )

    # Hiển thị điểm
    st.metric("Điểm chất lượng", f"{score}/100")

    # Hiển thị nhận xét
    if score >= 80:
        st.success("Prompt rất tốt!")
    elif score >= 60:
        st.info("Prompt khá tốt, có thể cải thiện thêm.")
    else:
        st.error("Prompt còn nhiều điểm cần bổ sung.")

    # Hiển thị gợi ý
    st.subheader("Gợi ý cải thiện")

    for s in suggestions:
        st.warning(s)
