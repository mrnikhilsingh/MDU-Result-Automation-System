# gui.py
# Complete Tkinter GUI for Automated University Result Fetching System

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading
import os

# IMPORTANT:
# process_results(input_file, output_file, log_callback, progress_callback)
from core.scraper import process_results
from core.config import APP_NAME, APP_VERSION


class ResultScraperGUI:
    def __init__(self, root):
        self.root = root
        self.root.title(f"{APP_NAME} {APP_VERSION}")
        self.root.geometry("850x700")
        self.root.resizable(False, False)

        self.input_file = ""
        self.output_file = ""

        # -------- TITLE --------
        title = tk.Label(
            root,
            text="Automated University Result Fetching System",
            font=("Arial", 18, "bold"),
        )
        title.pack(pady=15)

        # -------- FILE FRAME --------
        file_frame = tk.LabelFrame(
            root,
            text="File Selection",
            padx=10,
            pady=10,
            font=("Arial", 11, "bold"),
        )
        file_frame.pack(fill="x", padx=20, pady=10)

        # Input file
        tk.Label(file_frame, text="Input Excel File:", font=("Arial", 10)).grid(
            row=0, column=0, sticky="w", pady=5
        )

        self.input_entry = tk.Entry(file_frame, width=65)
        self.input_entry.grid(row=0, column=1, padx=10)

        browse_btn = tk.Button(
            file_frame,
            text="Browse",
            command=self.browse_input_file,
            width=12,
        )
        browse_btn.grid(row=0, column=2)

        # Output file
        tk.Label(file_frame, text="Output Excel File:", font=("Arial", 10)).grid(
            row=1, column=0, sticky="w", pady=5
        )

        self.output_entry = tk.Entry(file_frame, width=65)
        self.output_entry.grid(row=1, column=1, padx=10)

        save_btn = tk.Button(
            file_frame,
            text="Save As",
            command=self.browse_output_file,
            width=12,
        )
        save_btn.grid(row=1, column=2)

        # -------- CONTROL FRAME --------
        control_frame = tk.Frame(root)
        control_frame.pack(pady=15)

        self.start_btn = tk.Button(
            control_frame,
            text="Start Scraping",
            font=("Arial", 12, "bold"),
            width=20,
            height=2,
            command=self.start_scraping_thread,
        )
        self.start_btn.grid(row=0, column=0, padx=10)

        clear_btn = tk.Button(
            control_frame,
            text="Clear Logs",
            font=("Arial", 12),
            width=15,
            height=2,
            command=self.clear_logs,
        )
        clear_btn.grid(row=0, column=1, padx=10)

        # -------- PROGRESS --------
        progress_frame = tk.LabelFrame(
            root,
            text="Progress",
            padx=10,
            pady=10,
            font=("Arial", 11, "bold"),
        )
        progress_frame.pack(fill="x", padx=20, pady=10)

        self.progress_bar = ttk.Progressbar(
            progress_frame,
            orient="horizontal",
            length=750,
            mode="determinate",
        )
        self.progress_bar.pack(pady=10)

        self.progress_label = tk.Label(
            progress_frame,
            text="Ready to start...",
            font=("Arial", 10),
        )
        self.progress_label.pack()

        # -------- LOG BOX --------
        log_frame = tk.LabelFrame(
            root,
            text="Processing Logs",
            padx=10,
            pady=10,
            font=("Arial", 11, "bold"),
        )
        log_frame.pack(fill="both", expand=True, padx=20, pady=10)

        self.log_text = tk.Text(
            log_frame,
            height=18,
            wrap="word",
            font=("Consolas", 10),
        )
        self.log_text.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(log_frame, command=self.log_text.yview)
        scrollbar.pack(side="right", fill="y")

        self.log_text.config(yscrollcommand=scrollbar.set)

        # -------- FOOTER --------
        footer = tk.Label(
            root,
            text="Developed for MCA Project - Result Automation System",
            font=("Arial", 9),
        )
        footer.pack(pady=8)

    # -------- FILE BROWSING --------
    def browse_input_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Excel Files", "*.xlsx *.xls")]
        )

        if file_path:
            self.input_file = file_path
            self.input_entry.delete(0, tk.END)
            self.input_entry.insert(0, file_path)

            # Auto-generate output file
            base_name = os.path.splitext(file_path)[0]
            auto_output = base_name + "_Updated.xlsx"

            self.output_file = auto_output
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, auto_output)

    def browse_output_file(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel Files", "*.xlsx")],
        )

        if file_path:
            self.output_file = file_path
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, file_path)

    # -------- LOGGING --------
    def log_message(self, message):
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()

    # -------- PROGRESS --------
    def update_progress(self, current, total):
        progress_percent = (current / total) * 100
        self.progress_bar["value"] = progress_percent
        self.progress_label.config(text=f"Processing {current} / {total} students...")
        self.root.update_idletasks()

    # -------- CLEAR --------
    def clear_logs(self):
        self.log_text.delete(1.0, tk.END)
        self.progress_bar["value"] = 0
        self.progress_label.config(text="Ready to start...")

    # -------- THREADING --------
    def start_scraping_thread(self):
        self.input_file = self.input_entry.get().strip()
        self.output_file = self.output_entry.get().strip()

        if not self.input_file:
            messagebox.showerror("Error", "Please select an input Excel file.")
            return

        if not self.output_file:
            messagebox.showerror("Error", "Please select an output file path.")
            return

        self.start_btn.config(state="disabled")
        self.clear_logs()

        thread = threading.Thread(target=self.run_scraper)
        thread.daemon = True
        thread.start()

    # -------- MAIN SCRAPER CALL --------
    def run_scraper(self):
        try:
            self.log_message("Starting scraping process...")
            self.log_message(f"Input File: {self.input_file}")
            self.log_message(f"Output File: {self.output_file}")
            self.log_message("-" * 60)

            process_results(
                input_file=self.input_file,
                output_file=self.output_file,
                log_callback=self.log_message,
                progress_callback=self.update_progress,
            )

            self.log_message("-" * 60)
            self.log_message("Marks updated successfully!")
            self.progress_label.config(text="Completed Successfully!")

            messagebox.showinfo(
                "Success",
                f"Scraping completed successfully!\nSaved to:\n{self.output_file}",
            )

        except Exception as e:
            self.log_message(f"Error: {str(e)}")

            messagebox.showerror(
                "Error",
                f"An error occurred:\n{str(e)}",
            )

        finally:
            self.start_btn.config(state="normal")


# -------- MAIN --------
if __name__ == "__main__":
    root = tk.Tk()
    app = ResultScraperGUI(root)
    root.mainloop()
