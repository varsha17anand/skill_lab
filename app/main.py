import streamlit as st
import os
from database import init_db, add_faq, get_all_faqs, get_faqs_by_keyword
from prompt_engineering import SYSTEM_PROMPT, REQUIREMENT_PROMPT, DATABASE_PROMPT, APPLICATION_PROMPT

# Page configuration
st.set_page_config(page_title="Campus FAQ Assistant", page_icon="🎓", layout="wide")

# Initialize the database
init_db()

# Session state initialization
if "messages" not in st.session_state:
    st.session_state.messages = []
if "selected_category" not in st.session_state:
    st.session_state.selected_category = "All"

st.title("🎓 Campus FAQ Assistant")
st.markdown("*Ask questions about campus life and get answers from the official FAQ knowledge base*")

# Sidebar for admin functions
st.sidebar.header("Admin Panel")
st.sidebar.markdown("### Manage FAQ Knowledge Base")

with st.sidebar.form(key="add_faq_form", clear_on_submit=False):
    new_question = st.text_input("Question")
    new_answer = st.text_area("Approved Answer")
    new_category = st.selectbox(
        "Category",
        ["Admissions", "Academics", "Examination", "Library", "Placement", "Facilities"],
    )
    submit_button = st.form_submit_button(label="Add FAQ")

if submit_button and new_question and new_answer:
    add_faq(new_question, new_answer, new_category)
    st.sidebar.success("FAQ added successfully!")
    st.rerun()

# Feature 2: View FAQ Records
st.sidebar.markdown("### View FAQ Records")
available_categories = ["All"] + [
    "Admissions",
    "Academics",
    "Examination",
    "Library",
    "Placement",
    "Facilities",
]
selected_category = st.sidebar.radio("Filter by Category", available_categories, index=0)
st.session_state.selected_category = selected_category

if st.sidebar.button("Refresh FAQ List"):
    st.rerun()

# Main area - Ask a Question
st.header("Ask a Question")
user_question = st.text_input("Enter your question:", placeholder="e.g., What are the library timoms?")

if st.button("Get Answer") and user_question:
    # Search for relevant FAQs using keyword matching
    with st.spinner("Searching FAQ knowledge base..."):
        faqs = get_faqs_by_keyword(user_question)
    
    if faqs:
        # Use the first matching FAQ
        matching_question, matching_answer, matching_category = faqs[0]
        # Generate response using system prompt
        response = f"{SYSTEM_PROMPT}\n\nQuestion: {user_question}\n\nBased on the FAQ knowledge base:\n{matching_answer}"
        st.success("Answer:")
        st.write(response)
        
        # Show source info
        st.caption(f"Source Category: {matching_category}")
    else:
        # No relevant FAQ found - safe response
        st.info("I could not find an approved answer. Please contact the college office.")

# Display FAQ records
st.sidebar.markdown("### FAQ Records")
category_filter = "" if st.session_state.selected_category == "All" else f"WHERE category = '{st.session_state.selected_category}'"
faqs = get_all_faqs(category="" if st.session_state.selected_category == "All" else st.session_state.selected_category)

with st.sidebar.expander("View All FAQs", expanded=False):
    if faqs:
        for q, a, c in faqs:
            st.write(f"**Q:** {q}")
            st.write(f"**Category:** {c}")
            st.write("---")
    else:
        st.write("No FAQs found.")

# Prompt demonstration area
with st.sidebar.expander("Prompt Library", expanded=False):
    st.markdown("**System Prompt:**")
    st.code(SYSTEM_PROMPT, language="text")
    st.markdown("**Requirement Prompt:**")
    st.code(REQUIREMENT_PROMPT, language="text")
    st.markdown("**Database Prompt:**")
    st.code(DATABASE_PROMPT, language="text")
    st.markdown("**Application Prompt:**")
    st.code(APPLICATION_PROMPT, language="text")

# Footer
st.sidebar.markdown("---")
st.sidebar.caption("Campus FAQ Assistant - Prompt Engineering Lab")