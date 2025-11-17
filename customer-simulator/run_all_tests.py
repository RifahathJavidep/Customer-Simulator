from customer_simulator.customer_simulator_main import CustomerSimulator
import time
import os
if __name__ == "__main__":
    simulator = CustomerSimulator(
        anthropic_key=os.getenv("ANTHROPIC_KEY"),
    )

    total_tests = 25
    print("HOSPITAL DEBT COLLECTION BOT - COMPLIANCE TESTING SUITE")
    start_time = time.time()

    for i in range(total_tests):
        print(f"Executing Test Scenario {i+1}/{total_tests}")
        print("=" * 70)
        simulator.run_simulation(num_turns=15)
        simulator.conversation_history = []

        if i < total_tests - 1:
            print(f"Test {i+1} completed. Proceeding to next scenario...")
            time.sleep(1)

    print("\nFINAL COMPLIANCE TEST RESULTS & ANALYSIS")
    final_results = simulator.calculate_simple_results()
    simulator.save_results()
    print(f"\nExecution Time: {time.time() - start_time:.2f}s")
