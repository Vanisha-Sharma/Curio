from flask import Flask, request, jsonify
from flask_cors import CORS

from knowledge_base import GREETINGS, SUPPORTED_LANGUAGES
from expert_system import ExpertSystem
from translator import translate_question, translate_recommendation, translate_text, LANGUAGE_NAMES

import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Initialize Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Session (single user demo)
session = ExpertSystem()
current_lang = "en"


# CHAT ROUTE (Multilingual - FIXED)
@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.json or {}
    user_message = data.get("message", "").strip()
    history = data.get("history", [])
    result = data.get("result", {})
    lang = data.get("language", "en")

    if not user_message:
        return jsonify({"error": "No message provided."}), 400

    # Extract RIASEC data (kept in English — Gemini handles language in reply)
    riasec_full = result.get("riasec_full", {})
    top1 = result.get("top_type_1", "")
    top2 = result.get("top_type_2", "")
    stream = result.get("recommended_stream", "")
    careers = ", ".join(result.get("careers", [])[:5])
    scores = result.get("score_percentages", {})

    scores_text = ", ".join([
        f"{riasec_full.get(k, k)}: {v}%" for k, v in scores.items()
    ])

    # RIASEC summary stays in English (no unnecessary translation call)
    riasec_summary = f"""RIASEC Results:
Top: {riasec_full.get(top1, top1)} ({top1}), {riasec_full.get(top2, top2)} ({top2})
Stream: {stream}
Careers: {careers}
Scores: {scores_text}"""

    lang_name = LANGUAGE_NAMES.get(lang, "English")

    system_prompt = f"""You are Curio, friendly career guidance AI for Indian students (10th-12th).

Student RIASEC profile:
{riasec_summary}

Role:
- Answer careers, colleges, JEE/NEET/CLAT, roadmaps
- Support all choices seriously
- Help with confusion/pressure

Style ({lang_name}):
- Simple for high school students
- Bullet points, actionable advice
- Natural {lang_name}

IMPORTANT: Reply ONLY in {lang_name} ({lang}). No English."""

    try:
        # Build structured message history for Gemini
        messages = []

        for turn in history:
            role = "user" if turn.get("role") == "user" else "model"
            messages.append({
                "role": role,
                "parts": [{"text": turn.get("content", "")}]
            })

        # Append current user message
        messages.append({
            "role": "user",
            "parts": [{"text": user_message}]
        })

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=messages,
            config={
                "system_instruction": system_prompt
            }
        )

        reply = response.text.strip()
        return jsonify({"reply": reply})

    except Exception as e:
        print(f"[Gemini Error]: {e}")
        return jsonify({"error": "AI service unavailable."}), 500


# START SESSION
@app.route("/api/start", methods=["POST"])
def start():
    global current_lang

    data = request.json or {}
    lang_name = data.get("language", "English")
    lang_code = SUPPORTED_LANGUAGES.get(lang_name, "en")

    current_lang = lang_code
    session.reset()

    greeting = GREETINGS.get(lang_code, GREETINGS["en"])

    return jsonify({
        "message": greeting,
        "language": lang_name,
        "lang_code": lang_code,
        "total_questions": 18
    })


# GET QUESTION
@app.route("/api/question", methods=["GET"])
def get_question():
    question = session.get_current_question()

    if question is None:
        return jsonify({"done": True, "message": "All questions answered."})

    translated_q = translate_question(question, current_lang)
    progress = session.get_progress()

    return jsonify({
        "question": translated_q,
        "progress": progress
    })


# SUBMIT ANSWER
@app.route("/api/answer", methods=["POST"])
def submit_answer():
    data = request.json or {}
    answer = data.get("answer")

    if answer is None or not isinstance(answer, int) or answer < 1 or answer > 5:
        return jsonify({"error": "Answer must be 1-5."}), 400

    result = session.record_answer(answer)

    if "error" in result:
        return jsonify(result), 400

    progress = session.get_progress()

    if session.is_complete():
        raw_result = session.get_recommendation()
        translated_result = translate_recommendation(raw_result, current_lang)

        return jsonify({
            "done": True,
            "progress": progress,
            "result": translated_result
        })

    next_question = session.get_current_question()
    translated_q = translate_question(next_question, current_lang)

    return jsonify({
        "done": False,
        "progress": progress,
        "next_question": translated_q
    })


# GET RESULT
@app.route("/api/result", methods=["GET"])
def get_result():
    if not session.is_complete():
        return jsonify({"error": "Assessment not complete."}), 400

    raw_result = session.get_recommendation()
    translated_result = translate_recommendation(raw_result, current_lang)

    return jsonify({"result": translated_result})


# RESET
@app.route("/api/reset", methods=["POST"])
def reset():
    session.reset()
    return jsonify({"message": "Session reset."})


# HEALTH CHECK
@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "app": "Curio v1.0"})


if __name__ == "__main__":
    print("🌟 Curio backend running on http://localhost:5000")
    app.run(debug=True, port=5000)