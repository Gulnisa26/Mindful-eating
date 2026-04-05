# Mindful Eating During Study Breaks and Energy Maintenance Scale (15 Questions)
import tkinter as tk
from tkinter import messagebox

# --- 15 Survey Questions ---
questions = [
    "1. How mindful are you when eating during study breaks?",
    "2. How well does your food maintain your energy levels?",
    "3. How often do you choose healthy snacks during study?",
    "4. How aware are you of your hunger while studying?",
    "5. How often do you eat too quickly during breaks?",
    "6. How well do you stay hydrated while studying?",
    "7. How often do you rely on sugary snacks for energy?",
    "8. How focused do you feel after eating?",
    "9. How often do you skip meals during study sessions?",
    "10. How satisfied do you feel after eating during breaks?",
    "11. How often do you plan your meals ahead while studying?",
    "12. How often do you eat mindlessly while doing other tasks?",
    "13. How well do you manage snack portions during study?",
    "14. How often do you eat snacks for emotional reasons while studying?",
    "15. How often do you feel sluggish after eating during study breaks?"
]

# --- Answer Options ---
options = [
    "0 = Very mindful / Very good",
    "1 = Good",
    "2 = Moderate",
    "3 = Poor",
    "4 = Not mindful / Very poor"
]

# --- Function to interpret the total score ---
def interpret_score(total_score):
    if 0 <= total_score <= 15:
        return "Excellent mindful eating"
    elif 16 <= total_score <= 30:
        return "Good energy maintenance — continue"
    elif 31 <= total_score <= 45:
        return "Moderate practice — slow down eating"
    elif 46 <= total_score <= 60:
        return "Low maintenance — focus on nutrition"
    elif 61 <= total_score <= 75:
        return "Very low mindful eating — immediate action needed"
    else:
        return "Score out of expected range"

# --- Function to create GUI widgets for each question ---
def get_valid_response(root, question, var):
    tk.Label(root, text=question, wraplength=500, font=("Arial", 12, "bold")).pack(anchor="w", pady=(5,0))
    for i, option in enumerate(options):
        tk.Radiobutton(root, text=option, variable=var, value=i, font=("Arial", 10)).pack(anchor="w")

# --- Main function ---
def main():
    root = tk.Tk()
    root.title("Mindful Eating During Study Breaks Survey")

    tk.Label(root, text="Mindful Eating During Study Breaks", font=("Arial", 14, "bold")).pack(pady=10)

    answer_vars = []

    # Create all questions
    for q in questions:
        var = tk.IntVar(value=-1)  # -1 means unanswered
        get_valid_response(root, q, var)
        answer_vars.append(var)

    # Function to handle submit
    def submit():
        answers = []
        total_score = 0
        for i, var in enumerate(answer_vars):
            val = var.get()
            if val == -1:
                messagebox.showwarning("Warning", f"Please answer question {i+1}!")
                return
            answers.append(val)
            total_score += val

        messagebox.showinfo(
            "Survey Result",
            f"Your answers: {answers}\nTotal Score: {total_score}\nInterpretation: {interpret_score(total_score)}"
        )
        root.destroy()

    # Submit button
    tk.Button(root, text="Submit", command=submit, font=("Arial", 12, "bold"), bg="lightblue").pack(pady=20)

    root.mainloop()

# --- Run the program ---
if __name__ == "__main__":
    main()