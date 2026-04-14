import tkinter as tk
from backend.generator import generate_resume
from backend.editor import edit_resume
from backend.pdf_export import export_pdf

class ResumeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Resume Automation Tool")

        self.text_area = tk.Text(root, wrap="word", width=100, height=40)
        self.text_area.pack()

        self.entry = tk.Entry(root, width=100)
        self.entry.pack()

        tk.Button(root, text="Start (Generate)", command=self.start).pack()
        tk.Button(root, text="Edit (Prompt)", command=self.edit).pack()
        tk.Button(root, text="Export PDF", command=self.export).pack()

    def start(self):
        jd = self.entry.get()
        resume = generate_resume(jd)
        self.text_area.delete("1.0", tk.END)
        self.text_area.insert(tk.END, resume)

    def edit(self):
        prompt = self.entry.get()
        current = self.text_area.get("1.0", tk.END)
        updated = edit_resume(current, prompt)
        self.text_area.delete("1.0", tk.END)
        self.text_area.insert(tk.END, updated)

    def export(self):
        text = self.text_area.get("1.0", tk.END)
        export_pdf(text)

if __name__ == "__main__":
    root = tk.Tk()
    app = ResumeApp(root)
    root.mainloop()
