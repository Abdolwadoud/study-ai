import os
import re
import random

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT_FOLDER = os.path.join(BASE_DIR, "book_texts")


def get_books():
    books = []

    if not os.path.isdir(TEXT_FOLDER):
        return books

    for root, _, files in os.walk(TEXT_FOLDER):
        for filename in files:
            if filename.lower().endswith(".txt"):
                path = os.path.join(root, filename)
                relative = os.path.relpath(path, TEXT_FOLDER)

                books.append({
                    "name": relative,
                    "path": path
                })

    return books


def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def split_sentences(text):
    text = clean_text(text)
    sentences = re.split(r"(?<=[.!؟?])\s+", text)

    result = []

    for sentence in sentences:
        sentence = sentence.strip()

        if 35 <= len(sentence) <= 350:
            result.append(sentence)

    return result


def make_questions(book_path, count=10):
    try:
        with open(book_path, "r", encoding="utf-8", errors="ignore") as file:
            text = file.read()
    except OSError:
        return []

    sentences = split_sentences(text)

    if len(sentences) < 2:
        return []

    random.shuffle(sentences)
    questions = []

    for sentence in sentences:
        words = re.findall(r"[\u0600-\u06FF]{4,}|[A-Za-z]{5,}", sentence)

        if not words:
            continue

        answer = random.choice(words)

        distractors = list(set(
            word for word in re.findall(
                r"[\u0600-\u06FF]{4,}|[A-Za-z]{5,}", text
            )
            if word != answer
        ))

        if len(distractors) < 3:
            continue

        options = random.sample(distractors, 3)
        options.append(answer)
        random.shuffle(options)

        question_text = sentence.replace(answer, "_______", 1)

        questions.append({
            "question": "أكمل العبارة التالية:",
            "text": question_text,
            "options": options,
            "answer": options.index(answer),
            "source": os.path.basename(book_path)
        })

        if len(questions) >= count:
            break

    return questions


def generate_quiz(book_name, count=10):
    books = get_books()

    selected = next(
        (book for book in books if book["name"] == book_name),
        None
    )

    if not selected:
        return []

    return make_questions(selected["path"], count)
