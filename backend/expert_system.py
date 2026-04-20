from knowledge_base import QUESTIONS, STREAM_MAP, CAREER_MAP


class ExpertSystem:
    def __init__(self):
        self.scores = {"R": 0, "I": 0, "A": 0, "S": 0, "E": 0, "C": 0}
        self.answers = []
        self.current_question = 0

    def reset(self):
        """Reset session for a new user."""
        self.scores = {"R": 0, "I": 0, "A": 0, "S": 0, "E": 0, "C": 0}
        self.answers = []
        self.current_question = 0

    def get_current_question(self):
        """Return the current question dict or None if complete."""
        if self.current_question < len(QUESTIONS):
            return QUESTIONS[self.current_question]
        return None

    def record_answer(self, answer: int):
        """
        Record answer (1–5 Likert scale) and update RIASEC scores.
        1 = Strongly Disagree, 5 = Strongly Agree
        """
        if self.current_question >= len(QUESTIONS):
            return {"error": "All questions already answered."}

        question = QUESTIONS[self.current_question]
        riasec_type = question["type"]

        # Add weighted score (normalise to 0–4 scale)
        self.scores[riasec_type] += (answer - 1)
        self.answers.append({
            "question_id": question["id"],
            "answer": answer,
            "type": riasec_type
        })
        self.current_question += 1

        return {"success": True, "questions_done": self.current_question}

    def is_complete(self):
        """Return True when all 18 questions answered."""
        return self.current_question >= len(QUESTIONS)

    def get_top_types(self):
        """Return list of RIASEC types sorted by score, descending."""
        return sorted(self.scores.keys(), key=lambda k: self.scores[k], reverse=True)

    def get_recommendation(self):
        """
        Generate stream + career recommendation based on top 2 RIASEC types.
        Returns a structured result dict.
        """
        if not self.is_complete():
            return {"error": "Assessment not yet complete."}

        top_types = self.get_top_types()
        top1 = top_types[0]
        top2 = top_types[1]

        # Look up stream
        stream = STREAM_MAP.get(
            (top1, top2),
            STREAM_MAP.get((top2, top1), "Arts / Humanities")  # fallback
        )

        career_data = CAREER_MAP.get(stream, {
            "careers": ["Please consult a career counsellor for personalised guidance."],
            "description": "A unique combination of interests — explore interdisciplinary paths."
        })

        # Format scores as percentages for display
        max_possible = 4 * 3  # 3 questions per type, max score 4 each
        score_percentages = {
            k: round((v / max_possible) * 100)
            for k, v in self.scores.items()
        }

        return {
            "top_type_1": top1,
            "top_type_2": top2,
            "all_scores": self.scores,
            "score_percentages": score_percentages,
            "recommended_stream": stream,
            "careers": career_data["careers"],
            "stream_description": career_data["description"],
            "riasec_full": {
                "R": "Realistic",
                "I": "Investigative",
                "A": "Artistic",
                "S": "Social",
                "E": "Enterprising",
                "C": "Conventional"
            }
        }

    def get_progress(self):
        """Return progress as dict with count and percentage."""
        total = len(QUESTIONS)
        done = self.current_question
        return {
            "done": done,
            "total": total,
            "percentage": round((done / total) * 100)
        }
