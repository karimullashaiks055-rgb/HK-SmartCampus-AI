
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
        "Yes. Computer Science and Engineering (CSE) is listed among the college programmes.",
        "Courses"
    ),
    (
        "Is Artificial Intelligence and Machine Learning available?",
        "Yes. CSE (Artificial Intelligence and Machine Learning) is listed among the college programmes.",
        "Courses"
    ),
    (
        "Is Data Science available?",
        "Yes. CSE (Artificial Intelligence and Data Science) is listed among the college programmes.",
        "Courses"
    ),
    (
        "Are postgraduate courses available?",
        "The college lists M.Tech CSE and M.Tech ECE (DECS) programmes.",
        "Courses"
    ),
    (
        "What is the EAMCET college code?",
        "The EAMCET college code listed for Tirumala Engineering College is TMLN.",
        "Admissions"
    ),
    (
        "What is the admission contact number?",
        "For admissions, contact 9133300228.",
        "Admissions"
    ),
    (
        "What is the college email address?",
        "The college email address listed on its website is tecnrt@gmail.com.",
        "Contact"
    ),
    (
        "How can I contact the principal?",
        "The principal's contact number listed on the college website is 08647-218164.",
        "Contact"
    ),
    (
        "How can I contact the placement department?",
        "The placement office contact numbers listed are 7731004567 and 8008322338.",
        "Placements"
    ),
    (
        "What is the college fee structure?",
        "Please contact the college admissions office for the latest and official fee structure.",
        "Fees"
    ),
    (
        "Does the college provide placements?",
        "The college has a placement office. Contact 7731004567 or 8008322338 for placement-related enquiries.",
        "Placements"
    )
]

added = 0

for question, answer, category in college_faqs:
    cursor.execute(
        """UPDATE faqs
           SET answer = ?, category = ?
           WHERE question = ?""",
        (answer, category, question)
    )

    if cursor.rowcount == 0:
        cursor.execute(
            """INSERT INTO faqs (question, answer, category)
               VALUES (?, ?, ?)""",
            (question, answer, category)
        )

conn.commit()
conn.close()

print("College FAQs updated successfully!")

    cursor.execute(
        "SELECT id FROM faqs WHERE question = ?",
        (question,)
    )

    if cursor.fetchone() is None:
        cursor.execute(
            """INSERT INTO faqs (question, answer, category)
               VALUES (?, ?, ?)""",
            (question, answer, category)
        )
        added += 1

conn.commit()
conn.close()

print(f"College information added successfully! New FAQs: {added}")
