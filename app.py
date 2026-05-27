import streamlit as st
from prompts import PROMPTS
from evaluate import run_prompt, evaluate_all

# Page config
st.set_page_config(page_title="Legal Prompt Library", page_icon="⚖️", layout="wide")
st.title("⚖️ Legal Document Prompt Library")
st.caption("A structured library of prompts for legal document analysis")

# Sidebar - prompt selector
st.sidebar.title("Select Mode")
mode = st.sidebar.radio("", ["Try a Prompt", "Evaluate All Prompts"])

# Sample legal text for testing
SAMPLE_TEXT = """
SERVICE AGREEMENT

This Service Agreement ("Agreement") is entered into as of January 1, 2025, 
between ABC Company ("Client") and XYZ Consulting ("Service Provider").

1. SERVICES
Service Provider agrees to provide software development services to Client 
for a period of 12 months.

2. PAYMENT
Client agrees to pay Service Provider $5,000 per month, due on the 1st of 
each month. Late payments incur a 5% penalty after 10 days.

3. TERMINATION
Either party may terminate this agreement with 30 days written notice. 
Client must pay for all work completed up to termination date.

4. CONFIDENTIALITY
Service Provider agrees to keep all client information strictly confidential 
and not disclose to any third party.

5. LIABILITY
Service Provider's liability is limited to the total amount paid in the 
previous 3 months.
"""

# ── MODE 1: Try a single prompt ──────────────────────────────────────────────
if mode == "Try a Prompt":
    st.header("Try a Prompt")

    # Prompt selector
    prompt_names = [p["name"] for p in PROMPTS]
    selected_name = st.selectbox("Choose a prompt", prompt_names)
    selected_prompt = next(p for p in PROMPTS if p["name"] == selected_name)

    # Show description
    st.info(f"📌 {selected_prompt['description']}")

    # Show system prompt in expander
    with st.expander("🔧 View System Prompt"):
        st.code(selected_prompt["system"], language="text")

    # Text input
    st.subheader("Input Document")
    user_text = st.text_area(
        "Paste your legal text here or use the sample",
        value=SAMPLE_TEXT,
        height=250
    )

    # Run button
    if st.button("▶ Run Prompt", type="primary"):
        with st.spinner("Claude is analyzing..."):
            response = run_prompt(selected_prompt, user_text)

        st.subheader("Claude's Response")
        st.markdown(response)

# ── MODE 2: Evaluate all prompts ─────────────────────────────────────────────
elif mode == "Evaluate All Prompts":
    st.header("Evaluate All Prompts")
    st.write("Run all prompts against a document and score them based on keywords.")

    # Text input
    user_text = st.text_area(
        "Paste your legal text here or use the sample",
        value=SAMPLE_TEXT,
        height=200
    )

    # Keywords input
    keywords_input = st.text_input(
        "Expected keywords (comma separated)",
        value="payment, termination, confidentiality, liability, penalty"
    )
    expected_keywords = [kw.strip() for kw in keywords_input.split(",")]

    # Run evaluation
    if st.button("▶ Evaluate All Prompts", type="primary"):
        with st.spinner("Running all prompts... this may take a moment"):
            df = evaluate_all(user_text, expected_keywords)

        st.subheader("📊 Results")
        st.dataframe(df[["Prompt Name", "Score (%)", "Keywords Found", "Keywords Missed"]], 
                     use_container_width=True)

        # Show individual responses
        st.subheader("📄 Individual Responses")
        for _, row in df.iterrows():
            with st.expander(f"{row['Prompt Name']} — Score: {row['Score (%)']}%"):
                st.markdown(row["Response"])