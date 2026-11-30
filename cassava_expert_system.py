"""
======================================================================
  CASSAVA DISEASE EXPERT SYSTEM PROTOTYPE FOR Smallholder Farmers / Village Extension Workers in Uganda
  
  Notes:
  i.   Knowledge base is clearly separated into KNOWLEDGE_BASE dictionary.
  ii.  Inference strategy is Forward Chaining.
  iii. Tkinter GUI handles plain language questions with 'yes', 'no', 'don't know' answers.
  iv.  Explanation facilities ('Why are you asking?' and 'How did you conclude?').
  v.   Uncertainty handling via certainty factors & combined confidence scores.
======================================================================
"""

import tkinter as tk
from tkinter import scrolledtext

# ======================================================================
# SECTION 1: KNOWLEDGE BASE (Separated Data Structure)
# ======================================================================
KNOWLEDGE_BASE = {
    "metadata": {
        "title": "Ugandan Cassava Disease Knowledge Base",
        "version": "4.0-coursework-final",
        "sources": [
            "National Agricultural Research Organisation (NARO), Uganda",
            "Makerere University Agricultural Research Institute (MUARIK)",
            "International Institute of Tropical Agriculture (IITA)"
        ]
    },
    "diseases": {
        "CMD": {
            "name": "Cassava Mosaic Disease (CMD)",
            "description": "A common viral disease that causes yellow and green patches on leaves, twisting, and poor plant growth, leading to big harvest losses in Uganda.",
            "management": "Plant clean, healthy stem cuttings from trusted sources. Immediately pull out and burn badly infected plants. Grow resistant varieties like NAROCASS 1 or NASE series.",
            "source": "NARO / IITA Cassava Production Guidelines"
        },
        "CBSD": {
            "name": "Cassava Brown Streak Disease (CBSD)",
            "description": "A very dangerous viral disease causing dark brown wounds on stems and dry, inedible brown rot inside the cassava tubers.",
            "management": "Use certified disease-free planting sticks. Harvest early if you suspect rot. Keep your garden clean and control whitefly vectors.",
            "source": "NARO / Mukono ZARDI"
        },
        "CGM": {
            "name": "Cassava Green Mite (CGM)",
            "description": "Tiny pests that attack young leaves during dry weather, turning them yellow and giving the top of the plant a withered, candle-like look.",
            "management": "Plant early when the rains start so crops grow strong before the dry season. Encourage natural predators or use resistant varieties.",
            "source": "IITA Pest Management Guide"
        }
    },
    "symptoms": [
        {
            "id": "s1",
            "text": "Do your young cassava leaves have yellow and green patches (like a mosaic) or look twisted and curled?",
            "help_text": "Helps check for Cassava Mosaic Disease (CMD), which changes leaf color and shape."
        },
        {
            "id": "s2",
            "text": "Are there dark brown streaks, wounds, or dead patches visible on the main stems or branches?",
            "help_text": "A key warning sign for Cassava Brown Streak Disease (CBSD) stem damage."
        },
        {
            "id": "s3",
            "text": "When you cut open the cassava tubers (roots), do you see dry brown rot or hard brown patches inside?",
            "help_text": "The main internal root sign of severe Cassava Brown Streak Disease (CBSD)."
        },
        {
            "id": "s4",
            "text": "During dry weather, do the top leaves look pale yellow, speckled, or bunched up like a candle tip?",
            "help_text": "Shows damage from Cassava Green Mites (CGM) attacking the plant top."
        },
        {
            "id": "s5",
            "text": "Is the whole plant looking short, stunted, and much smaller than healthy plants nearby?",
            "help_text": "A common sign of advanced plant sickness from viral diseases (CMD or CBSD)."
        }
    ],
    "rules": [
        {
            "id": "r1",
            "disease": "CMD",
            "conditions": {"s1": "yes", "s5": "yes"},
            "certainty": 0.85,
            "explanation": "Yellow patches on leaves combined with overall stunted growth strongly point to Cassava Mosaic Disease."
        },
        {
            "id": "r2",
            "disease": "CMD",
            "conditions": {"s1": "yes"},
            "certainty": 0.65,
            "explanation": "Yellow and green leaf patterns alone give moderate evidence for Cassava Mosaic Disease."
        },
        {
            "id": "r3",
            "disease": "CBSD",
            "conditions": {"s2": "yes", "s3": "yes"},
            "certainty": 0.95,
            "explanation": "Brown stem streaks combined with dry root rot inside tubers are clear signs of Cassava Brown Streak Disease."
        },
        {
            "id": "r4",
            "disease": "CBSD",
            "conditions": {"s2": "yes"},
            "certainty": 0.70,
            "explanation": "Brown stem wounds alone give strong early warning signs for Cassava Brown Streak Disease."
        },
        {
            "id": "r5",
            "disease": "CGM",
            "conditions": {"s4": "yes"},
            "certainty": 0.80,
            "explanation": "Yellow speckled top leaves during dry weather point directly to Cassava Green Mite attack."
        }
    ]
}


