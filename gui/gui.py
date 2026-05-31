# gui.py
# CustomTkinter GUI — Automated University Result Fetching System

import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, messagebox
import threading
import os
import datetime
from PIL import Image

from core.scraper import process_results
from core.config import APP_NAME, APP_VERSION

# ─────────────────────────────────────────────
#  APPEARANCE
# ─────────────────────────────────────────────
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

# ─────────────────────────────────────────────
#  COLOUR PALETTE
# ─────────────────────────────────────────────
BG_DEEP = "#0d1117"
BG_SURFACE = "#161b22"
BG_RAISED = "#1c2128"
BORDER = "#30363d"

TEXT_PRI = "#e6edf3"
TEXT_SEC = "#8b949e"
TEXT_DIM = "#484f58"

GREEN_HI = "#3fb950"
GREEN_BG = "#238636"
GREEN_HOVER = "#2ea043"

BLUE_BADGE = "#388bfd"
AMBER = "#d29922"
RED = "#f85149"
PURPLE = "#c9a0ff"

LOG_BG = "#010409"

# Fixed row height for file selection rows
FILE_ROW_H = 54


class ResultScraperGUI:
    def __init__(self, root: ctk.CTk):
        self.root = root
        self._processed = 0
        self._failed = 0
        self._total = 0
        self._log_count = 0
        self._is_scraping = False

        # Load icon images
        image_path = os.path.join(
            os.path.dirname(__file__), "assets", "graduation-cap.png"
        )
        image = Image.open(image_path)
        self.ctk_image = ctk.CTkImage(
            light_image=image, dark_image=image, size=(32, 32)
        )

        self.play_icon = ctk.CTkImage(
            light_image=Image.open(
                os.path.join(os.path.dirname(__file__), "assets", "play.png")
            ),
            dark_image=Image.open(
                os.path.join(os.path.dirname(__file__), "assets", "play.png")
            ),
            size=(20, 20),
        )
        self.loading_icon = ctk.CTkImage(
            light_image=Image.open(
                os.path.join(os.path.dirname(__file__), "assets", "loading.png")
            ),
            dark_image=Image.open(
                os.path.join(os.path.dirname(__file__), "assets", "loading.png")
            ),
            size=(20, 20),
        )
        self.delete_icon = ctk.CTkImage(
            light_image=Image.open(
                os.path.join(os.path.dirname(__file__), "assets", "delete.png")
            ),
            dark_image=Image.open(
                os.path.join(os.path.dirname(__file__), "assets", "delete.png")
            ),
            size=(20, 20),
        )

        self._setup_window()
        self._build_titlebar()
        self._build_header()
        self._hsep(self.root)
        self._build_file_section()
        self._build_controls()
        self._build_progress_section()
        self._build_footer()  # pack footer FIRST so it anchors to bottom
        self._build_log_section()  # log expands into remaining space

    # ─────────────────────────────────────────
    #  HELPERS
    # ─────────────────────────────────────────
    def _hsep(self, parent, pady=(0, 0)):
        """1-px horizontal separator."""
        tk.Frame(parent, bg=BORDER, height=1).pack(fill="x", pady=pady)

    def _section_label(self, parent, text, pady=(0, 8)):
        tk.Label(
            parent,
            text=text,
            font=("Courier New", 9, "bold"),
            bg=BG_DEEP,
            fg=TEXT_DIM,
            anchor="w",
        ).pack(anchor="w", pady=pady)

    # ─────────────────────────────────────────
    #  WINDOW
    # ─────────────────────────────────────────
    def _setup_window(self):
        self.root.title(f"{APP_NAME} {APP_VERSION}")
        W, H = 960, 800
        self.root.resizable(True, True)
        self.root.configure(fg_color=BG_DEEP)
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = (sw - W) // 2
        y = max(0, (sh - H) // 2 - 20)
        self.root.geometry(f"{W}x{H}+{x}+{y}")

    # ─────────────────────────────────────────
    #  TITLEBAR
    # ─────────────────────────────────────────
    def _build_titlebar(self):
        bar = tk.Frame(self.root, bg=BG_SURFACE, height=38)
        bar.pack(fill="x")
        bar.pack_propagate(False)

        dots = tk.Frame(bar, bg=BG_SURFACE)
        dots.pack(side="left", padx=14)
        for col in ("#ff5f57", "#febc2e", "#28c840"):
            c = tk.Canvas(
                dots, width=12, height=12, bg=BG_SURFACE, highlightthickness=0
            )
            c.pack(side="left", padx=3, pady=13)
            c.create_oval(1, 1, 11, 11, fill=col, outline="")

        tk.Label(
            bar,
            text="result-scraper  —  python main.py",
            font=("Courier New", 10),
            bg=BG_SURFACE,
            fg=TEXT_DIM,
        ).place(relx=0.5, rely=0.5, anchor="center")

        self._hsep(self.root)

    # ─────────────────────────────────────────
    #  HEADER
    # ─────────────────────────────────────────
    def _build_header(self):
        hdr = tk.Frame(self.root, bg=BG_DEEP)
        hdr.pack(fill="x", padx=28, pady=(16, 14))

        # Icon box
        icon_frame = ctk.CTkFrame(
            hdr,
            width=54,
            height=54,
            fg_color="#111e32",
            corner_radius=12,
            border_width=1,
            border_color="#163465",
        )
        icon_frame.pack(side="left")
        icon_frame.pack_propagate(False)
        ctk.CTkLabel(
            icon_frame,
            text="",
            image=self.ctk_image,
        ).place(relx=0.5, rely=0.5, anchor="center")

        # Title block
        txt = tk.Frame(hdr, bg=BG_DEEP)
        txt.pack(side="left", padx=14)
        tk.Label(
            txt,
            text="Automated Result Fetcher",
            font=("Segoe UI", 16, "bold"),
            bg=BG_DEEP,
            fg=TEXT_PRI,
            anchor="w",
        ).pack(anchor="w")
        tk.Label(
            txt,
            text="MDU Portal  ·  Selenium + Pandas",
            font=("Courier New", 10),
            bg=BG_DEEP,
            fg=TEXT_SEC,
            anchor="w",
        ).pack(anchor="w", pady=(2, 0))

        # Status badge
        self.status_badge = ctk.CTkButton(
            hdr,
            text="● idle",
            font=ctk.CTkFont(family="Courier New", size=11),
            fg_color="#1a3c1a",
            text_color="#3fb950",
            corner_radius=20,
            width=90,
            height=27,
            border_width=1,
            border_color="#205c27",
            state="disabled",
        )
        self.status_badge.pack(side="right")

    # ─────────────────────────────────────────
    #  FILE SELECTION
    # ─────────────────────────────────────────
    def _build_file_section(self):
        outer = tk.Frame(self.root, bg=BG_DEEP)
        outer.pack(fill="x", padx=28, pady=(14, 0))

        self._section_label(outer, "FILE SELECTION")

        # Card container with rounded corners
        card = ctk.CTkFrame(
            outer,
            fg_color=BG_SURFACE,
            corner_radius=14,
            border_width=1,
            border_color=BORDER,
        )
        card.pack(fill="x")

        inner = tk.Frame(card, bg=BG_SURFACE)
        inner.pack(fill="x", padx=6, pady=6)

        self._file_row(
            inner,
            "IN",
            "#0d1117",
            GREEN_HI,
            "Input",
            "input_entry",
            "Browse",
            self.browse_input_file,
        )
        tk.Frame(inner, bg=BORDER, height=1).pack(fill="x", padx=2)
        self._file_row(
            inner,
            "OUT",
            "#0d1117",
            BLUE_BADGE,
            "Output",
            "output_entry",
            "Save As",
            self.browse_output_file,
        )

    def _file_row(
        self, parent, badge_txt, badge_fg, badge_bg, label, entry_attr, btn_txt, btn_cmd
    ):
        # Row container — pack_propagate(False) locks height to FILE_ROW_H
        row = tk.Frame(parent, bg=BG_SURFACE, height=FILE_ROW_H)
        row.pack(fill="x", padx=2, pady=2)
        row.pack_propagate(False)

        # ── Badge ──────────────────────────────
        badge = tk.Frame(row, bg=badge_bg, width=80)
        badge.pack(side="left", fill="y")
        badge.pack_propagate(False)

        tk.Label(
            badge,
            text=badge_txt,
            font=("Courier New", 11, "bold"),
            bg=badge_bg,
            fg=badge_fg,
        ).place(relx=0.5, rely=0.4, anchor="center")
        tk.Label(
            badge, text=label, font=("Segoe UI", 8), bg=badge_bg, fg=badge_fg
        ).place(relx=0.5, rely=0.68, anchor="center")

        # ── Separator ──────────────────────────
        tk.Frame(row, bg=BORDER, width=1).pack(side="left", fill="y")

        # ── Browse / Save As button (right, packed before entry) ──
        btn = tk.Button(
            row,
            text=btn_txt,
            font=("Segoe UI", 10, "bold"),
            bg=BG_RAISED,
            fg=TEXT_PRI,
            activebackground=BORDER,
            activeforeground=TEXT_PRI,
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=18,
            height=25,
            command=btn_cmd,
        )
        btn.pack(side="right", padx=10, pady=9)
        btn.bind("<Enter>", lambda e: btn.config(bg=BORDER))
        btn.bind("<Leave>", lambda e: btn.config(bg=BG_RAISED))

        # ── Separator ──────────────────────────
        tk.Frame(row, bg=BORDER, width=1).pack(side="right", fill="y")

        # ── Entry (fills remaining space) ──────
        entry = tk.Entry(
            row,
            font=("Courier New", 11),
            bg=BG_SURFACE,
            fg=TEXT_DIM,
            insertbackground=TEXT_PRI,
            relief="flat",
            bd=0,
            highlightthickness=0,
        )
        entry.pack(side="left", fill="both", expand=True, padx=14)
        entry.insert(0, "Select a file...")

        # Placeholder behaviour
        def _on_focus_in(e, en=entry):
            if en.get() == "Select a file...":
                en.delete(0, "end")
                en.config(fg=TEXT_PRI)

        def _on_focus_out(e, en=entry):
            if en.get().strip() == "":
                en.insert(0, "Select a file...")
                en.config(fg=TEXT_DIM)

        entry.bind("<FocusIn>", _on_focus_in)
        entry.bind("<FocusOut>", _on_focus_out)

        setattr(self, entry_attr, entry)

    # ─────────────────────────────────────────
    #  CONTROL BUTTONS
    # ─────────────────────────────────────────
    def _build_controls(self):
        outer = tk.Frame(self.root, bg=BG_DEEP)
        outer.pack(fill="x", padx=28, pady=14)

        # Start Scraping — wide green
        self.start_btn = ctk.CTkButton(
            outer,
            text="Start Scraping",
            image=self.play_icon,
            compound="left",
            font=ctk.CTkFont(family="Segoe UI", size=15, weight="bold"),
            fg_color=GREEN_BG,
            hover_color=GREEN_HOVER,
            text_color="#ffffff",
            corner_radius=14,
            height=46,
            command=self.start_scraping_thread,
        )
        self.start_btn.pack(side="left", fill="x", expand=True, padx=(0, 10))

        # Clear Logs
        self._ctrl_btn(outer, "Clear Logs", self.clear_logs, w=150)

    def _ctrl_btn(self, parent, text, cmd, w=130):
        btn = ctk.CTkButton(
            parent,
            text=text,
            image=self.delete_icon,
            compound="left",
            font=ctk.CTkFont(family="Segoe UI", size=15),
            fg_color=BG_RAISED,
            hover_color=BORDER,
            text_color=TEXT_SEC,
            corner_radius=12,
            height=42,
            width=w,
            border_width=1,
            border_color=BORDER,
            command=cmd,
        )
        btn.pack(side="left", padx=(0, 10))

    # ─────────────────────────────────────────
    #  PROGRESS
    # ─────────────────────────────────────────
    def _build_progress_section(self):
        outer = tk.Frame(self.root, bg=BG_DEEP)
        outer.pack(fill="x", padx=28, pady=(0, 12))

        self._section_label(outer, "PROGRESS")

        # Label row: status left, % right
        label_row = tk.Frame(outer, bg=BG_DEEP)
        label_row.pack(fill="x", pady=(0, 6))

        self.progress_label = tk.Label(
            label_row,
            text="Ready to start...",
            font=("Segoe UI", 12, "bold"),
            bg=BG_DEEP,
            fg=TEXT_PRI,
            anchor="w",
        )
        self.progress_label.pack(side="left")

        self.pct_label = tk.Label(
            label_row,
            text="0%",
            font=("Courier New", 12, "bold"),
            bg=BG_DEEP,
            fg=GREEN_HI,
            anchor="e",
        )
        self.pct_label.pack(side="right")

        # Progress bar — Canvas-drawn for full colour control
        self._bar_canvas = tk.Canvas(
            outer,
            height=8,
            bg=BORDER,
            highlightthickness=0,
            bd=0,
        )
        self._bar_canvas.pack(fill="x", pady=(0, 6))
        self._bar_fill = None
        self._bar_canvas.bind("<Configure>", self._redraw_bar)

        self.progress_sub = tk.Label(
            outer,
            text="",
            font=("Courier New", 10),
            bg=BG_DEEP,
            fg=TEXT_DIM,
            anchor="w",
        )
        self.progress_sub.pack(anchor="w")

        self._bar_frac = 0.0

    def _redraw_bar(self, event=None):
        c = self._bar_canvas
        w = c.winfo_width()
        h = c.winfo_height()
        c.delete("all")
        c.create_rectangle(0, 0, w, h, fill=BORDER, outline="")
        fill_w = int(w * self._bar_frac)
        if fill_w > 0:
            c.create_rectangle(0, 0, fill_w, h, fill=GREEN_HI, outline="")

    def _set_bar(self, frac: float):
        self._bar_frac = max(0.0, min(1.0, frac))
        self._redraw_bar()

    # ─────────────────────────────────────────
    #  LOG SECTION
    # ─────────────────────────────────────────
    def _build_log_section(self):
        outer = tk.Frame(self.root, bg=BG_DEEP)
        outer.pack(fill="both", expand=True, padx=28, pady=(0, 4))

        # Header row
        hdr = tk.Frame(outer, bg=BG_DEEP)
        hdr.pack(fill="x", pady=(0, 8))

        tk.Label(
            hdr,
            text="PROCESSING LOGS",
            font=("Courier New", 9, "bold"),
            bg=BG_DEEP,
            fg=TEXT_DIM,
            anchor="w",
        ).pack(side="left")

        self.log_count_label = tk.Label(
            hdr,
            text="0 entries",
            font=("Courier New", 9),
            bg=BG_DEEP,
            fg=TEXT_DIM,
            anchor="e",
        )
        self.log_count_label.pack(side="right")

        # Border frame around log box
        border = tk.Frame(outer, bg=BORDER)
        border.pack(fill="both", expand=True)

        inner = tk.Frame(border, bg=LOG_BG)
        inner.pack(fill="both", expand=True, padx=1, pady=1)

        self.log_text = tk.Text(
            inner,
            bg=LOG_BG,
            fg=TEXT_SEC,
            font=("Courier New", 11),
            insertbackground=TEXT_PRI,
            selectbackground=BORDER,
            selectforeground=TEXT_PRI,
            relief="flat",
            bd=0,
            wrap="word",
            padx=16,
            pady=12,
            cursor="arrow",
            state="disabled",
            highlightthickness=0,
        )
        self.log_text.pack(side="left", fill="both", expand=True)

        sb = tk.Scrollbar(
            inner,
            orient="vertical",
            command=self.log_text.yview,
            bg=BG_RAISED,
            troughcolor=LOG_BG,
            relief="flat",
            bd=0,
            width=8,
        )
        sb.pack(side="right", fill="y", pady=4, padx=(0, 4))
        self.log_text.config(yscrollcommand=sb.set)

        # Colour tags
        self.log_text.tag_config("timestamp", foreground=TEXT_DIM)
        self.log_text.tag_config("separator", foreground="#21262d")
        self.log_text.tag_config("start", foreground=TEXT_SEC)
        self.log_text.tag_config("info", foreground=BLUE_BADGE)
        self.log_text.tag_config("success", foreground=GREEN_HI)
        self.log_text.tag_config("warning", foreground=AMBER)
        self.log_text.tag_config("error", foreground=RED)
        self.log_text.tag_config("data", foreground=PURPLE)
        self.log_text.tag_config("processing", foreground=AMBER)
        self.log_text.tag_config("plain", foreground=TEXT_PRI)

    # ─────────────────────────────────────────
    #  FOOTER
    # ─────────────────────────────────────────
    def _build_footer(self):
        # Separator + footer both pack to bottom so log section fills the rest
        tk.Frame(self.root, bg=BORDER, height=1).pack(side="bottom", fill="x")

        footer = tk.Frame(self.root, bg=BG_DEEP, height=36)
        footer.pack(side="bottom", fill="x", padx=28, pady=(0, 8))
        footer.pack_propagate(False)

        tk.Label(
            footer,
            text="MCA Project  ·  MDU Result Automation System",
            font=("Courier New", 9),
            bg=BG_DEEP,
            fg=TEXT_DIM,
            anchor="w",
        ).pack(side="left", pady=6)

        stats = tk.Frame(footer, bg=BG_DEEP)
        stats.pack(side="right")

        for attr, text, colour in [
            ("stat_processed", "Processed: 0", GREEN_HI),
            ("stat_failed", "Failed: 0", RED),
            ("stat_remaining", "Remaining: 0", TEXT_SEC),
        ]:
            lbl = tk.Label(
                stats, text=text, font=("Courier New", 9), bg=BG_DEEP, fg=colour
            )
            lbl.pack(side="left", padx=14, pady=6)
            setattr(self, attr, lbl)

    # ─────────────────────────────────────────
    #  FILE BROWSING
    # ─────────────────────────────────────────
    def _get_entry(self, entry: tk.Entry) -> str:
        val = entry.get().strip()
        return "" if val == "Select a file..." else val

    def browse_input_file(self):
        path = filedialog.askopenfilename(filetypes=[("Excel Files", "*.xlsx *.xls")])
        if path:
            self.input_entry.delete(0, "end")
            self.input_entry.insert(0, path)
            self.input_entry.config(fg=TEXT_PRI)
            auto = os.path.splitext(path)[0] + "_Updated.xlsx"
            self.output_entry.delete(0, "end")
            self.output_entry.insert(0, auto)
            self.output_entry.config(fg=TEXT_PRI)

    def browse_output_file(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel Files", "*.xlsx")],
        )
        if path:
            self.output_entry.delete(0, "end")
            self.output_entry.insert(0, path)
            self.output_entry.config(fg=TEXT_PRI)

    # ─────────────────────────────────────────
    #  LOGGING
    # ─────────────────────────────────────────
    def log_message(self, message: str):
        ts = datetime.datetime.now().strftime("%H:%M:%S")
        msg = message.lower()

        if message.startswith("-" * 10):
            tag = "separator"
        elif any(k in msg for k in ("error", "failed", "exception", "traceback")):
            tag = "error"
        elif any(
            k in msg
            for k in ("success", "completed", "updated", "done", "marks updated")
        ):
            tag = "success"
        elif any(k in msg for k in ("warning", "retry", "timeout", "skipping")):
            tag = "warning"
        elif "extracted" in msg:
            tag = "data"
        elif any(k in msg for k in ("processing roll", "reg:")):
            tag = "processing"
        elif any(k in msg for k in ("input", "output", "starting", "file")):
            tag = "info"
        else:
            tag = "start"

        PREFIX = {
            "separator": "",
            "error": "  [ERR] ",
            "success": "  [OK]  ",
            "warning": "  [WRN] ",
            "data": "   -->  ",
            "processing": "  [RUN] ",
            "info": "  [INF] ",
            "start": "   ...  ",
        }

        self.log_text.config(state="normal")
        if tag == "separator":
            self.log_text.insert("end", message + "\n", "separator")
        else:
            self.log_text.insert("end", f"  {ts}", "timestamp")
            self.log_text.insert("end", PREFIX[tag], tag)
            self.log_text.insert("end", message + "\n", "plain")
        self.log_text.see("end")
        self.log_text.config(state="disabled")

        self._log_count += 1
        self.log_count_label.config(text=f"{self._log_count} entries")
        self.root.update_idletasks()

    # ─────────────────────────────────────────
    #  PROGRESS UPDATE
    # ─────────────────────────────────────────
    def update_progress(self, current: int, total: int):
        self._processed = current
        self._total = total
        frac = current / total if total else 0
        pct = int(frac * 100)

        self._set_bar(frac)
        self.pct_label.config(text=f"{pct}%")
        self.progress_label.config(text=f"Processing {current} / {total} students...")
        self.progress_sub.config(
            text=f"Fetching student {current}  ·  {total - current} remaining"
        )
        self.stat_processed.config(text=f"Processed: {current}")
        self.stat_remaining.config(text=f"Remaining: {total - current}")
        self.root.update_idletasks()

    # ─────────────────────────────────────────
    #  CLEAR
    # ─────────────────────────────────────────
    def clear_logs(self):
        self.log_text.config(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.config(state="disabled")

        self._set_bar(0)
        self.pct_label.config(text="0%")
        self.progress_label.config(text="Ready to start...")
        self.progress_sub.config(text="")

        self._log_count = 0
        self.log_count_label.config(text="0 entries")
        self._processed = self._failed = 0
        self.stat_processed.config(text="Processed: 0")
        self.stat_failed.config(text="Failed: 0")
        self.stat_remaining.config(text="Remaining: 0")

    def _set_status(self, text: str, fg: str, bg: str = "#1a3c1a"):
        self.status_badge.configure(
            text=f"● {text}",
            text_color=fg,
            fg_color=bg,
            hover_color=bg,
        )

    # ─────────────────────────────────────────
    #  THREADING
    # ─────────────────────────────────────────
    def start_scraping_thread(self):
        # Prevent multiple concurrent requests
        if self._is_scraping:
            messagebox.showwarning("Warning", "Scraping is already in progress.")
            return

        inp = self._get_entry(self.input_entry)
        out = self._get_entry(self.output_entry)

        if not inp:
            messagebox.showerror("Error", "Please select an input Excel file.")
            return
        if not out:
            messagebox.showerror("Error", "Please select an output file path.")
            return

        self._is_scraping = True
        self.start_btn.configure(
            text="Working...",
            image=self.loading_icon,
            compound="left",
            fg_color=AMBER,
            hover_color=AMBER,
            text_color="#ffffff",
        )
        self._set_status("running", GREEN_HI, "#1a3c1a")
        self.clear_logs()

        threading.Thread(target=self.run_scraper, args=(inp, out), daemon=True).start()

    # ─────────────────────────────────────────
    #  SCRAPER
    # ─────────────────────────────────────────
    def run_scraper(self, inp: str, out: str):
        try:
            self.log_message("Starting scraping process...")
            self.log_message(f"Input  File: {inp}")
            self.log_message(f"Output File: {out}")
            self.log_message("-" * 58)

            process_results(
                input_file=inp,
                output_file=out,
                log_callback=self.log_message,
                progress_callback=self.update_progress,
            )

            self.log_message("-" * 58)
            self.log_message("Marks updated successfully!")
            self._set_bar(1.0)
            self.pct_label.config(text="100%")
            self.progress_label.config(text="Completed Successfully!")
            self.progress_sub.config(text="All students processed.")
            self._set_status("done", GREEN_HI, "#1a3c1a")

            messagebox.showinfo("Success", f"Scraping completed!\nSaved to:\n{out}")

        except Exception as e:
            self._failed += 1
            self.stat_failed.config(text=f"Failed: {self._failed}")
            self.log_message(f"Error: {str(e)}")
            self._set_status("error", RED, "#3d1a1a")
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")

        finally:
            self._is_scraping = False
            self.start_btn.configure(
                text="Start Scraping",
                image=self.play_icon,
                compound="left",
                fg_color=GREEN_BG,
                hover_color=GREEN_HOVER,
                text_color="#ffffff",
            )


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    root = ctk.CTk()
    app = ResultScraperGUI(root)
    root.mainloop()
