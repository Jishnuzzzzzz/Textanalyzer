from collections import Counter
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

def analyze_text():
    text = text_input.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Input Error", "Please enter or paste some text!")
        return

    lines = text.split("\n")
    words = text.split()
    characters = len(text)
    word_freq = Counter(word.strip(".,!?;:\"'").lower() for word in words)

    # Clear previous output
    result_output.config(state='normal')
    result_output.delete("1.0", tk.END)

    # Display basic counts
    result_output.insert(tk.END, "--- Text Analysis Result ---\n")
    result_output.insert(tk.END, f"Total Lines      : {len(lines)}\n")
    result_output.insert(tk.END, f"Total Words      : {len(words)}\n")
    result_output.insert(tk.END, f"Total Characters : {characters}\n\n")

    # Display word frequency
    result_output.insert(tk.END, "Word Frequency:\n")
    for word, freq in word_freq.items():
        result_output.insert(tk.END, f"{word}: {freq}\n")

    result_output.config(state='disabled')


# ---------------- GUI Design ----------------
root = tk.Tk()
root.title("Text Analyzer")
root.geometry("700x600")
root.resizable(False, False)

# Title Label
title_label = ttk.Label(root, text="Text Analyzer Tool", font=("Arial", 18, "bold"))
title_label.pack(pady=10)

# Text Input Box
ttk.Label(root, text="Enter or Paste Your Text:", font=("Arial", 12)).pack(anchor="w", padx=20)
text_input = scrolledtext.ScrolledText(root, width=80, height=15, font=("Consolas", 11))
text_input.pack(padx=20, pady=10)

# Analyze Button
analyze_button = ttk.Button(root, text="Analyze Text", command=analyze_text)
analyze_button.pack(pady=10)

# Output Box
ttk.Label(root, text="Analysis Result:", font=("Arial", 12)).pack(anchor="w", padx=20)
result_output = scrolledtext.ScrolledText(root, width=80, height=15, font=("Consolas", 11), state='disabled')
result_output.pack(padx=20, pady=10)

# Run App
root.mainloop()
