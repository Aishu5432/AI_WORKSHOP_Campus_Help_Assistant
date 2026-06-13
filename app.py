import streamlit as st

from agent import agent
from memory import save_message
from memory import get_history

st.set_page_config(
    page_title="Campus Help Assistant",
    page_icon="🎓",
    layout="wide"
)

# CSS

st.markdown("""
<style>

.stApp {
    background-color: #0f172a;
}

.main-header {
    background: linear-gradient(90deg,#1e3a8a,#2563eb);
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    color: white;
    margin-bottom: 20px;
}

.metric-card {
    background-color: #1e293b;
    padding: 15px;
    border-radius: 12px;
    color: white;
}

.block-container {
    padding-top: 2rem;
}

h1, h2, h3 {
    color: white !important;
}

label {
    color: white !important;
}

</style>
""", unsafe_allow_html=True)

# Session State

if "answer" not in st.session_state:
    st.session_state["answer"] = ""

# Header

st.markdown("""
<div class="main-header">
<h1>🎓 Campus Help Assistant</h1>
<h4>University Information & Student Support System</h4>
</div>
""", unsafe_allow_html=True)

# Metrics

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Documents",
        "4"
    )

with col2:
    st.metric(
        "Framework",
        "LangGraph"
    )

with col3:
    st.metric(
        "Vector Database",
        "ChromaDB"
    )

st.divider()

# Sidebar

with st.sidebar:

    st.title("Campus Services")

    st.info("""
Available Information

• Attendance Policy

• Hostel Rules

• Library Services

• Examination Rules
""")

    st.success("""
Sample Questions

What is minimum attendance?

What is exam fee?

What are library timings?

What is hostel entry time?
""")

# Query Section

st.subheader("Ask Your Question")

question = st.text_input(
    "Enter your query"
)

if st.button(
    "Submit Query",
    use_container_width=True
):

    if question.strip() == "":

        st.warning(
            "Please enter a question."
        )

    else:

        with st.spinner(
            "Searching university documents..."
        ):

            result = agent.invoke(
                {
                    "question": question
                }
            )

            answer = result["answer"]

            st.session_state["answer"] = answer

            save_message(
                "user",
                question
            )

            save_message(
                "assistant",
                answer
            )

st.divider()

# Response

if st.session_state["answer"]:

    st.subheader("Response")

    st.success(
        st.session_state["answer"]
    )

st.divider()

# Conversation History

st.subheader("Conversation History")

history = get_history()

if len(history) == 0:

    st.info(
        "No conversation history available."
    )

else:

    for item in history:

        if item["role"] == "user":

            st.info(
                f"Question: {item['message']}"
            )

        else:

            st.success(
                f"Answer: {item['message']}"
            )