# ======================================================================
# SECTION 2: INFERENCE ENGINE (Forward Chaining & Uncertainty
# ======================================================================
class InferenceEngine:
    """
    INFERENCE STRATEGY EXPLANATION (Forward Chaining is chosen because diagnostic sessions begin with data 
    supplied by the user (observed symptoms in the garden). The engine starts 
    from these known facts, matches them against the conditional premises of 
    rules in the knowledge base, and forward-chains to derive conclusions 
    (possible plant diseases, confidence scores, and management advice).
    """
    def __init__(self, kb):
        self.kb = kb
        
    def evaluate(self, user_answers):
        matched_rules = []
        disease_scores = {}
        
        rules = self.kb.get("rules", [])
        diseases = self.kb.get("diseases", {})
        
        for rule in rules:
            rule_id = rule["id"]
            target_disease = rule["disease"]
            conditions = rule["conditions"]
            rule_certainty = rule["certainty"]
            
            # Forward chaining match check (handles yes, no, don't know explicitly)
            rule_satisfied = True
            for symptom_id, required_state in conditions.items():
                user_state = user_answers.get(symptom_id, "dont_know")
                if user_state != required_state:
                    rule_satisfied = False
                    break
                    
            if rule_satisfied and conditions:
                matched_rules.append({
                    "rule_id": rule_id,
                    "disease": target_disease,
                    "certainty": rule_certainty,
                    "explanation": rule["explanation"]
                })
                
                if target_disease not in disease_scores:
                    disease_scores[target_disease] = []
                disease_scores[target_disease].append(rule_certainty)
                
        # Uncertainty handling
        # Combine certainty scores using the MYCIN combination formula: c1 + c2 * (1 - c1)
        results = []
        for disease_code, certs in disease_scores.items():
            combined_cert = certs[0]
            for c in certs[1:]:
                combined_cert = combined_cert + c * (1 - combined_cert)
                
            disease_info = diseases.get(disease_code, {})
            results.append({
                "disease_code": disease_code,
                "name": disease_info.get("name"),
                "description": disease_info.get("description"),
                "management": disease_info.get("management"),
                "source": disease_info.get("source"),
                "certainty_score": round(combined_cert, 2),
                "matched_rules": [m for m in matched_rules if m["disease"] == disease_code]
            })
            
        results.sort(key=lambda x: x["certainty_score"], reverse=True)
        return {
            "diagnoses": results,
            "matched_rules_count": len(matched_rules)
        }


