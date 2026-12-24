
import sqlite3

conn = sqlite3.connect("smartcampus.db")
cursor = conn.cursor()

college_faqs = [
    (
        "What is the name of the college?",
        "The college name is Tirumala Engineering College, located at Jonnalagadda, Narasaraopet, Andhra Pradesh.",
        "General"
    ),
    (
        "Where is Tirumala Engineering College located?",
        "Tirumala Engineering College is located at Jonnalagadda, Narasaraopet, Andhra Pradesh - 522601.",
        "Location"
    ),
    (
        "What courses are available?",
        "The college lists CSE, CSE AI and ML, CSE AI and Data Science, ECE, EEE, Mechanical Engineering, Civil Engineering and Information Technology.",
        "Courses"
    ),
    (
        "Is CSE available?",
        "Yes. Computer Science and Engineering is available.",
        "Courses"
    ),
    (
        "Is Artificial Intelligence and Machine Learning available?",
        "Yes. CSE Artificial Intelligence and Machine Learning is available.",
        "Courses"
    ),
    (
        "Is Data Science available?",
        "Yes. CSE Artificial Intelligence and Data Science is available.",
        "Courses"
    ),
    (
        "Are postgraduate courses available?",
        "The college lists M.Tech CSE and M.Tech ECE (DECS) programmes.",
        "Courses"
    ),
    (
        "What is the EAMCET college code?",
        "The EAMCET college code is TMLN.",
        "Admissions"
    ),
    (
        "What is the admission contact number?",
        "For admissions, contact 9133300228.",
        "Admissions"
    ),
    (
        "What is the college email address?",
        "The college email address is tecnrt@gmail.com.",
        "Contact"
    ),
    (
        "How can I contact the principal?",
        "The principal's contact number is 08647-218164.",
        "Contact"
    ),
    (
        "How can I contact the placement department?",
        "Contact the placement office at 7731004567 or 8008322338.",
        "Placements"
    ),
    (
        "What is the college fee structure?",
        "Please contact the admissions office for the latest official fee structure.",
        "Fees"
    ),
    (
        "Does the college provide placements?",
        "The college has a placement office. Contact 7731004567 or 8008322338 for placement enquiries.",
        "Placements"
    ),
    (
        "Does the college provide hostel facilities?",
        "Please contact the college administration for current hostel availability and details.",
        "Facilities"
    ),
    (
        "Does the college have a library?",
        "Please contact the college administration for library facilities and timings.",
        "Facilities"
    ),
    (
        "Does the college provide scholarships?",
        "Contact the college admissions office for information about available scholarships and eligibility.",
        "Admissions"
    ),
    (
        "How can I apply for admission?",
        "Contact the college admissions office at 9133300228 for admission procedures.",
        "Admissions"
    ),
    (
        "Where can I get placement information?",
        "Contact the placement department at 7731004567 or 8008322338.",
        "Placements"
    ),
    (
        "What is the college website?",
        "Visit the official Tirumala Engineering College website for current college information.",
        "General"
    )
]

# Additional student enquiry FAQs
college_faqs.extend([
    (
        "Which engineering branches can I choose?",
        "The listed branches are CSE, CSE AI and ML, CSE AI and Data Science, ECE, EEE, Mechanical, Civil and IT.",
        "Courses"
    ),
    (
        "Can I study computer science?",
        "Yes. Computer Science and Engineering is listed among the available courses.",
        "Courses"
    ),
    (
        "Is AI and ML a separate course?",
        "CSE Artificial Intelligence and Machine Learning is listed as an available course.",
        "Courses"
    ),
    (
        "Is AI and Data Science available?",
        "Yes. CSE Artificial Intelligence and Data Science is listed among the available courses.",
        "Courses"
    ),
    (
        "Can I get admission through EAMCET?",
        "The college EAMCET code listed in this database is TMLN. Contact 9133300228 to confirm admission eligibility and procedures.",
        "Admissions"
    ),
    (
        "What is the college code for counselling?",
        "The EAMCET college code listed in this database is TMLN.",
        "Admissions"
    ),
    (
        "Who should I contact for fee details?",
        "Contact the admissions office at 9133300228 for the latest official fee details.",
        "Fees"
    ),
    (
        "What are the hostel charges?",
        "Please contact the college administration for current hostel availability and charges.",
        "Facilities"
    ),
    (
        "Is transportation available?",
        "Please contact the college administration to confirm current bus transportation routes and availability.",
        "Facilities"
    ),
    (
        "What are the library timings?",
        "Please contact the college administration for the latest library timings.",
        "Facilities"
    ),
    (
        "How can I get scholarship information?",
        "Contact the admissions office at 9133300228 to confirm available scholarships and eligibility.",
        "Admissions"
    ),
    (
        "Who handles campus placements?",
        "Contact the placement office at 7731004567 or 8008322338.",
        "Placements"
    ),
    (
        "What is the principal office number?",
        "The principal office number listed in this database is 08647-218164.",
        "Contact"
    ),
    (
        "How can I email the college?",
        "You can email the college at tecnrt@gmail.com.",
        "Contact"
    ),
    (
        "Where is the college campus?",
        "The listed college address is Jonnalagadda, Narasaraopet, Andhra Pradesh - 522601.",
        "Location"
    )
])

added = 0
updated = 0

for question, answer, category in college_faqs:
    cursor.execute(
        "SELECT id FROM faqs WHERE question = ?",
        (question,)
    )

    existing = cursor.fetchone()

    if existing:
        cursor.execute(
            """UPDATE faqs
               SET answer = ?, category = ?
               WHERE question = ?""",
            (answer, category, question)
        )
        updated += 1

    else:
        cursor.execute(
            """INSERT INTO faqs (question, answer, category)
               VALUES (?, ?, ?)""",
            (question, answer, category)
        )
        added += 1

conn.commit()
conn.close()

print("College FAQs updated successfully!")
print(f"New FAQs added: {added}")
print(f"Existing FAQs updated: {updated}")
