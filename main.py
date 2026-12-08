"""
DAYWISE - Smart Days Calculator
Intermediate-level Python mini project using Tkinter and datetime.
No third-party packages are required.
Run: python main.py
"""
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, timedelta
import calendar

BG = "#0B1220"
PANEL = "#121D30"
PANEL_2 = "#18263D"
TEXT = "#F3F6FC"
MUTED = "#9AAAC0"
ACCENT = "#35D0B0"
BLUE = "#6EA8FE"
RED = "#FF7B85"

def parse_date(value: str) -> date:
    """Parse a date in DD-MM-YYYY format and validate it."""
    try:
        return date.strptime(value.strip(), "%d-%m-%Y")
    except AttributeError:  # Compatibility with Python versions before 3.14
        from datetime import datetime
        return datetime.strptime(value.strip(), "%d-%m-%Y").date()
    except ValueError:
        raise ValueError("Enter a valid date in DD-MM-YYYY format.")

def format_date(value: date) -> str:
    return value.strftime("%d %B %Y")

def age_parts(birth: date, today: date):
    if birth > today:
        raise ValueError("Date of birth cannot be in the future.")
    years = today.year - birth.year
    months = today.month - birth.month
    days = today.day - birth.day
    if days < 0:
        previous_month = today.month - 1 or 12
        previous_year = today.year if today.month > 1 else today.year - 1
        days += calendar.monthrange(previous_year, previous_month)[1]
        months -= 1
    if months < 0:
        months += 12
        years -= 1
    return years, months, days

