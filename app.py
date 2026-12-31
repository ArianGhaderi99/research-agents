import streamlit as st

from graph import graph

st.set_page_config(page_title="تیم تحقیق هوشمند", page_icon="🔎", layout="centered")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;700&display=swap');
    html, body, .stApp, .stMarkdown, textarea, input, button, label {
        font-family: 'Vazirmatn', Tahoma, sans-serif !important;
        direction: rtl;
        text-align: right;
    }
    h1, h2, h3 { text-align: center; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🔎 تیم تحقیق و گزارش‌نویسی هوشمند")
st.caption("موضوعت را بنویس؛ محقق، تحلیل‌گر، نویسنده و ناظر برایت گزارش آماده می‌کنند.")

topic = st.text_input("موضوع گزارش", placeholder="مثلاً: تاثیر هوش مصنوعی بر بازار کار")

if st.button("شروع کن 🚀", use_container_width=True) and topic.strip():
    state = {
        "topic": topic,
        "research": "",
        "analysis": "",
        "report": "",
        "feedback": "",
        "approved": False,
        "writes": 0,
    }

    with st.status("تیم در حال کار است...", expanded=True) as status:
        for update in graph.stream(state, stream_mode="updates"):
            for node, values in update.items():
                state.update(values)
                if node == "researcher":
                    st.write("🔎 محقق اطلاعات را جمع‌آوری کرد")
                elif node == "analyst":
                    st.write("📊 تحلیل‌گر تحلیل را انجام داد")
                elif node == "writer":
                    st.write(f"✍️ نویسنده گزارش را نوشت (نسخه‌ی {state['writes']})")
                elif node == "reviewer":
                    if values["approved"]:
                        st.write("✅ ناظر گزارش را تأیید کرد")
                    else:
                        st.write("🔁 ناظر ایراد پیدا کرد؛ گزارش بازنویسی می‌شود")
        status.update(label="گزارش آماده شد ✅", state="complete")

    tab1, tab2, tab3, tab4 = st.tabs(
        ["📄 گزارش نهایی", "✅ نظر ناظر", "📊 تحلیل", "🔎 تحقیق"]
    )
    with tab1:
        st.markdown(state["report"])
    with tab2:
        st.markdown(state["feedback"])
    with tab3:
        st.markdown(state["analysis"])
    with tab4:
        st.markdown(state["research"])