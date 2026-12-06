from flask import Blueprint, render_template, request, jsonify
from quiz_system.engine import get_books, generate_quiz

quiz_bp = Blueprint("quiz", __name__)


@quiz_bp.route("/quizzes")
def quiz_page():
    return render_template("quizzes.html")


@quiz_bp.route("/api/quiz/books")
def quiz_books():
    books = get_books()

    return jsonify({
        "books": [book["name"] for book in books]
    })


@quiz_bp.route("/api/quiz/start", methods=["POST"])
def quiz_start():
    data = request.get_json(silent=True) or {}

    book = data.get("book", "")
    count = data.get("count", 10)

    try:
        count = max(1, min(int(count), 30))
    except (ValueError, TypeError):
        count = 10

    questions = generate_quiz(book, count)

    if not questions:
        return jsonify({
            "error": "لم أجد نصوصًا كافية في الكتاب لإنشاء الاختبار."
        }), 400

    return jsonify({
        "questions": questions
    })