class DaywiseApp:
    def __init__(self, root):
        self.root = root
        root.title("DAYWISE | Smart Days Calculator")
        root.geometry("900x700")
        root.minsize(760, 620)
        root.configure(bg=BG)
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("TNotebook", background=BG, borderwidth=0)
        self.style.configure("TNotebook.Tab", background=PANEL_2, foreground=TEXT,
                             padding=(18, 10), font=("Segoe UI", 10, "bold"))
        self.style.map("TNotebook.Tab", background=[("selected", ACCENT)],
                       foreground=[("selected", BG)])
        self.build_ui()

    def label(self, parent, text, size=10, color=TEXT, weight="normal"):
        return tk.Label(parent, text=text, bg=parent["bg"], fg=color,
                        font=("Segoe UI", size, weight))

    def entry(self, parent, default=""):
        e = tk.Entry(parent, bg="#0D1728", fg=TEXT, insertbackground=TEXT,
                     relief="flat", font=("Segoe UI", 12), highlightthickness=1,
                     highlightbackground="#2B3B54", highlightcolor=ACCENT)
        e.insert(0, default)
        e.pack(fill="x", ipady=10, pady=(6, 14))
        return e

    def button(self, parent, text, command, color=ACCENT):
        return tk.Button(parent, text=text, command=command, bg=color, fg=BG,
                         activebackground="#8BE9D7", activeforeground=BG,
                         relief="flat", cursor="hand2", font=("Segoe UI", 10, "bold"),
                         padx=16, pady=10)

    def build_ui(self):
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=34, pady=(26, 18))
        tk.Label(header, text="DAYWISE", bg=BG, fg=ACCENT,
                 font=("Segoe UI", 13, "bold")).pack(anchor="w")
        tk.Label(header, text="Smart Days Calculator", bg=BG, fg=TEXT,
                 font=("Segoe UI", 26, "bold")).pack(anchor="w", pady=(4, 2))
        tk.Label(header, text="Plan dates. Understand time. Make every day count.",
                 bg=BG, fg=MUTED, font=("Segoe UI", 10)).pack(anchor="w")
        self.today_var = tk.StringVar(value=f"Today: {format_date(date.today())}")
        tk.Label(header, textvariable=self.today_var, bg=BG, fg=BLUE,
                 font=("Segoe UI", 10, "bold")).pack(anchor="e")

        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", expand=True, padx=34, pady=(0, 20))
        self.diff_tab = tk.Frame(self.tabs, bg=PANEL)
        self.add_tab = tk.Frame(self.tabs, bg=PANEL)
        self.age_tab = tk.Frame(self.tabs, bg=PANEL)
        self.tabs.add(self.diff_tab, text="  DATE DIFFERENCE  ")
        self.tabs.add(self.add_tab, text="  ADD / SUBTRACT  ")
        self.tabs.add(self.age_tab, text="  AGE & BIRTHDAY  ")
        self.build_difference()
        self.build_add_subtract()
        self.build_age()

        footer = tk.Label(self.root, text="Built with Python • Tkinter • datetime",
                          bg=BG, fg="#65758D", font=("Segoe UI", 9))
        footer.pack(pady=(0, 12))

    def card_content(self, tab, title, subtitle):
        wrap = tk.Frame(tab, bg=PANEL)
        wrap.pack(fill="both", expand=True, padx=30, pady=26)
        self.label(wrap, title, 18, TEXT, "bold").pack(anchor="w")
        self.label(wrap, subtitle, 9, MUTED).pack(anchor="w", pady=(5, 22))
        return wrap

    def result_box(self, parent):
        box = tk.Frame(parent, bg=PANEL_2, padx=18, pady=16)
        box.pack(fill="x", pady=(18, 0))
        var = tk.StringVar(value="Your result will appear here.")
        tk.Label(box, textvariable=var, bg=PANEL_2, fg=ACCENT,
                 font=("Segoe UI", 13, "bold"), justify="left",
                 wraplength=700).pack(anchor="w")
        return var

    def build_difference(self):
        w = self.card_content(self.diff_tab, "Calculate date difference",
                              "Find the exact number of days between two calendar dates.")
        grid = tk.Frame(w, bg=PANEL)
        grid.pack(fill="x")
        left = tk.Frame(grid, bg=PANEL); left.pack(side="left", fill="x", expand=True, padx=(0, 12))
        right = tk.Frame(grid, bg=PANEL); right.pack(side="left", fill="x", expand=True, padx=(12, 0))
        self.label(left, "START DATE  •  DD-MM-YYYY", 9, MUTED, "bold").pack(anchor="w")
        self.start_entry = self.entry(left, date.today().strftime("%d-%m-%Y"))
        self.label(right, "END DATE  •  DD-MM-YYYY", 9, MUTED, "bold").pack(anchor="w")
        self.end_entry = self.entry(right, date.today().strftime("%d-%m-%Y"))
        self.button(w, "CALCULATE DIFFERENCE", self.calculate_difference).pack(anchor="w", pady=4)
        self.diff_result = self.result_box(w)

    def calculate_difference(self):
        try:
            start = parse_date(self.start_entry.get())
            end = parse_date(self.end_entry.get())
            delta = abs((end - start).days)
            earlier, later = sorted((start, end))
            weeks, days = divmod(delta, 7)
            self.diff_result.set(
                f"{delta:,} DAYS\n{weeks:,} weeks and {days} days\n"
                f"From {format_date(earlier)} to {format_date(later)}"
            )
        except ValueError as exc:
            messagebox.showerror("Invalid date", str(exc))

    def build_add_subtract(self):
        w = self.card_content(self.add_tab, "Add or subtract days",
                              "Move forward or backward from a starting date.")
        self.label(w, "START DATE  •  DD-MM-YYYY", 9, MUTED, "bold").pack(anchor="w")
        self.base_entry = self.entry(w, date.today().strftime("%d-%m-%Y"))
        self.label(w, "NUMBER OF DAYS", 9, MUTED, "bold").pack(anchor="w")
        self.days_entry = self.entry(w, "30")
        self.operation = tk.StringVar(value="Add")
        row = tk.Frame(w, bg=PANEL); row.pack(anchor="w", pady=(0, 10))
        for option in ("Add", "Subtract"):
            tk.Radiobutton(row, text=option, variable=self.operation, value=option,
                           bg=PANEL, fg=TEXT, selectcolor=PANEL_2, activebackground=PANEL,
                           activeforeground=ACCENT, font=("Segoe UI", 10)).pack(side="left", padx=(0, 18))
        self.button(w, "CALCULATE NEW DATE", self.calculate_new_date).pack(anchor="w")
        self.add_result = self.result_box(w)

    def calculate_new_date(self):
        try:
            start = parse_date(self.base_entry.get())
            count = int(self.days_entry.get().strip())
            if count < 0:
                raise ValueError("Enter a positive whole number of days.")
            result = start + timedelta(days=count if self.operation.get() == "Add" else -count)
            self.add_result.set(f"NEW DATE: {format_date(result)}\n"
                                f"{count:,} days {self.operation.get().lower()}ed "
                                f"{format_date(start)}")
        except (ValueError, OverflowError) as exc:
            messagebox.showerror("Invalid input", str(exc) or "Date is outside the supported range.")

    def build_age(self):
        w = self.card_content(self.age_tab, "Age & next birthday",
                              "Calculate completed age and find the next birthday date.")
        self.label(w, "DATE OF BIRTH  •  DD-MM-YYYY", 9, MUTED, "bold").pack(anchor="w")
        self.birth_entry = self.entry(w, "01-01-2005")
        self.button(w, "CALCULATE AGE", self.calculate_age).pack(anchor="w")
        self.age_result = self.result_box(w)

    def calculate_age(self):
        try:
            birth = parse_date(self.birth_entry.get())
            today = date.today()
            years, months, days = age_parts(birth, today)
            # Handle leap-day birthdays in non-leap years (use 28 February).
            try:
                next_birthday = birth.replace(year=today.year)
            except ValueError:
                next_birthday = date(today.year, 2, 28)
            if next_birthday < today:
                try:
                    next_birthday = birth.replace(year=today.year + 1)
                except ValueError:
                    next_birthday = date(today.year + 1, 2, 28)
            remaining = (next_birthday - today).days
            weekday = birth.strftime("%A")
            self.age_result.set(
                f"AGE: {years} YEARS, {months} MONTHS, {days} DAYS\n"
                f"Born on: {weekday}\n"
                f"Next birthday: {format_date(next_birthday)}\n"
                f"Days until next birthday: {remaining}"
            )
        except (ValueError, OverflowError) as exc:
            messagebox.showerror("Invalid date", str(exc))

if __name__ == "__main__":
    root = tk.Tk()
    app = DaywiseApp(root)
    root.mainloop()
