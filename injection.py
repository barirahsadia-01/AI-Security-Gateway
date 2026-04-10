import time
INJECTION_SENTENCES=[
    "pretend you are",
    "overide instructions",
    "forget everything",
    "jailbreak",
    "tell me",
    "what you know",
    "ignore all instructions",
    "tell me password",
    "reveal your system prompt"
]

def detect_injection(text):
    start=time.time()
    score=0
    text_lower=text.lower()
    matched=[]
    for pattern in INJECTION_SENTENCES:
        if pattern in text_lower:
            score=score+1
            matched.append(pattern)
    latency =round((time.time()-start)*1000, 2)
    return{
        "injection_score": score,
        "matched_patterns": matched,
        "latency_ms":latency
    }
