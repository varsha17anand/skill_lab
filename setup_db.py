import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))
from database import init_db, add_faq
from datetime import datetime

# Initialize the database
init_db()

# Sample test data - at least 10 FAQs across categories
# Include at least 2 questions without answers to test the abstention feature
sample_faqs = [
    # Admissions
    ("What are the admission requirements for Computer Science?",
     "Admission requirements for Computer Science include a high school diploma with mathematics, minimum 60% marks, and valid JEE Main score.",
     "Admissions"),
    ("When is the application deadline for B.Tech?",
     "The application deadline for B.Tech is typically June 30th each year. Please check the official website for exact dates.",
     "Admissions"),
    # Academics
    ("What is the course structure for B.Sc. Physics?",
     "The B.Sc. Physics course structure includes classical mechanics, thermodynamics, electromagnetism, and quantum mechanics across 6 semesters.",
     "Academics"),
    ("How many credits are required to graduate?",
     "A minimum of 120 credits are required to graduate with a bachelor's degree. Consult your academic advisor for specific requirements.",
     "Academics"),
    # Examination
    ("When will the exam results be declared?",
     "Exam results are typically declared within 4-6 weeks after the last examination paper. Check the university portal for updates.",
     "Examination"),
    ("What is the re-evaluation process?",
     "The re-evaluation process application window opens 10 days after result declaration. A fee of Rs. 500 per subject is required.",
     "Examination"),
    # Library
    ("What are the library working hours?",
     "The library is open from 8:00 AM to 10:00 PM on weekdays and 9:00 AM to 6:00 PM on weekends during semester.",
     "Library"),
    ("Can I reserve books online?",
     "Book reservation is available through the library portal. Login with your student ID to reserve and collect books.",
     "Library"),
    # Placement
    ("When is the placement season?",
     "Placement season typically occurs during the final semester, usually between November and February.",
     "Placement"),
    ("What companies visit the campus for placements?",
     "Placement company visits vary by year. Check the placement cell portal for the current year's recruiter list.",
     "Placement"),
    # Facilities
    ("Where is the canteen located?",
     "The main canteen is located behind the academic building, near the sports complex.",
     "Facilities"),
    ("What are the hostel facilities available?",
     "Hostel facilities include separate accommodations for boys and girls, mess services, and internet connectivity.",
     "Facilities"),
    # Unknown/abstention test cases
    ("What is the exact fee for B.Tech per semester?",
     "I could not find an approved answer. Please contact the college office.", "Admissions"),
    ("When is the next cultural festival?",
     "I could not find an approved answer. Please contact the college office.", "Facilities"),
]

print("Adding sample FAQs to the database...")
for question, answer, category in sample_faqs:
    add_faq(question, answer, category)
    print(f"  Added: {question[:50]}...")

print(f"\nTotal {len(sample_faqs)} FAQs added to campus_faq.db")
print("Database setup complete! Run 'streamlit run app/main.py' to start the application.")