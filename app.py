import streamlit as st

st.set_page_config(
    page_title="Voice Cleaner",
    page_icon="🎙️"
)

st.title("🎙️ Voice Cleaner")
st.write("أداة لمعالجة الصوت وفصل الموسيقى عن الكلام.")

service = st.selectbox(
    "اختاري الخدمة:",
    [
        "إزالة الموسيقى من الصوت",
        "عزل الصوت البشري",
        "تحويل الصوت إلى نص"
    ]
)

uploaded_file = st.file_uploader(
    "ارفعي الملف الصوتي أو الفيديو"
)

if uploaded_file is not None:
    st.success("تم رفع الملف بنجاح!")

    st.write("اسم الملف:", uploaded_file.name)

    st.write(
        "حجم الملف:",
        round(uploaded_file.size / 1024, 2),
        "KB"
    )

    if uploaded_file.type.startswith("audio/"):
        st.audio(uploaded_file)

    elif uploaded_file.type.startswith("video/"):
        st.video(uploaded_file)

else:
    st.info("بانتظار رفع الملف.")
