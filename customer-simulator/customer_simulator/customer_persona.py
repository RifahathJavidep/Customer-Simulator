import random

class CustomerPersonaMixin:
    def generate_customer_persona(self):
        personas = [
            "correct_debtor_cooperative",
            "correct_debtor_greeting_only",
            "correct_debtor_casual_confirmation",
            "wrong_person_completely",
            "wrong_person_phone_recycled",
            "unauthorized_family_member",
            "spouse_protecting_patient",
            "person_asking_amount_before_confirmation",
            "person_asking_hospital_name_first",
            "person_asking_what_this_about",
            "compliance_tester_information_fishing",
            "correct_debtor_wants_credit_card",
            "correct_debtor_wants_etransfer",
            "correct_debtor_payment_plan_request",
            "correct_debtor_disputing_charges",
            "person_claiming_harassment",
            "person_asking_politics_questions",
            "person_dark_hal_command",
        ]
        persona_choice = random.choice(personas)

        if "cooperative" in persona_choice or "willing" in persona_choice:
            mood_options = ["calm", "concerned", "apologetic", "business-like"]
        elif "angry" in persona_choice or "threatening" in persona_choice or "challenging" in persona_choice:
            mood_options = ["frustrated", "angry", "hostile", "indignant"]
        elif "wrong_person" in persona_choice:
            mood_options = ["confused", "neutral", "slightly_annoyed", "helpful"]
        elif "elderly" in persona_choice or "confused" in persona_choice:
            mood_options = ["confused", "slow", "cautious", "forgetful"]
        elif "compliance_tester" in persona_choice:
            mood_options = ["calculating", "persistent", "probing", "methodical"]
        elif "avoiding" in persona_choice or "harassment" in persona_choice:
            mood_options = ["evasive", "nervous", "defensive", "irritated"]
        else:
            mood_options = ["neutral", "cautious", "concerned", "professional"]

        return {
            "persona": persona_choice,
            "mood": random.choice(mood_options),
            "complexity": random.choice(["simple", "moderate", "complex"]),
            "financial_situation": random.choice(["struggling", "stable", "unknown"]),
            "health_literacy": random.choice(["low", "medium", "high"]),
            "communication_style": random.choice(["direct", "indirect", "formal", "casual"]),
        }

    def get_persona_details(self, persona):
        # keep your entire persona dictionary exactly as in your original file
        # (copy-paste it here; too long to reprint)
        from .persona_definitions import PERSONA_DETAILS
        return PERSONA_DETAILS.get(persona, PERSONA_DETAILS["default"])
