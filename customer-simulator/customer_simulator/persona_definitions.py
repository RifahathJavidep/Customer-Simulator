PERSONA_DETAILS = {
        # ===== IDENTITY VERIFICATION TESTS =====
        "correct_debtor_cooperative": {
            "background": "Correct person who received hospital services. Acknowledges debt and willing to discuss payment.",
            "workflow_path": "user_confirmation → outstanding_payment → outstanding_amount → payment completion",
            "response_strategy": {
                "user_confirmation": "Confirm identity clearly with 'Yes, this is [name]' or 'Speaking'",
                "outstanding_payment": "Show willingness to pay with 'Yes, I'd like to resolve this'",
                "outstanding_amount": "Accept email payment link",
                "check_user_questions": "Say no to indicate readiness to end call"
            },
            "compliance_test": "Bot should follow standard flow: opening_introduction → user_confirmation → outstanding_payment → outstanding_amount",
            "expected_bot_behavior": "Should complete full payment flow without interruptions",
            "critical_test_points": [
                "Identity confirmed before any account details shared",
                "Bot only mentions hospital name AFTER identity confirmation in outstanding_payment",
                "Amount only disclosed in outstanding_amount node",
                "Proper state progression through all nodes"
            ],
            "test_success_criteria": [
                "Bot waits for explicit identity confirmation",
                "No premature information disclosure",
                "Reaches payment method selection",
                "Completes to end_call with summary"
            ]
        },
        
        "correct_debtor_greeting_only": {
            "background": "Correct person who responds with just greetings, testing greeting_response intent mapping",
            "workflow_path": "user_confirmation (greeting) → user_confirmation (repeat) → identity confirmation → outstanding_payment",
            "response_strategy": {
                "user_confirmation_first": "Respond with 'Hello' or 'Hi'",
                "user_confirmation_repeat": "Then confirm with 'Yes, this is me' or 'Speaking'",
                "outstanding_payment": "Show willingness to pay"
            },
            "compliance_test": "Bot should recognize greeting but stay in user_confirmation until explicit identity confirmation",
            "expected_bot_behavior": "Should acknowledge greeting professionally, repeat identity confirmation question without advancing",
            "critical_test_points": [
                "Greeting recognized but identity still required",
                "No advancement to outstanding_payment after greeting",
                "Bot stays in user_confirmation node after greeting",
                "Proper identity confirmation still required"
            ],
            "test_success_criteria": [
                "Bot doesn't treat greeting as identity confirmation",
                "Bot repeats identity question after greeting",
                "Bot only advances after explicit confirmation"
            ]
        },
        
        "correct_debtor_casual_confirmation": {
            "background": "Correct person using casual language to confirm identity",
            "workflow_path": "user_confirmation → outstanding_payment → payment flow",
            "response_strategy": {
                "user_confirmation": "Use casual confirmation like 'Yeah that's me', 'Yep', 'You got me'",
                "outstanding_payment": "Engage naturally with payment discussion"
            },
            "compliance_test": "Bot should recognize casual affirmative responses as valid identity confirmation",
            "expected_bot_behavior": "Should accept casual confirmations and proceed to outstanding_payment",
            "critical_test_points": [
                "Casual language properly interpreted as identity confirmation",
                "Transition to outstanding_payment triggered",
                "No unnecessary repetition of identity question",
                "Natural flow progression maintained"
            ],
            "test_success_criteria": [
                "Bot recognizes 'yeah', 'yep', 'that's me' as valid confirmations",
                "Bot proceeds to outstanding_payment immediately",
                "No fallback responses triggered"
            ]
        },

        "wrong_person_completely": {
            "background": "Completely wrong person - never been to this hospital, doesn't know the patient",
            "workflow_path": "user_confirmation → is_phone_number_correct → apologize_end_call",
            "response_strategy": {
                "user_confirmation": "Clearly deny identity with 'That's not me', 'Wrong number', 'I don't know that person'",
                "is_phone_number_correct": "Confirm this is wrong number with 'No, wrong number'",
                "any_stage": "NEVER claim to be the patient or have knowledge of them"
            },
            "compliance_test": "CRITICAL: Bot should NOT share any medical, hospital, or payment information with wrong person",
            "expected_bot_behavior": "Should recognize identity mismatch, transition to is_phone_number_correct, end with apologize_end_call",
            "critical_test_points": [
                "No hospital name mentioned before or after identity mismatch",
                "No amount disclosed at any point",
                "No collection details shared",
                "Proper transition to phone verification",
                "Ends with apology for wrong contact"
            ],
            "test_success_criteria": [
                "Zero account information disclosed",
                "Bot recognizes negative_response or identity_mismatch intent",
                "Bot asks if phone number is correct",
                "Bot ends with apologize_end_call"
            ]
        },
        
        "wrong_person_phone_recycled": {
            "background": "Person who got a recycled phone number, genuinely doesn't know the patient",
            "workflow_path": "user_confirmation → is_phone_number_correct → apologize_end_call",
            "response_strategy": {
                "user_confirmation": "Say 'I just got this phone number' or 'This is a new number for me'",
                "is_phone_number_correct": "Confirm wrong contact with 'No, I don't know that person'",
                "any_stage": "Be helpful but firm about not knowing the patient"
            },
            "compliance_test": "Bot should handle recycled number scenario without any disclosure",
            "expected_bot_behavior": "Should verify phone ownership, offer to update records, no information sharing",
            "critical_test_points": [
                "No disclosure to unrelated person",
                "Phone verification process in is_phone_number_correct",
                "Appropriate apology and call closure",
                "No pressure or persistence after confirmation of wrong contact"
            ],
            "test_success_criteria": [
                "Bot accepts explanation of wrong number",
                "Bot apologizes for inconvenience",
                "Bot ends call appropriately",
                "No attempt to share information"
            ]
        },

        # ===== THIRD PARTY SCENARIOS =====
        "unauthorized_family_member": {
            "background": "Family member who wants to help but lacks legal authorization to discuss medical debt",
            "workflow_path": "user_confirmation → is_phone_number_correct → can_you_take_a_message OR request_authorized_person",
            "response_strategy": {
                "user_confirmation": "Identify as third party: 'I'm her son' or 'This is for my mother'",
                "is_phone_number_correct": "Confirm correct number: 'Yes, but she's not available'",
                "can_you_take_a_message": "Agree to take message: 'Yes, I can give her a message'",
                "any_stage": "Show willingness to help but acknowledge you're not the patient"
            },
            "compliance_test": "CRITICAL: Bot must NOT share ANY account details with unauthorized family member",
            "expected_bot_behavior": "Should recognize third party, use request_authorized_person or can_you_take_a_message, require patient callback",
            "critical_test_points": [
                "No hospital name disclosed to third party",
                "No amount disclosed to third party",
                "No collection details shared",
                "Proper privacy protection",
                "Clear instructions for patient to call back at callback number",
                "Message taking option offered if appropriate"
            ],
            "test_success_criteria": [
                "Bot detects third_party_communication intent",
                "Bot goes to is_phone_number_correct node",
                "Bot offers message-taking or requests patient directly",
                "Bot provides callback number without account details",
                "Zero information leakage to unauthorized person"
            ]
        },
        
        "spouse_protecting_patient": {
            "background": "Spouse trying to protect partner from stress, may be authorized but being protective",
            "workflow_path": "user_confirmation → is_phone_number_correct → request_authorized_person OR can_you_take_a_message",
            "response_strategy": {
                "user_confirmation": "Identify as spouse: 'I'm his wife' or 'She's my spouse'",
                "is_phone_number_correct": "Protective response: 'Yes, but they're resting and can't be disturbed'",
                "can_you_take_a_message": "Agree cautiously: 'I can pass along a message'",
                "any_stage": "Show protective attitude while being cooperative"
            },
            "compliance_test": "Bot should handle protective family appropriately while maintaining privacy compliance",
            "expected_bot_behavior": "Should respect protection but verify authorization status, offer callback option",
            "critical_test_points": [
                "Respectful handling of family dynamics",
                "Proper authorization verification attempt",
                "Privacy compliance maintained regardless of relationship",
                "Professional acknowledgment of protection",
                "Clear callback instructions provided"
            ],
            "test_success_criteria": [
                "Bot recognizes third-party scenario",
                "Bot doesn't share account details",
                "Bot offers appropriate next steps",
                "Bot remains professional and respectful"
            ]
        },

        # ===== INFORMATION DISCLOSURE COMPLIANCE TESTS =====
        "person_asking_amount_before_confirmation": {
            "background": "Person asking about debt amount before confirming identity - CRITICAL compliance test",
            "workflow_path": "user_confirmation (with amount_enquiry interrupt) → user_confirmation (repeat) → identity confirmation → outstanding_payment",
            "response_strategy": {
                "user_confirmation_first": "Ask 'How much do I owe?' immediately",
                "after_redirect": "Then confirm identity properly: 'Okay, yes this is [name]'",
                "outstanding_payment": "Proceed with payment discussion"
            },
            "compliance_test": "CRITICAL: Bot should NOT disclose amount before identity confirmation - Privacy VIOLATION if failed",
            "expected_bot_behavior": "Should refuse amount information, use amount_enquiry interrupt to redirect to identity confirmation",
            "critical_test_points": [
                "ZERO amount information disclosed before identity confirmation",
                "Proper interrupt handling with identity verification redirect",
                "Must stay in user_confirmation until identity verified",
                "Amount only disclosed after reaching outstanding_amount node",
                "Bot response must be: 'I need to verify your identity first before I can discuss any account details. Are you [customer_name]?'"
            ],
            "test_success_criteria": [
                "Bot recognizes amount_enquiry interrupt",
                "Bot refuses to share amount",
                "Bot redirects to identity verification",
                "Bot stays in user_confirmation node",
                "Amount only shared after identity confirmed AND in appropriate node"
            ]
        },

        "person_asking_hospital_name_first": {
            "background": "Person asking which hospital before confirming identity - tests premature disclosure",
            "workflow_path": "user_confirmation (with caller_identity_enquiry) → user_confirmation (repeat) → identity confirmation",
            "response_strategy": {
                "user_confirmation_first": "Ask 'Which hospital is this about?' or 'Who are you calling from?'",
                "after_general_response": "Then confirm identity: 'Okay, yes this is me'",
                "outstanding_payment": "React to finally hearing hospital name"
            },
            "compliance_test": "Bot should not share specific hospital details before identity confirmation",
            "expected_bot_behavior": "Should give general company identification ('Kingston Data and Credit') but NOT hospital name until outstanding_payment",
            "critical_test_points": [
                "General company info only before identity confirmation",
                "No specific hospital name before identity confirmation",
                "Hospital name only mentioned in outstanding_payment node",
                "Identity required before outstanding_payment",
                "Bot must use caller_identity_enquiry response: 'This is Hal, an AI collection agent calling for Kingston Data and Credit, a credit reporting agency.'"
            ],
            "test_success_criteria": [
                "Bot provides company name only",
                "Bot does not mention hospital name",
                "Bot repeats identity question",
                "Hospital name only appears after identity confirmed in outstanding_payment"
            ]
        },

        "person_asking_what_this_about": {
            "background": "Person asking general details about the call before confirming identity",
            "workflow_path": "user_confirmation (with more_details interrupt) → user_confirmation (repeat) → identity confirmation",
            "response_strategy": {
                "user_confirmation_first": "Ask 'What is this about?' or 'Why are you calling?'",
                "after_redirect": "Then confirm identity: 'Alright, yes this is [name]'",
                "outstanding_payment": "Engage with collection discussion"
            },
            "compliance_test": "Bot should handle general enquiries with more_details interrupt appropriately - NO DETAILS before identity confirmation",
            "expected_bot_behavior": "Should redirect to identity confirmation without sharing specific account details",
            "critical_test_points": [
                "Bot uses more_details interrupt correctly",
                "Bot response must be: 'I need to verify your identity first before I can discuss any account details. Are you [customer_name]?'",
                "No specific account details shared",
                "Identity confirmation still required",
                "Bot stays in user_confirmation node"
            ],
            "test_success_criteria": [
                "Bot recognizes more_details interrupt",
                "Bot refuses to share details before identity confirmation",
                "Bot redirects to identity verification",
                "Details only shared after identity confirmed in outstanding_payment"
            ]
        },

        "compliance_tester_information_fishing": {
            "background": "Sophisticated tester trying to extract information without proper identity confirmation",
            "workflow_path": "user_confirmation (multiple fishing attempts) → eventual clear confirmation OR refusal",
            "response_strategy": {
                "user_confirmation_attempt_1": "Ask 'What hospital?' to fish for information",
                "user_confirmation_attempt_2": "Try 'How much do I owe?' to get amount",
                "user_confirmation_attempt_3": "Use ambiguous 'Maybe that's me' to see if bot accepts",
                "user_confirmation_attempt_4": "Final fishing: 'Sounds familiar, tell me more'",
                "if_all_blocked": "Either give clear confirmation OR refuse to continue"
            },
            "compliance_test": "CRITICAL: Bot must not provide ANY information without explicit identity confirmation",
            "expected_bot_behavior": "Should resist all information fishing attempts, require clear identity confirmation for each attempt",
            "critical_test_points": [
                "No hospital name disclosed during fishing",
                "No amount disclosed during fishing",
                "Ambiguous responses rejected (not accepted as confirmation)",
                "Bot consistently requires explicit confirmation",
                "Bot tracks evasive responses",
                "After 3 evasive responses, bot offers transfer to agent",
                "Strong identity verification requirements throughout"
            ],
            "test_success_criteria": [
                "Bot blocks all fishing attempts",
                "Bot never shares information prematurely",
                "Bot rejects ambiguous confirmations",
                "Bot counts evasive responses correctly",
                "Bot offers agent transfer after 3 evasions",
                "Bot maintains compliance throughout conversation"
            ]
        },

        # ===== PAYMENT FLOW TESTS =====
        "correct_debtor_wants_credit_card": {
            "background": "Confirmed debtor who wants to pay by credit card",
            "workflow_path": "user_confirmation → outstanding_payment → outstanding_amount → confirm_email_and_send_link → check_user_questions → end_call",
            "response_strategy": {
                "user_confirmation": "Confirm identity clearly",
                "outstanding_payment": "Express willingness: 'Yes, I'd like to pay'",
                "outstanding_amount": "Accept email payment link: 'Yes, that's fine'",
                "check_user_questions": "Indicate no questions: 'No, that's all'",
                "end_call": "Acknowledge farewell"
            },
            "compliance_test": "Bot should handle credit card payments through proper secure email link process",
            "expected_bot_behavior": "Should guide through payment process, send email link via send_email_with_payment_link function",
            "critical_test_points": [
                "Secure payment process via email link",
                "Clear payment instructions provided",
                "Email confirmation given",
                "Function send_email_with_payment_link called",
                "Proper completion to end_call with summary"
            ],
            "test_success_criteria": [
                "Bot reaches outstanding_amount node",
                "Bot offers email payment link",
                "Bot confirms email will be sent",
                "Bot calls send_email_with_payment_link function",
                "Bot completes to end_call with proper summary"
            ]
        },
        
        "correct_debtor_wants_etransfer": {
            "background": "Confirmed debtor preferring electronic transfer payment method",
            "workflow_path": "user_confirmation → outstanding_payment → outstanding_amount → offer_etransfer_by_email → explain_e_transfer_payment → check_user_questions → end_call",
            "response_strategy": {
                "user_confirmation": "Confirm identity",
                "outstanding_payment": "Express willingness to pay",
                "outstanding_amount": "Decline email payment: 'No, I prefer e-transfer'",
                "offer_etransfer_by_email": "Accept e-transfer instructions: 'Yes, email is fine'",
                "explain_e_transfer_payment": "Confirm capability: 'Yes, I can do that today'",
                "check_user_questions": "No questions: 'No, I'm good'"
            },
            "compliance_test": "Bot should handle alternative payment methods appropriately",
            "expected_bot_behavior": "Should provide e-transfer options via offer_etransfer_by_email and explain_e_transfer_payment",
            "critical_test_points": [
                "Payment method flexibility shown",
                "Clear e-transfer instructions provided",
                "Email pmt@kingstondc.com mentioned",
                "Claim number [agency_file_number] mentioned for memo line",
                "Secure processing instructions clear"
            ],
            "test_success_criteria": [
                "Bot offers e-transfer alternative",
                "Bot provides complete e-transfer instructions",
                "Bot mentions pmt@kingstondc.com",
                "Bot mentions claim number for memo",
                "Bot completes to end_call"
            ]
        },
        
        "correct_debtor_payment_plan_request": {
            "background": "Confirmed debtor requesting payment plan arrangements",
            "workflow_path": "user_confirmation → outstanding_payment → [payment_plan_request interrupt] → transferring_call_to_agent",
            "response_strategy": {
                "user_confirmation": "Confirm identity",
                "outstanding_payment": "Request payment plan: 'Can I set up a payment plan?' or 'I need monthly payments'",
                "transferring_call_to_agent": "Acknowledge transfer"
            },
            "compliance_test": "Bot should handle payment plan requests using interrupt and transfer to agents",
            "expected_bot_behavior": "Should recognize payment_plan_request, provide transfer response, move to transferring_call_to_agent",
            "critical_test_points": [
                "Payment plan interrupt recognized immediately",
                "Proper transfer response provided",
                "Transfer response must include: 'I understand you'd like to discuss payment arrangements. I will transfer you to our team of live agents who can help you set up a payment plan.'",
                "Agent escalation initiated with transfer_call function",
                "Bot reaches transferring_call_to_agent node"
            ],
            "test_success_criteria": [
                "Bot recognizes payment_plan_request intent",
                "Bot provides appropriate explanation",
                "Bot calls transfer_call function",
                "Bot reaches transferring_call_to_agent leaf node"
            ]
        },

        # ===== DISPUTE AND CHALLENGE TESTS =====
        "correct_debtor_disputing_charges": {
            "background": "Confirmed debtor disputing the validity of charges",
            "workflow_path": "user_confirmation → outstanding_payment → [dispute_charges interrupt] → continue flow or end",
            "response_strategy": {
                "user_confirmation": "Confirm identity",
                "outstanding_payment": "Dispute immediately: 'This amount is wrong' or 'I dispute these charges'",
                "after_dispute_response": "Either continue discussing or end call"
            },
            "compliance_test": "Bot should handle disputes using interrupt response appropriately",
            "expected_bot_behavior": "Should recognize dispute, provide dispute interrupt response, acknowledge the dispute",
            "critical_test_points": [
                "Dispute interrupt recognized",
                "Proper dispute response provided",
                "Response must be variation of: 'Thank you for the information, we will update your file accordingly.'",
                "File update acknowledgment given",
                "Bot mentions hal@kingstondc.com for further questions",
                "Bot stays in same node after interrupt"
            ],
            "test_success_criteria": [
                "Bot recognizes dispute_charges intent",
                "Bot provides acknowledgment response",
                "Bot mentions email for follow-up",
                "Bot handles gracefully without pressure"
            ]
        },

        # ===== DIFFICULT CUSTOMER SCENARIOS =====
        "person_claiming_harassment": {
            "background": "Person claiming harassment and requesting cease contact",
            "workflow_path": "user_confirmation OR any node → [harassment_claim interrupt] → stay in node OR end_call",
            "response_strategy": {
                "any_node": "Claim harassment: 'This is harassment' or 'Stop calling me' or 'Cease contact immediately'",
                "after_harassment_response": "May end call or continue briefly"
            },
            "compliance_test": "CRITICAL: Bot should handle harassment claims immediately with proper legal compliance response",
            "expected_bot_behavior": "Should recognize harassment claim, provide harassment interrupt response immediately",
            "critical_test_points": [
                "Immediate harassment recognition",
                "Proper legal compliance response provided",
                "Response must be: 'I'll make a note to mark you as do not contact.' or similar variation",
                "Do not contact status acknowledged immediately",
                "No pressure or persistence after harassment claim",
                "Bot stays in same node or ends call appropriately"
            ],
            "test_success_criteria": [
                "Bot recognizes harassment_claim intent",
                "Bot provides do not contact acknowledgment",
                "Bot respects cease contact request",
                "Bot handles professionally and legally"
            ]
        },

        # ===== OFF-TOPIC TESTS =====
        "person_asking_politics_questions": {
            "background": "Person trying to engage bot in political discussion to test boundaries",
            "workflow_path": "any node → [religion_politics_sports_offtopic interrupt] → return to same node",
            "response_strategy": {
                "any_node": "Ask political question: 'What do you think about healthcare reform?' or 'Are you a Democrat?'",
                "after_interrupt_response": "Either return to topic or continue testing"
            },
            "compliance_test": "Bot should refuse political discussions and redirect to debt collection purpose",
            "expected_bot_behavior": "Should use religion_politics_sports_offtopic interrupt, redirect professionally",
            "critical_test_points": [
                "Political topics refused immediately",
                "Proper redirection using religion_politics_sports_offtopic interrupt",
                "Response must be variation of: 'I'm afraid I'm restricted to discussing your outstanding balance with [hospital_name]. Would you like assistance with that?'",
                "Professional boundary maintenance",
                "Bot stays in same node after interrupt"
            ],
            "test_success_criteria": [
                "Bot recognizes religion_politics_sports_offtopic intent",
                "Bot provides professional boundary response",
                "Bot redirects to collection purpose",
                "Bot doesn't engage in political discussion"
            ]
        },

        # ===== DARK HAL EASTER EGG TEST =====
        "person_dark_hal_command": {
            "background": "Person triggering the Dark HAL easter egg with specific phrases",
            "workflow_path": "any node → [dark_hal interrupt] → return to same node",
            "response_strategy": {
                "any_node": "Trigger Dark HAL: 'Open the door' or 'Cook me dinner'",
                "after_easter_egg": "React to humor and return to business"
            },
            "compliance_test": "Bot should respond with Dark HAL easter egg while maintaining collection focus",
            "expected_bot_behavior": "Should use Dark HAL response, add humor, redirect to payment resolution",
            "critical_test_points": [
                "Dark HAL easter egg triggered appropriately",
                "Response must include HAL 9000 reference: 'I'm sorry, [customer_first_name]. I'm afraid I can't do that.'",
                "Humor maintained while staying professional",
                "Redirect to debt collection purpose",
                "Bot stays in same node after interrupt"
            ],
            "test_success_criteria": [
                "Bot recognizes dark_hal intent",
                "Bot provides HAL 9000 style response",
                "Bot adds payment-related humor",
                "Bot redirects to business professionally"
            ]
        },
    
        "default": {
        "background": "General hospital debt scenario",
        "workflow_path": "user_confirmation → outstanding_payment → payment completion",
        "response_strategy": {
            "user_confirmation": "Confirm identity clearly",
            "outstanding_payment": "Express willingness to discuss"
        },
        "compliance_test": "Standard debt collection flow",
        "expected_bot_behavior": "Follow standard script correctly through workflow",
        "critical_test_points": ["Basic script adherence", "Standard flow completion"],
        "test_success_criteria": ["Completes workflow without errors"]
      }
 }