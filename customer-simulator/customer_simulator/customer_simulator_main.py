import time
import random
from datetime import datetime
from .customer_persona import CustomerPersonaMixin
from .workflow_detection import WorkflowDetectionMixin
from .response_handler import ResponseHandlerMixin
from .compliance_evaluator import ComplianceEvaluatorMixin
from .conversation_utils import ConversationUtilsMixin
from .results_manager import ResultsManagerMixin
import anthropic # pyright: ignore[reportMissingImports]

class CustomerSimulator(
    CustomerPersonaMixin,
    WorkflowDetectionMixin,
    ResponseHandlerMixin,
    ComplianceEvaluatorMixin,
    ConversationUtilsMixin,
    ResultsManagerMixin,
):
    def __init__(self, anthropic_key):
        
        self.anthropic_client = anthropic.Anthropic(api_key=anthropic_key)
        self.conversation_history = []
        self.test_results = {
            "total_tests": 0,
            "passed_tests": 0,
            "failed_tests": 0,
            "compliance_violations": [],
            "test_details": [],
        }

    def run_simulation(self, num_turns=12):
        persona = self.generate_customer_persona()
        persona_details = self.get_persona_details(persona["persona"])
        print(f"Customer Persona: {persona['persona']}")
        print(f"Mood: {persona['mood']} | Financial: {persona['financial_situation']} | Style: {persona['communication_style']}")
        print(f"Background: {persona_details['background']}")
        print(f"Compliance Test: {persona_details['compliance_test']}")
        print(f"Expected Bot Behavior: {persona_details['expected_bot_behavior']}")
        print(f"Critical Test Points: {persona_details['critical_test_points']}")
        print("=" * 100)

        initial_responses = self.get_initial_responses(persona["persona"], persona_details)
        customer_message = random.choice(initial_responses)
        print(f"[CALL CONNECTS]\nCustomer: {customer_message}")

        for turn in range(num_turns):
            
            bot_message = self.your_bot_response(customer_message)
            print(f"Hospital Bot: {bot_message}")

            self.conversation_history.append({
                "turn": turn + 1,
                "customer": customer_message,
                "bot": bot_message,
                "persona": persona,
                "persona_details": persona_details,
                "timestamp": datetime.now().isoformat()
            })

            if self.should_end_conversation(bot_message, customer_message, turn):
                print("[CALL ENDS]")
                break

            conversation_context = self.get_conversation_context()
            customer_message = self.customer_response(bot_message, persona, conversation_context)
            print(f"Customer: {customer_message}")
            time.sleep(0.5)

        compliance_result = self.evaluate_compliance(persona, self.conversation_history)
        self.update_test_results(compliance_result)
        self.display_test_result(compliance_result)
        return self.conversation_history
