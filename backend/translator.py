from deep_translator import GoogleTranslator
from google import genai
import os
from dotenv import load_dotenv

# ─────────────────────────────────────────────────────────────
# Load environment variables
# ─────────────────────────────────────────────────────────────
load_dotenv()

# ─────────────────────────────────────────────────────────────
# Initialize Gemini client
# ─────────────────────────────────────────────────────────────
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# ─────────────────────────────────────────────────────────────
# Language code → proper name
# ─────────────────────────────────────────────────────────────
LANGUAGE_NAMES = {
    "en": "English",
    "hi": "Hindi",
    "mr": "Marathi",
    "gu": "Gujarati",
    "ja": "Japanese",
    "ko": "Korean",
}

# ─────────────────────────────────────────────────────────────
# 🔥 CACHE (VERY IMPORTANT - prevents quota exhaustion)
# ─────────────────────────────────────────────────────────────
translation_cache = {}


# ─────────────────────────────────────────────────────────────
# TEXT TRANSLATION (Hybrid - Optimized)
# ─────────────────────────────────────────────────────────────
def translate_text(text: str, target_lang: str) -> str:

    if not text or target_lang == "en":
        return text

    # 🔥 CACHE KEY
    cache_key = f"{target_lang}:{text}"

    if cache_key in translation_cache:
        print("⚡ Using CACHE")
        return translation_cache[cache_key]

    try:
        print(f"\n[TRANSLATE] → {target_lang}")
        print(f"Text: {text[:60]}")

        # ✅ GoogleTranslator for reliable langs
        if target_lang in ["hi", "mr", "gu"]:
            print("✓ Using GoogleTranslator")

            translated = GoogleTranslator(
                source="auto",
                target=target_lang
            ).translate(text)

            print(f"✓ GoogleTranslator result: {translated[:60]}...")

        else:
            # 🤖 Gemini for ja, ko
            lang_name = LANGUAGE_NAMES.get(target_lang, "English")
            lang_code = target_lang.upper()

            print(f"Using Gemini for: {lang_name} ({lang_code})")

            prompt = f"""Translate this English text to {lang_name} ({lang_code}).

Requirements:
- Natural, simple language for Indian high school students (14-18 years)
- Preserve exact meaning and context (career guidance questions)
- Use polite, formal tone suitable for education  
- Keep sentences short and clear

English text:
{text}

Translation only (no explanations):"""

            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt
            )

            translated = response.text.strip()

            print(f"✓ Gemini result: {translated[:60]}...")

        # 🔥 SAVE TO CACHE
        translation_cache[cache_key] = translated

        return translated

    except Exception as e:
        print(f"[Translator ERROR] {target_lang}: {str(e)[:100]}")

        # 🔥 FALLBACK (VERY IMPORTANT)
        try:
            print("⚠️ Falling back to GoogleTranslator")

            fallback = GoogleTranslator(
                source="auto",
                target=target_lang
            ).translate(text)

            translation_cache[cache_key] = fallback
            return fallback

        except Exception:
            return text


# ─────────────────────────────────────────────────────────────
# TRANSLATE QUESTION
# ─────────────────────────────────────────────────────────────
def translate_question(question: dict, target_lang: str) -> dict:
    if target_lang == "en":
        return question

    try:
        return {
            **question,
            "text": translate_text(question.get("text", ""), target_lang)
        }
    except Exception as e:
        print(f"[Question Translation Error]: {e}")
        return question


# ─────────────────────────────────────────────────────────────
# TRANSLATE RESULT
# ─────────────────────────────────────────────────────────────
def translate_recommendation(result: dict, target_lang: str) -> dict:
    if target_lang == "en":
        return result

    try:
        translated = dict(result)

        translated["recommended_stream"] = translate_text(
            result.get("recommended_stream", ""), target_lang
        )

        translated["stream_description"] = translate_text(
            result.get("stream_description", ""), target_lang
        )

        translated["careers"] = [
            translate_text(c, target_lang)
            for c in result.get("careers", [])
        ]

        return translated

    except Exception as e:
        print(f"[Recommendation Translation Error]: {e}")
        return result