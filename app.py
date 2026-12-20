import streamlit as st

st.set_page_config(
    page_title="Voice Cleaner",
    page_icon="🎙️"
)

st.title("🎙️ Voice Cleaner")
st.write("أداة مجانية لمعالجة الصوت وفصل الموسيقى عن الكلام.")

service = st.selectbox(
    "اختاري الخدمة:",
    [
        "إزالة الموسيقى من الصوت",
        "عزل الصوت البشري",
        "تحويل الصوت إلى نص"
    ]
)

uploaded_file = st.file_uploader(
    "ارفعي الملف الصوتي",
    type=["mp3", "wav", "m4a", "ogg", "mp4"]
)

if uploaded_file:
    st.success("تم رفع الملف بنجاح ✅")
    st.audio(uploaded_file)
    st.info("سيتم تفعيل المعالجة في الخطوة القادمة.")
