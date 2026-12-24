
import re
from difflib import SequenceMatcher
from database import get_all_faqs


def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return " ".join(text.split())


def calculate_similarity(user_question, faq_question):
    user_clean = clean_text(user_question)
    faq_clean = clean_text(faq_question)

    if not user_clean or not faq_clean:
        return 0

    # Compare complete sentences
    sentence_score = SequenceMatcher(
        None, user_clean, faq_clean
    ).ratio()

    # Compare individual words
    user_words = set(user_clean.split())
    faq_words = set(faq_clean.split())

    common_words = user_words.intersection(faq_words)
    all_words = user_words.union(faq_words)

    word_score = len(common_words) / len(all_words) if all_words else 0

    return (sentence_score * 0.6) + (word_score * 0.4)


def get_bot_response(user_question):
    faqs = get_all_faqs()

    if not user_question.strip():
        return "Please enter a question."

    best_answer = None
    best_score = 0

    for faq in faqs:
        faq_id, question, answer, category = faq

        score = calculate_similarity(user_question, question)

        if score > best_score:
            best_score = score
            best_answer = answer

    if best_answer and best_score >= 0.25:
        return best_answer

    return (
        "Sorry, I couldn't understand your question. "
        "Please contact the college enquiry office "
        "for further assistance."
    )
