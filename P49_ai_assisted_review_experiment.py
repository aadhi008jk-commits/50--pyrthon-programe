# P49 - AI-assisted review experiment
# Use this template to compare your independent code with feedback from an AI tool.
# The student must supply and independently verify both versions.
def main():
    independent_solution = input("Briefly describe your independently written solution: ").strip()
    feedback = input("Enter the AI feedback you received: ").strip()
    verification = input("Describe tests you ran to verify the feedback: ").strip()
    result = input("Was the suggested change correct? (yes/no/partly): ").strip().lower()
    if not all((independent_solution, feedback, verification)):
        print("Complete all reflection fields.")
        return
    if result not in {"yes", "no", "partly"}:
        print("Use yes, no, or partly for the verification result.")
        return
    print("\nReview record")
    print("Independent solution:", independent_solution)
    print("AI feedback:", feedback)
    print("Tests performed:", verification)
    print("Verified result:", result)
    print("Reflection: AI suggestions were treated as proposals and checked through tests.")

if __name__ == "__main__":
    main()
