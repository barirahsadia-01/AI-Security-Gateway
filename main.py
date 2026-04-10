from injection import detect_injection
from pii_detector import detect_pii, mask_pii
from policy import policy_decision

if __name__ == "__main__":
    print("=== AI Security Gateway ===")
    print("Type your message (or 'quit' to exit)\n")

    while True:
    
        user_input = input("Enter your message: ").strip()
        if user_input.lower() == "quit":
            print("Goodbye!")
            break

        inj = detect_injection(user_input)
        pii = detect_pii(user_input)
        decision = policy_decision(inj["injection_score"], pii)
        masked = mask_pii(user_input, pii)

        print(f"  Decision        : {decision}")
        print(f"  Injection Score : {inj['injection_score']}")
        print(f"  Matched         : {inj['matched_patterns']}")
        print(f"  PII Found       : {[r.entity_type for r in pii]}")
        print(f"  Masked Output   : {masked}")
        print(f"  Latency         : {inj['latency_ms']} ms")
        print("-" * 45)