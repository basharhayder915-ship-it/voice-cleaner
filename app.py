import streamlit as st

st.set_page_config(
    page_title="Voice Cleaner",
    page_icon="🎙️"
)

st.title("🎙️ Voice Cleaner")
st.write("أداة معالجة الصوت وفصل الموسيقى عن الكلام.")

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
    type=["mp3", "wav", "m4a", "ogg", "mp4"],
    key="audio_upload"
)

if uploaded_file is not None:
    st.success("تم استلام الملف بنجاح ✅")
    st.write("اسم الملف:", uploaded_file.name)
    st.write("حجم الملف:", round(uploaded_file.size / 1024, 2), "KB")

    if uploaded_file.type.startswith("audio/"):
        st.audio(uploaded_file)

    elif uploaded_file.type == "video/mp4":
        st.video(uploaded_file)

else:
    st.info("لم يتم اختيار أي ملف حتى الآن.")
