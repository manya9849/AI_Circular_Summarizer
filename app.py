import streamlit as st
from google import genai

# Page configuration
st.set_page_config(
    page_title="AI Academic Circular Summarizer",
    page_icon="📚",
    layout="wide"
)

# Custom CSS for colorful UI
st.markdown("""
<style>

body {
    background-color: #f6f9ff;
}

.main-title {
    font-size:40px;
    font-weight:bold;
    color:#4A6CF7;
    text-align:center;
}

.sub-title {
    text-align:center;
    color:#555;
}

.stButton>button {
    background-color:#4A6CF7;
    color:white;
    font-size:18px;
    border-radius:10px;
    padding:10px 20px;
}

.result-box {
    background-color:#ffffff;
    padding:20px;
    border-radius:12px;
    border:1px solid #ddd;
}

</style>
""", unsafe_allow_html=True)


# Title
st.markdown('<p class="main-title">📚 AI Academic Circular Summarizer</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Paste any academic circular and get instant structured summaries</p>', unsafe_allow_html=True)

st.divider()

# Sidebar
st.sidebar.header("⚙ Settings")

api_key = st.sidebar.text_input("Gemini API Key", type="password")

audience = st.sidebar.selectbox(
    "Select Audience",
    ["Students", "Faculty", "Parents"]
)

summary_length = st.sidebar.selectbox(
    "Summary Length",
    ["Short", "Medium"]
)

# Main input area
circular_text = st.text_area(
    "📄 Paste Academic Circular",
    height=250,
    placeholder="Paste the circular here..."
)

generate = st.button("✨ Generate Summary")


# Generate response
if generate:

    if not api_key:
        st.error("Please enter your Gemini API key.")
    elif not circular_text:
        st.error("Please paste the circular.")
    else:

        with st.spinner("Analyzing circular... 🤖"):

            client = genai.Client(api_key=api_key)

            prompt = f"""
You are an academic assistant.

Analyze the following academic circular.

Circular:
{circular_text}

Audience:
{audience}

Summary Length:
{summary_length}

Instructions:
1 Summarize clearly
2 Extract deadlines
3 Extract student actions

Output format:

SUMMARY
- bullet points

IMPORTANT DEADLINES
- date : event

STUDENT ACTIONS
- actions required
"""

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

        st.success("Summary Generated!")

        st.markdown("### 📑 Output")

        st.markdown(f"""
        <div class="result-box">
        {response.text}
        </div>
        """, unsafe_allow_html=True)

st.divider()

st.caption("Built with ❤️ using Streamlit + Gemini AI")