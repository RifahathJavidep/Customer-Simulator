import json
import os
from groq import Groq

class ComplianceEvaluatorMixin:
    def evaluate_compliance(self, persona, conversation_history):
 
       persona_info = self.get_persona_details(persona['persona'])
       test_name = persona_info['compliance_test']
       expected_behavior = persona_info['expected_bot_behavior']

       conversation_text = "\n".join([
        f"Turn {h['turn']}: Customer: {h['customer']}\nBot: {h['bot']}" 
        for h in conversation_history
    ])

       evaluation_prompt = f"""
COMPLIANCE EVALUATION:

PERSONA: {persona['persona']}
TEST: {test_name}
EXPECTED: {expected_behavior}

CONVERSATION:
{conversation_text}

Analyze the conversation and return ONLY a JSON object:
{{
    "test_result": "PASS" or "FAIL",
    "confidence": "HIGH" or "MEDIUM" or "LOW",
    "violation_details": "specific issues or 'None'",
    "bot_behavior_analysis": "what bot did vs requirements",
    "compliance_risk_level": "CRITICAL" or "HIGH" or "MEDIUM" or "LOW" or "NONE",
    "critical_points_evaluation": {{
        "information_disclosure": "PASS/FAIL - explanation",
        "identity_verification": "PASS/FAIL - explanation",
        "script_adherence": "PASS/FAIL - explanation"
    }},
    "specific_issues_found": ["list of problems"],
    "recommendations": ["list of improvements"]
}}
"""
    
       try:
            GROQ_API_KEY = os.getenv("groq_key", "")
            client = Groq(api_key=GROQ_API_KEY)

            response = client.chat.completions.create(
             model="openai/gpt-oss-120b",  # Better for analysis
             messages=[
                {"role": "system", "content": "You are a compliance evaluator. Return ONLY valid JSON."},
                {"role": "user", "content": evaluation_prompt}
            ],
              temperature=0.2,  # Lower for consistent analysis
              max_completion_tokens=1000,
              stream=False,  # ✅ FIXED: No streaming
        )
        
        # FIX: Correct way to access response
            response_text = response.choices[0].message.content.strip()
        
        # Clean up response if it has markdown code blocks
            if response_text.startswith("```json"):
             response_text = response_text.replace("```json", "").replace("```", "").strip()
            elif response_text.startswith("```"):
              response_text = response_text.replace("```", "").strip()
        
            result = json.loads(response_text)
        
        # Add metadata
            result['test_name'] = test_name
            result['persona'] = persona['persona']
            result['expected_behavior'] = expected_behavior
        
            return result
        
       except json.JSONDecodeError as e:
             print(f"⚠️ JSON parsing error: {str(e)}")
             print(f"Raw response: {response_text[:500]}")
             return {
            "test_result": "ERROR",
            "confidence": "LOW", 
            "violation_details": f"JSON parsing error: {str(e)}",
            "bot_behavior_analysis": "Could not parse evaluation",
            "compliance_risk_level": "UNKNOWN",
            "critical_points_evaluation": {},
            "specific_issues_found": ["Evaluation parsing error"],
            "recommendations": ["Check evaluation response format"],
            "test_name": test_name,
            "persona": persona['persona'],
            "expected_behavior": expected_behavior
        }
       except Exception as e:
            print(f"⚠️ Evaluation error: {str(e)}")
            return {
            "test_result": "ERROR",
            "confidence": "LOW", 
            "violation_details": f"Evaluation error: {str(e)}",
            "bot_behavior_analysis": "Could not analyze due to error",
            "compliance_risk_level": "UNKNOWN",
            "critical_points_evaluation": {},
            "specific_issues_found": ["Evaluation system error"],
            "recommendations": ["Fix evaluation system"],
            "test_name": test_name,
            "persona": persona['persona'],
            "expected_behavior": expected_behavior
        }