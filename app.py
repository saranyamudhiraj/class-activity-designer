import streamlit as st
from ai_generator import generate_activity
from export_files import export_word, export_ppt
from image_generator import generate_image
from pathlib import Path
st.set_page_config(
    page_title="Class Activity Designer",
    page_icon="🎓",
    layout="wide"
)
st.markdown("""
<style>

[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] ul,
[data-testid="stMarkdownContainer"] ol,
[data-testid="stMarkdownContainer"] strong,
[data-testid="stMarkdownContainer"] em,
[data-testid="stMarkdownContainer"] blockquote,
[data-testid="stMarkdownContainer"] td,
[data-testid="stMarkdownContainer"] th {
    color: #172554 !important;
}

[data-testid="stMarkdownContainer"] li::marker {
    color: #172554 !important;
}

</style>
""", unsafe_allow_html=True)
logo_path = Path(__file__).parent / "logo.png"

st.markdown("""
<style>
.stDownloadButton > button {
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 12px 25px;
    font-weight: bold;
    width: 100%;
}

.stDownloadButton > button p {
    color: white !important;
}

.stButton > button p {
    color: white !important;
}

[data-testid="stAlert"] p {
    color: inherit !important;
}
.stApp {
    background: linear-gradient(135deg, #e0f2fe, #ede9fe);
}

h1, h2, h3, p, label {
    color: #172554 !important;
}

[data-testid="stSidebar"] {
    background-color: #ddd6fe;
}

.stButton > button {
    background-color: #6d28d9;
    color: white;
    border-radius: 12px;
    width: 100%;
    padding: 12px;
    font-weight: bold;
}

.card {
    padding: 25px 10px;
    border-radius: 15px;
    text-align: center;
    color: #172554;
    font-weight: bold;
    margin-bottom: 15px;
    box-shadow: 0 4px 10px #00000015;
}
</style>
}
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.image(str(logo_path), width=180)
st.sidebar.title("🎓 Class Activity Designer")
st.sidebar.caption("Powered by Generative AI")

menu = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Create Activity", "Bloom's Taxonomy"]
)

if menu == "Dashboard":
    st.image(str(logo_path), width=200)
    st.title("🎓 Class Activity Designer using GenAI")
    st.write("Empowering Teachers, Inspiring Learners with AI")
    st.markdown("---")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("🎓 Class Levels", "12")
    c2.metric("✨ AI Features", "6")
    c3.metric("⏱️ Activity Time", "10 Min")
    c4.metric("📁 Export Formats", "2")

    st.markdown("---")
    st.subheader("Our Features")

    features = [
        ("💡 Local Analogy", "#ddd6fe"),
        ("🌍 Real-Life Example", "#bae6fd"),
        ("⏱️ 10-Minute Activity", "#bbf7d0"),
        ("📋 Board Plan", "#fed7aa"),
        ("❓ Check Questions", "#fbcfe8"),
        ("🖼️ Explanatory Image", "#bfdbfe")
    ]

    for row in range(0, 6, 3):
        cols = st.columns(3)

        for col, (name, color) in zip(
            cols, features[row:row+3]
        ):
            col.markdown(
                f'<div class="card" style="background:{color}">'
                f'{name}</div>',
                unsafe_allow_html=True
            )

    st.info("Select Create Activity from the sidebar to begin.")

elif menu == "Create Activity":

    st.title("✨ Create Classroom Activity")

    col1, col2 = st.columns(2)

    with col1:
        topic = st.text_input(
            "Enter Topic",
            placeholder="Example: Water Cycle"
        )

        subject = st.text_input(
            "Subject",
            placeholder="Example: Science"
        )

    with col2:
        class_level = st.selectbox(
            "Class Level",
            [f"Class {i}" for i in range(1, 13)]
        )

        language = st.selectbox(
            "Preferred Language",
            ["English", "Telugu", "Hindi"]
        )

        if st.button("✨ Generate Activity"):
         if topic.strip():
            with st.spinner("AI is generating your activity..."):
                try:
                    result = generate_activity(
                        topic,
                        class_level,
                        subject,
                        language
                    )

                    st.session_state["activity"] = result

                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please enter a topic.")

    if "activity" in st.session_state:
        st.markdown(st.session_state["activity"])
        st.divider()
        st.success("Activity generated successfully!")
        st.header("📚 Generated Classroom Activity")
        st.markdown(st.session_state["activity"])
        st.subheader("🖼️ AI Explanatory Image")

        if st.button("Generate Explanatory Image"):

            with st.spinner("AI is creating your image..."):

                try:
                    image_prompt = f"""
                    Create a clear educational illustration
                    based on the following classroom material.

                    {st.session_state["activity"]}

                    Use colourful illustrations, accurate
                    labels and a school textbook style.
                    """

                    st.session_state["image"] = generate_image(
                        image_prompt
                    )

                except Exception as e:
                    st.error(f"Image generation failed: {e}")

        if "image" in st.session_state:
            st.image(
                st.session_state["image"],
                caption="AI Generated Educational Image"
            )

            st.download_button(
                "📥 Download Image",
                data=st.session_state["image"],
                file_name="educational_image.png",
                mime="image/png"
            )
        

        d1, d2 = st.columns(2)
        st.subheader("📥 Download Classroom Activity")

        d1, d2 = st.columns(2)

        with d1:
            st.download_button(
                label="📄 Download Word",
                data=export_word(
                    st.session_state["activity"],
                    st.session_state.get("image")
                ),
                file_name="Classroom_Activity.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )

        with d2:
            st.download_button(
                label="📊 Download PowerPoint",
                data=export_ppt(
                    st.session_state["activity"],
                    st.session_state.get("image")
                ),
                file_name="Classroom_Activity.pptx",
                mime="application/vnd.openxmlformats-officedocument.presentationml.presentation"
            )
    
elif menu == "Bloom's Taxonomy":

    st.title("📚 Bloom's Taxonomy")

    st.write(
        "A framework that helps teachers develop "
        "students' learning and thinking skills."
    )

    levels = [
        ("6. Create", "Design something new", "#f9a8d4"),
        ("5. Evaluate", "Judge and justify", "#c4b5fd"),
        ("4. Analyze", "Compare and examine", "#93c5fd"),
        ("3. Apply", "Use knowledge", "#86efac"),
        ("2. Understand", "Explain concepts", "#fde68a"),
        ("1. Remember", "Recall information", "#fdba74")
    ]

    for title, description, color in levels:

        st.markdown(
            f"""
            <div style="
                background:{color};
                padding:22px;
                border-radius:15px;
                margin-bottom:15px;
                text-align:center;
                color:#172554;
                box-shadow:0 4px 8px #00000015;
            ">
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.success(
        "Bloom's Taxonomy helps teachers create "
        "effective classroom activities."
    )