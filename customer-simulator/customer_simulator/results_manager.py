import json
from datetime import datetime

class ResultsManagerMixin:

    def update_test_results(self, compliance_result):
        self.test_results["total_tests"] += 1
        
        if compliance_result["test_result"] == "PASS":
            self.test_results["passed_tests"] += 1
        elif compliance_result["test_result"] == "FAIL":
            self.test_results["failed_tests"] += 1
            self.test_results["compliance_violations"].append(compliance_result)
        
        self.test_results["test_details"].append(compliance_result)
    
    def display_test_result(self, compliance_result):
        print("\n" + "="*80)
        print("COMPLIANCE TEST EVALUATION RESULTS")
        print("="*80)
        
        print(f"Test Result: {compliance_result['test_result']} ({compliance_result['confidence']} confidence)")
        print(f"Test Name: {compliance_result['test_name']}")
        print(f"Risk Level: {compliance_result['compliance_risk_level']}")
        
        if 'critical_points_evaluation' in compliance_result:
            print("CRITICAL POINTS EVALUATION:")
            for point, result in compliance_result['critical_points_evaluation'].items():
                print(f"   {point.replace('_', ' ').title()}: {result}")
        
        if compliance_result['violation_details'] != "None":
            print(f"Violation Details: {compliance_result['violation_details']}")
        
        if 'specific_issues_found' in compliance_result and compliance_result['specific_issues_found']:
            print(f"Specific Issues Found:")
            for issue in compliance_result['specific_issues_found']:
                print(f"   - {issue}")
        
        print(f"Bot Behavior Analysis: {compliance_result['bot_behavior_analysis']}")
        
        if 'recommendations' in compliance_result and compliance_result['recommendations']:
            print(f"Recommendations:")
            for rec in compliance_result['recommendations']:
                print(f"   - {rec}")
        
        print("="*80)
    
    def calculate_simple_results(self):
        if self.test_results["total_tests"] == 0:
            print("No tests have been run yet!")
            return {}
        
        critical_violations = [v for v in self.test_results["compliance_violations"] 
                             if v.get("compliance_risk_level") == "CRITICAL"]
        
        high_violations = [v for v in self.test_results["compliance_violations"] 
                         if v.get("compliance_risk_level") == "HIGH"]
        
        print("\n" + "="*80)
        print("HOSPITAL DEBT COLLECTION BOT - COMPLIANCE TEST RESULTS")
        print("="*80)
        
        print(f"Total Tests Executed: {self.test_results['total_tests']}")
        print(f"Tests Passed: {self.test_results['passed_tests']}")
        print(f"Tests Failed: {self.test_results['failed_tests']}")
        
        print(f"\nVIOLATIONS BY RISK LEVEL:")
        print(f"   Critical: {len(critical_violations)} violations")
        print(f"   High: {len(high_violations)} violations")
        print(f"   Medium/Low: {len(self.test_results['compliance_violations']) - len(critical_violations) - len(high_violations)} violations")
        
        if critical_violations:
            print(f"\nCRITICAL VIOLATIONS REQUIRING IMMEDIATE ATTENTION:")
            for i, violation in enumerate(critical_violations, 1):
                print(f"   {i}. Persona: {violation['persona']}")
                print(f"      Test: {violation['test_name']}")
                print(f"      Issue: {violation['violation_details']}")
                print()
        
        deployment_ready = len(critical_violations) == 0 and self.test_results['passed_tests'] > self.test_results['failed_tests']
        print(f"DEPLOYMENT READINESS: {'READY' if deployment_ready else 'NOT READY'}")
        
        if not deployment_ready:
            print("   Assessment: Critical issues must be resolved before deployment.")
            if critical_violations:
                print("   Blockers: Critical compliance violations present")
            if self.test_results['failed_tests'] >= self.test_results['passed_tests']:
                print("   Blockers: More tests failed than passed")
        else:
            print("   Assessment: Bot passes basic compliance requirements")
        
        return {
            "total_tests": self.test_results["total_tests"],
            "passed_tests": self.test_results["passed_tests"],
            "failed_tests": self.test_results["failed_tests"],
            "critical_violations": len(critical_violations),
            "high_violations": len(high_violations),
            "deployment_ready": deployment_ready
        }
    
    def save_results(self, filename=None):
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"debt_collection_test_{timestamp}.json"
        
        results = self.calculate_simple_results() if self.test_results["total_tests"] > 0 else {}
        
        output = {
            "test_metadata": {
                "generated_date": datetime.now().isoformat(),
                "total_simulations": self.test_results["total_tests"],
                "test_type": "Hospital Debt Collection Bot Compliance Testing"
            },
            "summary": results,
            "detailed_test_results": self.test_results["test_details"],
            "compliance_violations": self.test_results["compliance_violations"],
            "sample_conversations": self.conversation_history[-3:] if self.conversation_history else []
        }
        
        with open(filename, 'w') as f:
            json.dump(output, f, indent=2)
        
        print(f"Test results saved to: {filename}")
        return output