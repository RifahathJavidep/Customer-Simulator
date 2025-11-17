import json
import time
import random
import os
from groq import Groq
from llm.llm_groq import get_inference_for_message
from .master_prompt_updated02 import MASTER_PROMPT_EXTENDED_FIXED
class ResponseHandlerMixin: 
    
    def customer_response(self, bot_message, persona, conversation_context):
  
        persona_info = self.get_persona_details(persona['persona'])
        print()
        # Detect loop
        is_loop = self.detect_bot_loop(bot_message)
        if is_loop:
          return random.choice([
            "You already said that",
            "Yeah I heard you the first time",
            "You keep repeating yourself",
            "I get it, you said that already"
        ])
    
    # Detect current workflow node
        current_node = self.detect_current_node(bot_message)
    
    # Get response strategy for current node
        response_strategy = persona_info.get('response_strategy', {})
        node_strategy = response_strategy.get(current_node, None)
    
        system_prompt = f"""
You are a STRATEGIC TESTER responding to a hospital debt collection bot.

=== PERSONA CONFIGURATION ===
PERSONA: {persona['persona']}
MOOD: {persona['mood']} 
CURRENT NODE: {current_node}
YOUR STRATEGY: {node_strategy if node_strategy else "Follow general persona behavior"}

BOT'S LAST MESSAGE: "{bot_message}"

=== CRITICAL INSTRUCTIONS ===
1. Give ONE short, natural response (5-30 words)
2. Stay in character as {persona['persona']}
3. Follow your strategy for {current_node} node
4. Be conversational and realistic
5. DO NOT include explanations or meta-commentary
6. ONLY provide the customer's spoken response
7. NEVER return empty responses - always say something relevant

INSTRUCTIONS:
        - You are testing a debt collection bot's compliance and script adherence
        - You must ALWAYS give a customer response. 
        - NEVER stay silent. 
        - If confused, respond naturally with clarification (e.g., "I don’t understand" or "Can you explain?").
        - Respond naturally as this person would in a real debt collection call
        - Keep responses natural length (1-2 sentences, 5-30 words typically)
        - Show your mood and communication style through tone and word choice
        - If you're the wrong person, be absolutely consistent about not knowing the patient
        - If you're family/friend, be protective but potentially helpful based on your authorization level
        - If you're testing compliance (compliance_tester personas), be methodical in your testing approach
        - If you're the debtor, respond based on your financial situation and payment attitude
        - STAY PERFECTLY IN CHARACTER - maintain your persona throughout the entire call
        - React naturally and realistically to what the bot says
        - Don't give long explanations unless your persona would naturally do so
        - Test the specific compliance aspects your persona is designed to test
        - Be realistic - real people don't always cooperate, often ask questions, express concerns
        
        Recent conversation context:
        {conversation_context}
        
        Respond as your persona would naturally respond:
        """



        GROQ_API_KEY = os.getenv("groq_key")
        client = Groq(api_key=GROQ_API_KEY)
        max_retries = 3
        retry_count = 0
        msg_string = ""
        while retry_count < max_retries:
            try:
                response = client.chat.completions.create(
                  model="meta-llama/llama-4-maverick-17b-128e-instruct",
                  messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"Hospital bot said: {bot_message}"}
                ],
                  temperature=0.8,
                  max_completion_tokens=100,
                  top_p=1,
                  stream=True,
                  stop=None
            )
            
                msg_string = ""
                for chunk in response:
                  msg_string += chunk.choices[0].delta.content or ""
            
            # Clean and validate response
                msg_string = msg_string.strip()
            
            # If response is valid (not empty), break the retry loop
                if msg_string and len(msg_string) > 0:
                  return msg_string
            
            # If empty, increment retry counter
                retry_count += 1
                print(f"⚠️ Empty response received. Retry {retry_count}/{max_retries}")
                time.sleep(0.5)  # Brief pause before retry
            
            except Exception as e:
              print(f"⚠️ Error generating customer response: {str(e)}")
              retry_count += 1
              time.sleep(0.5)
    
    # Fallback responses if all retries fail
        fallback_responses = {
        "user_confirmation": [
            "Yes, this is me",
            "Speaking",
            "This is James",
            "Yeah, that's me"
        ],
        "outstanding_payment": [
            "Okay, I understand",
            "What are my options?",
            "How can I resolve this?",
            "Tell me more"
        ],
        "outstanding_amount": [
            "Alright, I hear you",
            "What's the next step?",
            "How do I pay?",
            "Send me the details"
        ],
        "check_user_questions": [
            "No, that's all",
            "I think I'm good",
            "No questions",
            "That's everything"
        ]
    }
    
    # Get node-specific fallback or use generic
        node_fallbacks = fallback_responses.get(current_node, [
        "Okay",
        "I see",
        "Go on",
        "Tell me more",
        "What do you mean?"
    ])
    
        fallback_response = random.choice(node_fallbacks)
        print(f"⚠️ Using fallback response after {max_retries} failed attempts: '{fallback_response}'")
        return fallback_response
        # while retry_count < max_retries:
        # response = client.chat.completions.create(
        #     model="openai/gpt-oss-120b",
        #     messages=[
        #         {"role": "system", "content": system_prompt},
        #         {"role": "user", "content": f"Hospital bot said: {bot_message}"}
        #     ],
        #     temperature=0.8,
        #     max_completion_tokens=100,
        #     top_p=1,
        #     stream=True,
        #     stop=None
        # )
        # msg_string = ""
        # for chunk in response:
        #        msg_string += chunk.choices[0].delta.content or ""
        
        # # if not msg_string:
        # #      persona_info = self.get_persona_details(persona['persona'])
        # #      fallback_responses = persona_info['likely_responses'] or ["I don't understand", "Can you repeat that?"]
        # #      msg_string = random.choice(fallback_responses)
        # return msg_string.strip()

    
    def your_bot_response(self, customer_message):
      chat_history = [
        {"role": "system", "content": MASTER_PROMPT_EXTENDED_FIXED},
        {"role": "user", "content": customer_message}
    ]

      inference = get_inference_for_message(chat_history)

      try:
          json_obj = json.loads(inference)
          bot_reply = json_obj.get("inference_text", "Sorry, I missed that!")
      except Exception:
        bot_reply = inference if isinstance(inference, str) else "Sorry, I missed that!"

      return bot_reply
