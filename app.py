import streamlit as st

st.title("AI Agent - فعالیت‌های روزانه")

st.write("این ایجنت با دو سؤال ساده تصمیم می‌گیرد چه کاری انجام بدهی.")

# سوالات جدید: فعالیت روزانه
study = st.selectbox(
    "آیا امروز باید درس بخونی؟",
    ["بله", "خیر"]
)

energy = st.selectbox(
    "آیا الان انرژی داری؟",
    ["زیاد", "کم"]
)

if st.button("تصمیم بگیر"):
    if study == "بله" and energy == "زیاد":
        st.success("الان بهترین زمان برای درس خوندنه ")
    elif study == "بله" and energy == "کم":
        st.warning("کمی استراحت کن بعد درس بخون ")
    elif study == "خیر" and energy == "زیاد":
        st.info("می‌تونی تفریح کنی ")
    else:  # study == "خیر" and energy == "کم"
        st.info("استراحت کن تا انرژی بگیری ")