# ======================================================================
# SECTION 3: USER INTERFACE & EXPLANATION FACILITY
# ======================================================================
class CassavaExpertApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Cassava Diseases Expert System")
        self.root.geometry("740x640")
        self.root.minsize(700, 580)
        
        # Color Palette
        self.bg_color = "#f4f7f4"
        self.primary_color = "#2e6930"
        self.primary_dark = "#1e4620"
        self.card_bg = "#ffffff"
        self.text_color = "#333333"
        
        self.root.configure(bg=self.bg_color)
        
        self.engine = InferenceEngine(KNOWLEDGE_BASE)
        self.symptoms = KNOWLEDGE_BASE.get("symptoms", [])
        
        self.current_index = 0
        self.user_answers = {}
        self.latest_result = None
        
        self.create_home_frame()
        self.create_questionnaire_frame()
        self.create_results_frame()
        
        self.show_frame(self.home_frame)

    def show_frame(self, frame):
        self.home_frame.pack_forget()
        self.questionnaire_frame.pack_forget()
        self.results_frame.pack_forget()
        frame.pack(fill="both", expand=True, padx=20, pady=20)

    # --- Home Screen ---
    def create_home_frame(self):
        self.home_frame = tk.Frame(self.root, bg=self.bg_color)
        
        title_lbl = tk.Label(self.home_frame, text="Cassava Diseases Expert System", font=("Helvetica", 20, "bold"), bg=self.bg_color, fg=self.primary_dark)
        title_lbl.pack(anchor="w", pady=(10, 2))
        
        sub_lbl = tk.Label(self.home_frame, text="Ugandan Smallholder Farmer & Extension Worker Support System", font=("Helvetica", 11), bg=self.bg_color, fg="#666666")
        sub_lbl.pack(anchor="w", pady=(0, 15))
        
        card = tk.Frame(self.home_frame, bg=self.card_bg, padx=20, pady=20, relief="solid", bd=1)
        card.pack(fill="both", expand=True, pady=10)
        
        welcome_hdr = tk.Label(card, text="Welcome, User", font=("Helvetica", 14, "bold"), bg=self.card_bg, fg=self.primary_dark)
        welcome_hdr.pack(anchor="w", pady=(0, 10))
        
        desc_text = (
            "Noticing unusual spots, yellowing, wilting, or root rot on your cassava plants?\n\n"
            "This expert system asks you simple, plain-language questions about your garden, "
            "identifies possible crop diseases with confidence ratings, and provides expert management "
            "advice supported by agricultural research in Uganda."
        )
        desc_lbl = tk.Label(card, text=desc_text, font=("Helvetica", 11), bg=self.card_bg, fg=self.text_color, justify="left", wraplength=620)
        desc_lbl.pack(anchor="w", pady=(0, 15))
        
        disc_frame = tk.Frame(card, bg="#fff8e1", padx=15, pady=10, relief="solid", bd=1)
        disc_frame.pack(fill="x", pady=(0, 20))
        disc_lbl = tk.Label(disc_frame, text="Important Notice: This tool provides advisory guidance. For critical field outbreaks, always consult your local agricultural extension officer.", font=("Helvetica", 10), bg="#fff8e1", fg="#8a6d3b", justify="left", wraplength=580)
        disc_lbl.pack(anchor="w")
        
        start_btn = tk.Button(card, text="Start Diagnosis", font=("Helvetica", 12, "bold"), bg=self.primary_color, fg="white", padx=20, pady=10, relief="flat", cursor="hand2", command=self.start_diagnosis)
        start_btn.pack(anchor="e")

    # --- Questionnaire Screen ---
    def create_questionnaire_frame(self):
        self.questionnaire_frame = tk.Frame(self.root, bg=self.bg_color)
        
        self.progress_lbl = tk.Label(self.questionnaire_frame, text="Question 1 of 5", font=("Helvetica", 10, "bold"), bg=self.bg_color, fg="#666666")
        self.progress_lbl.pack(anchor="w", pady=(5, 10))
        
        card = tk.Frame(self.questionnaire_frame, bg=self.card_bg, padx=20, pady=20, relief="solid", bd=1)
        card.pack(fill="both", expand=True, pady=5)
        
        self.q_text_lbl = tk.Label(card, text="Question text goes here...", font=("Helvetica", 13, "bold"), bg=self.card_bg, fg=self.text_color, justify="left", wraplength=620)
        self.q_text_lbl.pack(anchor="w", pady=(0, 20))
        
        ans_frame = tk.Frame(card, bg=self.card_bg)
        ans_frame.pack(fill="x", pady=10)
        
        btn_yes = tk.Button(ans_frame, text="Yes", font=("Helvetica", 11, "bold"), bg="#e8f5e9", fg=self.primary_dark, width=12, pady=8, relief="solid", bd=1, cursor="hand2", command=lambda: self.handle_answer("yes"))
        btn_yes.pack(side="left", padx=5)
        
        btn_no = tk.Button(ans_frame, text="No", font=("Helvetica", 11, "bold"), bg="#ffebee", fg="#c62828", width=12, pady=8, relief="solid", bd=1, cursor="hand2", command=lambda: self.handle_answer("no"))
        btn_no.pack(side="left", padx=5)
        
        btn_dk = tk.Button(ans_frame, text="Don't Know", font=("Helvetica", 11, "bold"), bg="#f5f5f5", fg="#616161", width=12, pady=8, relief="solid", bd=1, cursor="hand2", command=lambda: self.handle_answer("dont_know"))
        btn_dk.pack(side="left", padx=5)
        
        # Explanation Facility 1: "Why are you asking this?"
        why_btn = tk.Button(card, text="Why are you asking this?", font=("Helvetica", 10, "bold"), bg="#e2e8e2", fg=self.primary_dark, relief="flat", cursor="hand2", command=self.toggle_why)
        why_btn.pack(anchor="w", pady=(15, 5))
        
        self.why_text_lbl = tk.Label(card, text="", font=("Helvetica", 10, "italic"), bg="#f0f4f0", fg="#333333", justify="left", wraplength=600, padx=10, pady=8, relief="solid", bd=1)
        
        nav_frame = tk.Frame(card, bg=self.card_bg)
        nav_frame.pack(fill="x", pady=(20, 0))
        
        self.prev_btn = tk.Button(nav_frame, text="Previous", font=("Helvetica", 10), bg="#e0e0e0", fg="#333333", padx=10, relief="flat", command=self.prev_question)
        self.prev_btn.pack(side="left")
        
        restart_q_btn = tk.Button(nav_frame, text="Restart", font=("Helvetica", 10), bg=self.card_bg, fg="#666666", relief="flat", cursor="hand2", command=self.restart_session)
        restart_q_btn.pack(side="right")

    def start_diagnosis(self):
        self.current_index = 0
        self.user_answers = {}
        self.show_frame(self.questionnaire_frame)
        self.render_question()

    def render_question(self):
        if self.current_index >= len(self.symptoms):
            self.run_inference()
            return
            
        symptom = self.symptoms[self.current_index]
        self.progress_lbl.config(text=f"Question {self.current_index + 1} of {len(self.symptoms)}")
        self.q_text_lbl.config(text=symptom["text"])
        
        self.why_text_lbl.pack_forget()
        self.prev_btn.config(state="normal" if self.current_index > 0 else "disabled")

    def handle_answer(self, answer):
        symptom = self.symptoms[self.current_index]
        self.user_answers[symptom["id"]] = answer
        self.current_index += 1
        self.render_question()

    def prev_question(self):
        if self.current_index > 0:
            self.current_index -= 1
            self.render_question()

    def toggle_why(self):
        symptom = self.symptoms[self.current_index]
        help_text = symptom.get("help_text", "This helps distinguish key plant diseases.")
        if self.why_text_lbl.winfo_ismapped():
            self.why_text_lbl.pack_forget()
        else:
            self.why_text_lbl.config(text=f"Why this matters: {help_text}")
            self.why_text_lbl.pack(anchor="w", fill="x", pady=(5, 10))

    def run_inference(self):
        self.latest_result = self.engine.evaluate(self.user_answers)
        self.show_results_frame()
        self.show_frame(self.results_frame)

    # --- Results Screen & Explanation Facility 2 (Requirement iv & v) ---
    def create_results_frame(self):
        self.results_frame = tk.Frame(self.root, bg=self.bg_color)
        
        title_lbl = tk.Label(self.results_frame, text="Diagnostic Results & Management Advice", font=("Helvetica", 16, "bold"), bg=self.bg_color, fg=self.primary_dark)
        title_lbl.pack(anchor="w", pady=(0, 10))
        
        self.results_canvas_frame = tk.Frame(self.results_frame, bg=self.card_bg, relief="solid", bd=1)
        self.results_canvas_frame.pack(fill="both", expand=True, pady=(0, 10))
        
        self.results_text_area = scrolledtext.ScrolledText(self.results_canvas_frame, wrap=tk.WORD, font=("Helvetica", 10), bg=self.card_bg, fg=self.text_color, padx=10, pady=10, relief="flat")
        self.results_text_area.pack(fill="both", expand=True)
        self.results_text_area.config(state="disabled")
        
        action_row = tk.Frame(self.results_frame, bg=self.bg_color)
        action_row.pack(fill="x", pady=5)
        
        # Explanation Facility 2: "How did you reach this conclusion?"
        how_btn = tk.Button(action_row, text="How did you reach this conclusion?", font=("Helvetica", 10, "bold"), bg="#e2e8e2", fg=self.primary_dark, padx=12, pady=8, relief="flat", cursor="hand2", command=self.toggle_how)
        how_btn.pack(side="left")
        
        new_diag_btn = tk.Button(action_row, text="Start New Diagnosis", font=("Helvetica", 10, "bold"), bg=self.primary_color, fg="white", padx=15, pady=8, relief="flat", cursor="hand2", command=self.restart_session)
        new_diag_btn.pack(side="right")
        
        self.trace_text_area = scrolledtext.ScrolledText(self.results_frame, height=9, wrap=tk.WORD, font=("Helvetica", 9), bg="#f0f4f0", fg=self.text_color, padx=10, pady=10, relief="solid", bd=1)

    def show_results_frame(self):
        self.trace_text_area.pack_forget()
        diagnoses = self.latest_result.get("diagnoses", [])
        
        self.results_text_area.config(state="normal")
        self.results_text_area.delete("1.0", tk.END)
        
        if not diagnoses:
            self.results_text_area.insert(tk.END, "INSUFFICIENT EVIDENCE\n\n", "heading")
            self.results_text_area.insert(tk.END, "The system could not identify a definitive disease matching your reported symptom combination. This may happen if symptoms are inconclusive or unknown.\n\n")
            self.results_text_area.insert(tk.END, "Recommendation: Please consult a local agricultural extension officer for an in-person field inspection.")
        else:
            for i, diag in enumerate(diagnoses, 1):
                pct = round(diag["certainty_score"] * 100)
                self.results_text_area.insert(tk.END, f"{i}. {diag['name']}\n", "heading")
                self.results_text_area.insert(tk.END, f"Confidence Score (Certainty Factor): {pct}%\n", "bold")
                self.results_text_area.insert(tk.END, f"Description: {diag['description']}\n\n")
                self.results_text_area.insert(tk.END, f"Management Advice: {diag['management']}\n", "advice")
                self.results_text_area.insert(tk.END, f"Agricultural Source: {diag['source']}\n")
                
                rules_str = ", ".join([f"Rule {r['rule_id'].upper()} ({int(r['certainty']*100)}%)" for r in diag["matched_rules"]])
                self.results_text_area.insert(tk.END, f"Matched Rules: {rules_str}\n")
                self.results_text_area.insert(tk.END, "-" * 65 + "\n\n")
                
        self.results_text_area.tag_config("heading", font=("Helvetica", 12, "bold"), foreground=self.primary_dark)
        self.results_text_area.tag_config("bold", font=("Helvetica", 10, "bold"), foreground=self.primary_color)
        self.results_text_area.tag_config("advice", font=("Helvetica", 10, "bold"), foreground="#1b5e20")
        self.results_text_area.config(state="disabled")

    def toggle_how(self):
        if self.trace_text_area.winfo_ismapped():
            self.trace_text_area.pack_forget()
        else:
            self.trace_text_area.config(state="normal")
            self.trace_text_area.delete("1.0", tk.END)
            
            self.trace_text_area.insert(tk.END, "REASONING & EVIDENCE TRACE (Forward Chaining Explanation)\n\n", "bold")
            self.trace_text_area.insert(tk.END, "Reported Symptom Answers:\n")
            for sid, ans in self.user_answers.items():
                self.trace_text_area.insert(tk.END, f" - {sid.upper()}: {ans.upper()}\n")
                
            self.trace_text_area.insert(tk.END, "\nInference Process: The engine evaluated knowledge base rules against your answers using forward chaining. Rules where all required symptom conditions matched your responses were triggered. Final confidence scores were combined using MYCIN certainty factor mathematics.\n")
            self.trace_text_area.config(state="disabled")
            self.trace_text_area.pack(fill="x", pady=(10, 0))

    def restart_session(self):
        self.current_index = 0
        self.user_answers = {}
        self.latest_result = None
        self.show_frame(self.home_frame)

if __name__ == "__main__":
    root = tk.Tk()
    app = CassavaExpertApp(root)
    root.mainloop()