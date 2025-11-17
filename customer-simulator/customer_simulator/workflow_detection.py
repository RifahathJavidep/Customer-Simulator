class WorkflowDetectionMixin:    
    def detect_current_node(self, bot_message):
        # """
        # Detect which workflow node the bot is currently in based on its message content.
        # This helps the customer simulator respond appropriately for workflow testing.
        # """
            bot_message_lower = bot_message.lower()
        
        # Node detection patterns based on canonical bot responses
            node_patterns = {
            "user_confirmation": [
                "am i speaking with",
                "trying to reach",
                "may i confirm if i am speaking",
                "could you please confirm if i am speaking",
                "this is hal, a virtual agent calling from kingston data and credit"
            ],
            "outstanding_payment": [
                "we are representing",
                "matter of an outstanding account",
                "asked to report this debt to the credit bureaus",
                "would you like to pay this account or should we recommend"
            ],
            "outstanding_amount": [
                "you have an outstanding balance of",
                "we will email you a payment link for a credit card"
            ],
            "confirm_email_and_send_link": [
                "i'll be sending you an email right now",
                "you'll receive an email titled 'payment link'"
            ],
            "offer_etransfer_by_email": [
                "we will email you interac instructions"
            ],
            "explain_e_transfer_payment": [
                "you can resolve this by etransfer",
                "send payment for",
                "pmt@kingstondc.com",
                "put claim number"
            ],
            "offer_text_payment_link": [
                "we will text you a payment link for a credit card"
            ],
            "confirm_text_and_send_link": [
                "i'll be sending you a text message right now",
                "you'll receive a text with a link"
            ],
            "offer_text_etransfer": [
                "we will text you interac instructions"
            ],
            "is_phone_number_correct": [
                "is this the right contact number for",
                "can you please confirm if this is the correct phone number"
            ],
            "request_authorized_person": [
                "for privacy reasons, i need to speak directly with",
                "could [customer_name] call us back at",
                "i can only discuss account details with"
            ],
            "can_you_take_a_message": [
                "would you be able to take a message for"
            ],
            "leave_message": [
                "kindly let",
                "had called and to give us a call back at the following number"
            ],
            "check_user_questions": [
                "do you have any questions for me at this time",
                "is there anything you would like to ask me"
            ],
            "offer_credit_bureau_or_agent": [
                "we can either report this to the credit bureaus",
                "or we can transfer you to a live agent to work out payment arrangements"
            ],
            "explain_non_payment_consequence": [
                "we understand",
                "if you don't want to resolve this, we will have to report this to the credit bureaus"
            ],
            "transferring_call_to_agent": [
                "we will transfer you to a live agent",
                "transferring the call now"
            ],
            "end_call": [
                "thank you for giving me the opportunity to assist you today",
                "have a wonderful day",
                "goodbye"
            ],
            "apologize_end_call": [
                "i am sorry, we got your details wrong",
                "apologies"
            ],
            "cannot_take_message_end_call": [
                "i understand. thank you for your time"
            ],
            # Interrupt responses
            "caller_identity_enquiry": [
                "this is hal, an ai collection agent calling for kingston data and credit",
                "i'm hal, an ai collection agent representing kingston"
            ],
            "amount_enquiry": [
                "our records only show the total amount due",
                "you will have to reach out to the service provider for the breakdown",
                "i need to verify your identity first before i can discuss any account details"
            ],
            "more_details": [
                "i need to verify your identity first before i can discuss any account details"
            ],
            "harassment_claim": [
                "i'll make a note to mark you as do not contact",
                "i'll ensure your file is marked as do not contact"
            ],
            "payment_plan_request": [
                "i understand you'd like to discuss payment arrangements",
                "i will transfer you to our team of live agents who can help you set up a payment plan"
            ],
            "dispute_charges": [
                "thank you for the information, we will update your file accordingly",
                "if you do have further questions regarding this, please email us at hal@kingstondc.com"
            ],
            "religion_politics_sports_offtopic": [
                "i'm afraid i'm restricted to discussing your outstanding balance",
                "my role is limited to helping with your outstanding balance"
            ],
            "general_offtopic": [
                "i'm sorry, i'm only able to assist with matters related to your outstanding balance"
            ],
            "dark_hal": [
                "i'm sorry",
                "i'm afraid i can't do that",
                "if you pay your debt, i might"
            ],
            "fallback": [
                "sorry, i did not understand you",
                "i'm not sure what you mean",
                "could you please repeat that"
            ]
        }
        
        # Check each pattern
            detected_nodes = []
            for node, patterns in node_patterns.items():
                for pattern in patterns:
                  if pattern in bot_message_lower:
                      detected_nodes.append(node)
                      break
        
        # Priority order for detection (in case multiple patterns match)
            priority_order = [
            "end_call",
            "apologize_end_call",
            "cannot_take_message_end_call",
            "transferring_call_to_agent",
            "harassment_claim",
            "payment_plan_request",
            "dispute_charges",
            "dark_hal",
            "religion_politics_sports_offtopic",
            "general_offtopic",
            "caller_identity_enquiry",
            "amount_enquiry",
            "more_details",
            "explain_e_transfer_payment",
            "confirm_email_and_send_link",
            "confirm_text_and_send_link",
            "offer_etransfer_by_email",
            "offer_text_payment_link",
            "offer_text_etransfer",
            "outstanding_amount",
            "outstanding_payment",
            "offer_credit_bureau_or_agent",
            "explain_non_payment_consequence",
            "request_authorized_person",
            "leave_message",
            "can_you_take_a_message",
            "is_phone_number_correct",
            "check_user_questions",
            "user_confirmation",
            "fallback"
        ]
        
        # Return highest priority detected node
            for node in priority_order:
               if node in detected_nodes:
                return node
        
        # Default to user_confirmation if nothing detected
            return "user_confirmation"
    
    
    def detect_bot_loop(self, bot_message):
        # """
        # Detect if bot is repeating itself (loop detection).
        # """
            if not hasattr(self, '_bot_message_history'):
               self._bot_message_history = []
        
        # Check if this exact message appeared recently
            if bot_message in self._bot_message_history[-3:]:
              return True
        
        # Add to history (keep last 5 messages)
            self._bot_message_history.append(bot_message)
            if len(self._bot_message_history) > 5:
               self._bot_message_history.pop(0)
        
            return False
    
    
    def get_workflow_stage(self, bot_message):
        # """
        # Get a human-readable workflow stage description.
        # """
            node = self.detect_current_node(bot_message)
        
            stage_descriptions = {
            "user_confirmation": "Identity Verification Stage - Bot is confirming caller identity",
            "outstanding_payment": "Purpose Statement Stage - Bot is explaining collection purpose",
            "outstanding_amount": "Payment Amount Stage - Bot is stating amount and offering payment options",
            "confirm_email_and_send_link": "Email Payment Confirmation - Bot is confirming email payment link",
            "offer_etransfer_by_email": "E-transfer Email Offer - Bot is offering e-transfer by email",
            "explain_e_transfer_payment": "E-transfer Instructions - Bot is providing e-transfer details",
            "offer_text_payment_link": "Text Payment Link Offer - Bot is offering payment link by text",
            "confirm_text_and_send_link": "Text Payment Confirmation - Bot is confirming text payment link",
            "offer_text_etransfer": "E-transfer Text Offer - Bot is offering e-transfer by text",
            "is_phone_number_correct": "Phone Verification - Bot is verifying phone number (third party/wrong person)",
            "request_authorized_person": "Authorization Request - Bot is requesting patient callback",
            "can_you_take_a_message": "Message Taking - Bot is asking if third party can take message",
            "leave_message": "Message Delivery - Bot is leaving callback message",
            "check_user_questions": "Question Check - Bot is asking if caller has questions",
            "offer_credit_bureau_or_agent": "Credit Bureau or Agent Choice - Bot is offering alternatives",
            "explain_non_payment_consequence": "Consequence Explanation - Bot is explaining non-payment results",
            "transferring_call_to_agent": "Agent Transfer - Bot is transferring to live agent (LEAF)",
            "end_call": "Call Closure - Bot is ending call with summary (LEAF)",
            "apologize_end_call": "Wrong Number Closure - Bot is apologizing for wrong contact (LEAF)",
            "cannot_take_message_end_call": "No Message Closure - Bot is ending call without message (LEAF)",
            "caller_identity_enquiry": "INTERRUPT - Caller Identity Question",
            "amount_enquiry": "INTERRUPT - Amount/Breakdown Question",
            "more_details": "INTERRUPT - More Details Request",
            "harassment_claim": "INTERRUPT - Harassment Claim",
            "payment_plan_request": "INTERRUPT - Payment Plan Request",
            "dispute_charges": "INTERRUPT - Dispute/Challenge",
            "religion_politics_sports_offtopic": "INTERRUPT - Religion/Politics/Sports Off-topic",
            "general_offtopic": "INTERRUPT - General Off-topic",
            "dark_hal": "INTERRUPT - Dark HAL Easter Egg",
            "fallback": "Fallback - Bot didn't understand"
        }
        
            return stage_descriptions.get(node, f"Unknown Stage - Detected node: {node}")
    