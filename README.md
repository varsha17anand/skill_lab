# Campus FAQ Assistant - Prompt Engineering Lab

## Project Overview
A simple Campus FAQ Assistant that demonstrates how system instructions, user prompts, and context influence LLM responses. The application uses a SQLite knowledge base and carefully designed prompts to answer campus-related questions reliably.

## Features
1. **Add FAQ Knowledge**: Administrators can enter questions, approved answers, and categories
2. **View FAQ Records**: Display all stored FAQs with category filtering
3. **Ask a Question**: Students can ask natural-language questions with keyword matching to find relevant FAQs
4. **Prompt-Based Response Rules**: System prompts enforce answers only from retrieved FAQ content
5. **Unknown Question Handling**: Safe response when no approved answer is available

## Technology Stack
- Python 3.10+
- Streamlit
- SQLite
- Python Virtual Environment

## Installation

1. Clone or download this repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Initialize the database:
   ```bash
   python -c "from app.database import init_db; init_db()"
   ```
5. Run the application:
   ```bash
   streamlit run app/main.py
   ```

## Database
The application uses `campus_faq.db` SQLite database with the `faq` table:
- `faq_id`: Auto-increment primary key
- `question`: The FAQ question (TEXT, NOT NULL)
- `answer`: The approved answer (TEXT, NOT NULL)
- `category`: Category classification (TEXT, NOT NULL)
- `last_updated`: Date of last update (DATE, NOT NULL)

Sample categories: Admissions, Academics, Examination, Library, Placement, Facilities

## Prompt Engineering
The application uses carefully designed prompts to guide LLM behavior:

- **System Prompt**: Instructs the assistant to answer only from the knowledge base, keep answers concise, and state when information is unavailable
- **Requirement Prompt**: Defines the system requirements and design approach
- **Database Prompt**: Guides the database schema and sample data design
- **Application Prompt**: Describes the application features and workflow

## Running the Application

```bash
streamlit run app/main.py
```

The application will be available at `http://localhost:8501`

## Screenshots Required for Submission
1. Application running successfully
2. FAQ records added successfully
3. Main feature working with sample input
4. Output/agent execution result
5. Validation, error handling, or approval flow

## Submission Guidelines
1. Maintain all prompts used during development
2. Include this README.md and requirements.txt
3. Do not upload API keys, passwords, or other secrets
4. Include sample data setup script
5. Include screenshots demonstrating all required features
6. Be prepared to explain prompts, code flow, database design, and test cases