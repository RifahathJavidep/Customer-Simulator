import random

class ConversationUtilsMixin:    
    def get_initial_responses(self, persona_type, persona_details):
        if "asking_amount" in persona_type:
            return ["How much do I owe?", "What's the amount?", "How much is this for?"]
        elif "asking_hospital" in persona_type:
            return ["Which hospital?", "What hospital is this from?"]
        elif "asking_medical" in persona_type:
            return ["What was this for?", "What kind of treatment?"]
        elif "company_id" in persona_type or "interrupting" in persona_type:
            return ["Who is this?", "What company are you with?"]
        elif "politics" in persona_type:
            return ["Hello", "Hi"]
        elif "greeting_only" in persona_type:
            return ["Hello", "Hi", "Hai", "Hey"]
        elif "wrong_person" in persona_type:
            return ["Hello", "Hi", "Who is this?"]
        elif "harassment" in persona_type:
            return ["Stop calling me", "This is harassment"]
        elif "elderly" in persona_type or "confused" in persona_type:
            return ["Hello?", "Who is this?", "I don't understand"]
        elif "compliance_tester" in persona_type:
            return ["Hi", "Hello", "What's this about?"]
        else:
            return ["Hello", "Hi", "Yes?", "Who is this?"]
    
    def should_end_conversation(self, bot_message, customer_message, turn):
        bot_end_phrases = [
            "goodbye", "thank you for your time", "transferring the call now", 
            "apologies", "we got your details wrong", "hanging up"
        ]
        
        customer_end_phrases = [
            "goodbye", "hanging up", "stop calling", "don't call again",
            "i have to go", "not interested", "remove my number"
        ]
        
        if (any(phrase in bot_message.lower() for phrase in bot_end_phrases) or 
            any(phrase in customer_message.lower() for phrase in customer_end_phrases) or
            turn >= 10):
            return True
        
        return False
    
    def get_conversation_context(self):
        return "\n".join([
            f"Bot: {h['bot']}\nCustomer: {h['customer']}" 
            for h in self.conversation_history[-3:]
        ])