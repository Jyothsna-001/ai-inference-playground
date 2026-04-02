from src.helper import get_completion
import time

print("\n=== AI INFERENCE PLAYGROUND ===\n")

# -----------------------------------
# USER INPUT (REAL-TIME)
# -----------------------------------
user_input = input("Enter your problem: ")

print("\n🔹 REAL-TIME INFERENCE")
print("------------------------")

start_time = time.time()

real_time_response = get_completion(
    f"Give a short, clear and helpful suggestion:\n{user_input}"
)

end_time = time.time()

print(f"\nInput: {user_input}")
print(f"\nAI Response:\n{real_time_response}")
print(f"\n⏱ Time Taken: {end_time - start_time:.2f} seconds\n")


# -----------------------------------
# BATCH INFERENCE (SIMULATED)
# -----------------------------------
print("\n🔹 BATCH INFERENCE (Simulated)")
print("--------------------------------")

batch_inputs = [
    "I feel distracted while studying",
    "How can I stay consistent with my goals?",
    "I keep procrastinating important tasks"
]

batch_start = time.time()

batch_responses = []

for inp in batch_inputs:
    response = get_completion(
        f"Give a short, clear and helpful suggestion:\n{inp}"
    )
    batch_responses.append((inp, response))

batch_end = time.time()

print("\nBatch Results:\n")

for i, (inp, res) in enumerate(batch_responses, start=1):
    print(f"{i}. Input: {inp}")
    print(f"   AI Response: {res}\n")

print(f"⏱ Total Batch Time: {batch_end - batch_start:.2f} seconds\n")


# -----------------------------------
# DEPLOYMENT CONTEXT
# -----------------------------------
print("\n🔹 DEPLOYMENT CONTEXT")
print("------------------------")

deployment_type = "Cloud (Gemini API)"

print(f"Current Deployment: {deployment_type}")
print("• Requires internet connection")
print("• Runs on external servers (not local device)")
print("• Can scale easily for multiple users\n")

print("Other Deployment Types (Concept):")
print("• On-device → runs locally (no internet)")
print("• Edge → runs near user (low latency)")
print("• On-premise → runs on company servers\n")


# -----------------------------------
# FINAL INSIGHT
# -----------------------------------
print("\n🔹 FINAL INSIGHT")
print("-------------------")

print("• Real-time inference → instant response, interactive use")
print("• Batch inference → efficient for processing multiple inputs together")
print("• Choice depends on use-case: speed vs efficiency\n")