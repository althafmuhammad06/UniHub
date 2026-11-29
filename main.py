import random
import tkinter as tk
from tkinter import filedialog, messagebox
import customtkinter as ctk

# App appearance settings
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class StudentHubApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Student All-in-One Hub")
        self.geometry("900x600")
        self.minsize(800, 550)

        # Shared state
        self.expenses = []
        self.timer_running = False
        self.timer_seconds = 25 * 60
        self.timer_job = None

        # Main container frame where pages are swapped
        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.pack(fill="both", expand=True, padx=20, pady=20)

        self.show_home()

    def clear_container(self):
        """Removes all widgets from the main container before switching views."""
        if self.timer_job:
            self.after_cancel(self.timer_job)
            self.timer_job = None
            self.timer_running = False

        for widget in self.container.winfo_children():
            widget.destroy()

    # ==========================================
    # 1. HOME SCREEN (CARD MENU)
    # ==========================================
    def show_home(self):
        self.clear_container()

        header = ctk.CTkLabel(
            self.container,
            text="Student Hub",
            font=ctk.CTkFont(size=32, weight="bold"),
        )
        header.pack(pady=(10, 5))

        subtitle = ctk.CTkLabel(
            self.container,
            text="Select a module to get started",
            font=ctk.CTkFont(size=15),
            text_color="gray",
        )
        subtitle.pack(pady=(0, 30))

        # Grid for cards
        cards_frame = ctk.CTkFrame(self.container, fg_color="transparent")
        cards_frame.pack(fill="both", expand=True)
        cards_frame.grid_columnconfigure((0, 1, 2), weight=1, uniform="cards")
        cards_frame.grid_rowconfigure(0, weight=1)

        self.create_card(
            parent=cards_frame,
            col=0,
            title="Productivity",
            desc="Pomodoro Timer & Budget / Expense Tracker to stay on top of your day.",
            btn_text="Open Productivity",
            command=self.show_productivity,
        )

        self.create_card(
            parent=cards_frame,
            col=1,
            title="Mini Games",
            desc="Take a quick study break with lightweight built-in games.",
            btn_text="Play Games",
            command=self.show_games,
        )

        self.create_card(
            parent=cards_frame,
            col=2,
            title="Academic Helper",
            desc="Quick access to PDF merging, splitting, and PPT-to-PDF tools.",
            btn_text="Open Tools",
            command=self.show_academic,
        )

    def create_card(self, parent, col, title, desc, btn_text, command):
        """Helper to build a uniform card widget."""
        card = ctk.CTkFrame(parent, corner_radius=16)
        card.grid(row=0, column=col, padx=12, pady=12, sticky="nsew")

        ctk.CTkLabel(
            card, text=title, font=ctk.CTkFont(size=22, weight="bold")
        ).pack(pady=(30, 10), padx=15)

        ctk.CTkLabel(
            card,
            text=desc,
            font=ctk.CTkFont(size=14),
            text_color="gray75",
            wraplength=200,
            justify="center",
        ).pack(pady=10, padx=15, expand=True)

        ctk.CTkButton(
            card, text=btn_text, height=40, corner_radius=10, command=command
        ).pack(pady=(10, 25), padx=20, fill="x")

    def add_top_bar(self, title_text):
        """Adds a Back button and section title to sub-pages."""
        top_bar = ctk.CTkFrame(self.container, fg_color="transparent")
        top_bar.pack(fill="x", pady=(0, 15))

        ctk.CTkButton(
            top_bar, text="← Back to Hub", width=120, command=self.show_home
        ).pack(side="left")

        ctk.CTkLabel(
            top_bar, text=title_text, font=ctk.CTkFont(size=24, weight="bold")
        ).pack(side="left", padx=20)

    # ==========================================
    # 2. PRODUCTIVITY SECTION (TABS)
    # ==========================================
    def show_productivity(self):
        self.clear_container()
        self.add_top_bar("Productivity Tools")

        tabview = ctk.CTkTabview(self.container)
        tabview.pack(fill="both", expand=True)

        pomo_tab = tabview.add("Pomodoro Timer")
        budget_tab = tabview.add("Expense Tracker")

        # --- Pomodoro Tab ---
        self.timer_seconds = 25 * 60
        self.timer_label = ctk.CTkLabel(
            pomo_tab, text="25:00", font=ctk.CTkFont(size=64, weight="bold")
        )
        self.timer_label.pack(pady=40)

        btn_frame = ctk.CTkFrame(pomo_tab, fg_color="transparent")
        btn_frame.pack(pady=10)

        ctk.CTkButton(btn_frame, text="Start", command=self.start_timer).pack(
            side="left", padx=10
        )
        ctk.CTkButton(btn_frame, text="Pause", command=self.pause_timer).pack(
            side="left", padx=10
        )
        ctk.CTkButton(
            btn_frame, text="Reset", fg_color="gray40", command=self.reset_timer
        ).pack(side="left", padx=10)

        # --- Expense Tracker Tab ---
        input_frame = ctk.CTkFrame(budget_tab, fg_color="transparent")
        input_frame.pack(fill="x", pady=10)

        self.item_entry = ctk.CTkEntry(input_frame, placeholder_text="Item (e.g., Coffee)")
        self.item_entry.pack(side="left", padx=5, expand=True, fill="x")

        self.amount_entry = ctk.CTkEntry(input_frame, placeholder_text="Amount (₹)")
        self.amount_entry.pack(side="left", padx=5, width=140)

        ctk.CTkButton(input_frame, text="Add Expense", command=self.add_expense).pack(
            side="left", padx=5
        )

        self.expense_box = ctk.CTkTextbox(budget_tab, height=250)
        self.expense_box.pack(fill="both", expand=True, pady=10)

        self.total_label = ctk.CTkLabel(
            budget_tab, text="Total: ₹0.00", font=ctk.CTkFont(size=18, weight="bold")
        )
        self.total_label.pack(anchor="e", pady=5)
        self.refresh_expenses()

    def start_timer(self):
        if not self.timer_running:
            self.timer_running = True
            self.countdown()

    def pause_timer(self):
        self.timer_running = False
        if self.timer_job:
            self.after_cancel(self.timer_job)
            self.timer_job = None

    def reset_timer(self):
        self.pause_timer()
        self.timer_seconds = 25 * 60
        self.timer_label.configure(text="25:00")

    def countdown(self):
        if self.timer_running and self.timer_seconds > 0:
            mins, secs = divmod(self.timer_seconds, 60)
            self.timer_label.configure(text=f"{mins:02d}:{secs:02d}")
            self.timer_seconds -= 1
            self.timer_job = self.after(1000, self.countdown)
        elif self.timer_seconds == 0:
            self.timer_running = False
            self.timer_label.configure(text="00:00")
            messagebox.showinfo("Pomodoro", "Time's up! Take a 5-minute break.")

    def add_expense(self):
        item = self.item_entry.get().strip()
        try:
            amount = float(self.amount_entry.get().strip())
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number for amount.")
            return

        if item:
            self.expenses.append((item, amount))
            self.item_entry.delete(0, "end")
            self.amount_entry.delete(0, "end")
            self.refresh_expenses()

    def refresh_expenses(self):
        self.expense_box.delete("1.0", "end")
        total = 0.0
        for item, amt in self.expenses:
            self.expense_box.insert("end", f"• {item}: ₹{amt:.2f}\n")
            total += amt
        self.total_label.configure(text=f"Total: ₹{total:.2f}")

    # ==========================================
    # 3. MINI GAMES SECTION
    # ==========================================
    def show_games(self):
        self.clear_container()
        self.add_top_bar("Mini Games — Guess the Number")

        self.secret_number = random.randint(1, 50)
        self.attempts = 0

        game_card = ctk.CTkFrame(self.container, corner_radius=16)
        game_card.pack(pady=30, padx=100, fill="both", expand=True)

        ctk.CTkLabel(
            game_card,
            text="I'm thinking of a number between 1 and 50.",
            font=ctk.CTkFont(size=18),
        ).pack(pady=(40, 15))

        self.guess_entry = ctk.CTkEntry(
            game_card, placeholder_text="Enter your guess", width=200
        )
        self.guess_entry.pack(pady=10)

        ctk.CTkButton(game_card, text="Submit Guess", command=self.check_guess).pack(
            pady=10
        )

        self.game_feedback = ctk.CTkLabel(
            game_card, text="", font=ctk.CTkFont(size=16, weight="bold")
        )
        self.game_feedback.pack(pady=20)

    def check_guess(self):
        try:
            guess = int(self.guess_entry.get().strip())
        except ValueError:
            self.game_feedback.configure(text="Enter a valid integer!", text_color="orange")
            return

        self.attempts += 1
        if guess < self.secret_number:
            self.game_feedback.configure(text="Too low! Try higher.", text_color="skyblue")
        elif guess > self.secret_number:
            self.game_feedback.configure(text="Too high! Try lower.", text_color="skyblue")
        else:
            self.game_feedback.configure(
                text=f"Correct! You got it in {self.attempts} tries. Starting new game...",
                text_color="lightgreen",
            )
            self.secret_number = random.randint(1, 50)
            self.attempts = 0
        self.guess_entry.delete(0, "end")

    # ==========================================
    # 4. ACADEMIC HELPER SECTION
    # ==========================================
    def show_academic(self):
        self.clear_container()
        self.add_top_bar("Academic Helper Tools")

        tool_frame = ctk.CTkFrame(self.container, corner_radius=16)
        tool_frame.pack(pady=20, padx=40, fill="both", expand=True)

        ctk.CTkLabel(
            tool_frame,
            text="PDF & Document Utilities",
            font=ctk.CTkFont(size=20, weight="bold"),
        ).pack(pady=(30, 10))

        ctk.CTkButton(
            tool_frame,
            text="Merge Multiple PDFs",
            width=260,
            height=45,
            command=self.merge_pdfs_placeholder,
        ).pack(pady=12)

        ctk.CTkButton(
            tool_frame,
            text="Convert PPTX to PDF",
            width=260,
            height=45,
            command=self.ppt_to_pdf_placeholder,
        ).pack(pady=12)

    def merge_pdfs_placeholder(self):
        files = filedialog.askopenfilenames(
            title="Select PDFs to Merge", filetypes=[("PDF Files", "*.pdf")]
        )
        if files:
            # Hook up `pypdf.PdfWriter()` here to merge the selected files
            messagebox.showinfo(
                "Files Selected",
                f"Selected {len(files)} PDF(s).\nNext step: install 'pypdf' to merge and save them.",
            )

    def ppt_to_pdf_placeholder(self):
        file = filedialog.askopenfilename(
            title="Select PowerPoint File", filetypes=[("PowerPoint", "*.pptx *.ppt")]
        )
        if file:
            # Hook up `comtypes` (Windows) or LibreOffice CLI (cross-platform) here
            messagebox.showinfo(
                "File Selected",
                f"Selected: {file}\nNext step: use LibreOffice CLI or comtypes to export to PDF.",
            )


if __name__ == "__main__":
    app = StudentHubApp()
    app.mainloop()
