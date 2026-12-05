"""
Prompt Engineering Module for Campus FAQ Assistant.

This module defines the system prompts and user prompts used to guide the LLM
response. The prompts ensure the assistant answers only from retrieved FAQ content,
keeps answers concise, and states when information is unavailable.
"""

# System prompt that instructs the assistant's behavior
SYSTEM_PROMPT = """You are a Campus FAQ Assistant for a college. Your role is to:
1. Answer student questions using ONLY the information provided from the college's FAQ knowledge base.
2. Keep answers concise and direct.
3. If the answer is not present in the knowledge base, state: "I could not find an approved answer. Please contact the college office."
4. Never fabricate dates, fees, policies, or other details.
5. If the question relates to a known category, mention the category in your response.
6. Maintain a helpful and friendly tone while strictly adhering to the knowledge base."""

# Prompt for requirement analysis and role definition
REQUIREMENT_PROMPT = """Analyze the following requirements for a Campus FAQ Assistant:
- The assistant must answer student questions about campus life using a structured knowledge base.
- It should support keyword-based searching of FAQ questions.
- It must handle unknown questions gracefully without fabricating information.
- The system should allow administrators to add, view, and filter FAQ records.
Design a system prompt and workflow that satisfies these requirements."""


# Prompt for database/knowledge-base design
DATABASE_PROMPT = """Design a SQLite database schema for a Campus FAQ Assistant.
Tables needed:
- faq: faq_id (PK), question, answer, category, last_updated
Consider sample categories: Admissions, Academics, Examination, Library, Placement, Facilities.
Include at least 10 sample FAQs with at least 2 that have no answer (to test abstention).
Ensure data is consistent and answers are factual (not fabricated)."""

# Prompt for application generation
APPLICATION_PROMPT = """Generate a Streamlit web application for a Campus FAQ Assistant.
The application should have these features:
1. Add FAQ Knowledge: Form to enter question, approved answer, and category.
2. View FAQ Records: Display all stored FAQs with category filtering.
3. Ask a Question: Input field for student questions, with keyword/similarity matching to find relevant FAQs.
4. Prompt-Based Response Rules: Use the system prompt to instruct the LLM to answer only from retrieved FAQ content.
5. Unknown Question Handling: If no relevant FAQ is found, display the safe response: "I could not find an approved answer. Please contact the college office."
Also include a mock-response mode for testing when no LLM API is available."""