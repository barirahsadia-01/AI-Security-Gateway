import tkinter as tk
from tkinter import font
from injection import detect_injection
from pii_detector import detect_pii, mask_pii
from policy import policy_decision

def analyze():
    user_input = text_input.get("1.0", tk.END).strip()
    if not user_input:
        return
    inj = detect_injection(user_input)
    pii = detect_pii(user_input)
    decision = policy_decision(inj["injection_score"], pii)
    masked = mask_pii(user_input, pii)

    if decision == "BLOCK":
        decision_label.config(text="  Decision: BLOCK  ", fg="#f87171", bg="#450a0a")
    elif decision == "MASK":
        decision_label.config(text="  Decision: MASK  ", fg="#fb923c", bg="#451a03")
    else:
        decision_label.config(text="  Decision: ALLOW  ", fg="#4ade80", bg="#052e16")

    score_val.config(text=str(inj["injection_score"]))
    matched_val.config(text=str(inj["matched_patterns"]) if inj["matched_patterns"] else "None")
    pii_val.config(text=str([r.entity_type for r in pii]) if pii else "None")
    masked_val.config(text=masked)
    latency_val.config(text=f"{inj['latency_ms']} ms")

def clear():
    text_input.delete("1.0", tk.END)
    decision_label.config(text="  Waiting for input...  ", fg="#94a3b8", bg="#1e293b")
    for v in [score_val, matched_val, pii_val, masked_val, latency_val]:
        v.config(text="-")

BG     = "#1a1a2e"
CARD   = "#16213e"
ACCENT = "#7c3aed"
TEXT   = "#e0e0e0"
MUTED  = "#888888"
INPUT  = "#0f3460"

window = tk.Tk()
window.title("AI Security Gateway")
window.geometry("650x600")
window.configure(bg=BG)
window.resizable(False, False)

title_font  = font.Font(family="Helvetica", size=18, weight="bold")
label_font  = font.Font(family="Helvetica", size=10)
result_font = font.Font(family="Helvetica", size=11)
bold_font   = font.Font(family="Helvetica", size=11, weight="bold")
muted_font  = font.Font(family="Helvetica", size=9)

tk.Label(window, text="AI Security Gateway",
         font=title_font, bg=BG,
         fg="#a78bfa").pack(pady=(20, 2))

tk.Label(window, text="Protect your LLM from attacks and data leaks",
         font=muted_font, bg=BG,
         fg=MUTED).pack(pady=(0, 15))

input_frame = tk.Frame(window, bg=CARD, padx=15, pady=12)
input_frame.pack(fill="x", padx=20, pady=(0, 10))

tk.Label(input_frame, text="ENTER YOUR MESSAGE",
         font=muted_font, bg=CARD,
         fg=MUTED).pack(anchor="w")

text_input = tk.Text(input_frame, height=4, width=60,
                     font=result_font, bg=INPUT,
                     fg=TEXT, insertbackground=TEXT,
                     relief="flat", padx=8, pady=8,
                     borderwidth=0)
text_input.pack(fill="x", pady=(5, 0))

btn_frame = tk.Frame(window, bg=BG)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="  Analyze  ",
          command=analyze, bg=ACCENT,
          fg="white", font=bold_font,
          padx=25, pady=7, relief="flat",
          cursor="hand2", borderwidth=0).pack(side=tk.LEFT, padx=8)

tk.Button(btn_frame, text="  Clear  ",
          command=clear, bg="#374151",
          fg="#aaaaaa", font=bold_font,
          padx=25, pady=7, relief="flat",
          cursor="hand2", borderwidth=0).pack(side=tk.LEFT, padx=8)

result_frame = tk.Frame(window, bg=CARD, padx=15, pady=15)
result_frame.pack(fill="x", padx=20, pady=(0, 10))

decision_label = tk.Label(result_frame,
                           text="  Waiting for input...  ",
                           font=bold_font, fg="#94a3b8",
                           bg="#1e293b", padx=15, pady=6)
decision_label.pack(anchor="w", pady=(0, 12))

def make_row(parent, key):
    row = tk.Frame(parent, bg=CARD)
    row.pack(fill="x", pady=4)
    tk.Label(row, text=key, font=muted_font,
             bg=CARD, fg=MUTED, width=20,
             anchor="w").pack(side=tk.LEFT)
    val = tk.Label(row, text="-", font=result_font,
                   bg=CARD, fg=TEXT, anchor="w",
                   wraplength=380, justify="left")
    val.pack(side=tk.LEFT)
    return val

score_val   = make_row(result_frame, "Injection Score")
matched_val = make_row(result_frame, "Matched Patterns")
pii_val     = make_row(result_frame, "PII Found")
masked_val  = make_row(result_frame, "Masked Output")
latency_val = make_row(result_frame, "Latency")

window.mainloop()