import random
import tkinter as tk
from datetime import date

from calculator import (
    lbs_to_kg,
    kg_to_lbs,
    calculate_earth_age
)

from data import (
    BACKGROUND_COLOR
)


class HomeScreen(tk.Frame):

    TAGLINE = "Discover your weight across the universe..."

    def __init__(self, parent, app):
        super().__init__(parent, bg=BACKGROUND_COLOR)

        self.app = app
        self.current_unit = "kg"

        self.tagline_index = 0
        self.glow_state = True

        self.canvas = tk.Canvas(
            self,
            bg=BACKGROUND_COLOR,
            highlightthickness=0
        )

        self.canvas.pack(
            fill="both",
            expand=True
        )

        self.draw_stars()

        self.content = tk.Frame(
            self.canvas,
            bg=BACKGROUND_COLOR
        )

        self.content_window = self.canvas.create_window(
            0,
            0,
            window=self.content
        )

        self.canvas.bind(
            "<Configure>",
            self.center_content
        )

        self.build_ui()

        self.animate_typing()
        self.animate_launch_glow()

    def center_content(self, event):

        self.canvas.coords(
            self.content_window,
            event.width / 2,
            event.height / 2
        )

    def draw_stars(self):

        width = max(
            self.app.winfo_screenwidth(),
            1600
        )

        height = max(
            self.app.winfo_screenheight(),
            1000
        )

        for _ in range(350):

            x = random.randint(0, width)
            y = random.randint(0, height)

            size = random.choice(
                [1, 1, 2, 2, 3]
            )

            color = random.choice(
                [
                    "white",
                    "#b3e5fc",
                    "#e1f5fe"
                ]
            )

            self.canvas.create_oval(
                x,
                y,
                x + size,
                y + size,
                fill=color,
                outline=color
            )

    def build_ui(self):

        title = tk.Label(
            self.content,
            text="BEYOND EARTH 🚀",
            bg=BACKGROUND_COLOR,
            fg="#4fc3f7",
            font=(
                "Courier New",
                34,
                "bold"
            )
        )

        title.pack(
            pady=(0, 15)
        )

        self.tagline_label = tk.Label(
            self.content,
            text="",
            bg=BACKGROUND_COLOR,
            fg="white",
            font=(
                "Arial",
                14
            )
        )

        self.tagline_label.pack(
            pady=(0, 35)
        )

        tk.Label(
            self.content,
            text="Enter your weight",
            bg=BACKGROUND_COLOR,
            fg="white",
            font=(
                "Arial",
                14
            )
        ).pack()

        self.weight_var = tk.StringVar()

        self.weight_entry = tk.Entry(
            self.content,
            textvariable=self.weight_var,
            justify="center",
            font=(
                "Arial",
                18
            ),
            width=14
        )

        self.weight_entry.pack(
            pady=(12, 18)
        )

        self.unit_btn = tk.Button(
            self.content,
            text="Unit: KG",
            command=self.toggle_unit,
            bg="#1b2a49",
            fg="white",
            relief="flat",
            padx=24,
            pady=10,
            cursor="hand2",
            font=(
                "Arial",
                11,
                "bold"
            )
        )

        self.unit_btn.pack(
            pady=(0, 25)
        )

        tk.Label(
            self.content,
            text="Date of Birth (Optional)",
            bg=BACKGROUND_COLOR,
            fg="white",
            font=(
                "Arial",
                14
            )
        ).pack()

        dob_frame = tk.Frame(
            self.content,
            bg=BACKGROUND_COLOR
        )

        dob_frame.pack(
            pady=15
        )

        self.day_var = tk.StringVar(value="Day")
        self.month_var = tk.StringVar(value="Month")
        self.year_var = tk.StringVar(value="Year")

        days = [str(i) for i in range(1, 32)]
        months = [str(i) for i in range(1, 13)]

        years = [
            str(i)
            for i in range(
                date.today().year,
                1900,
                -1
            )
        ]

        tk.OptionMenu(
            dob_frame,
            self.day_var,
            *days
        ).pack(
            side="left",
            padx=5
        )

        tk.OptionMenu(
            dob_frame,
            self.month_var,
            *months
        ).pack(
            side="left",
            padx=5
        )

        tk.OptionMenu(
            dob_frame,
            self.year_var,
            *years
        ).pack(
            side="left",
            padx=5
        )

        self.error_label = tk.Label(
            self.content,
            text="",
            bg=BACKGROUND_COLOR,
            fg="#ff5252",
            font=(
                "Arial",
                11,
                "bold"
            )
        )

        self.error_label.pack(
            pady=10
        )

        self.launch_btn = tk.Button(
            self.content,
            text="🚀 Launch",
            command=self.launch,
            bg="#4fc3f7",
            fg="black",
            relief="flat",
            font=(
                "Arial",
                16,
                "bold"
            ),
            padx=45,
            pady=14,
            cursor="hand2"
        )

        self.launch_btn.pack(
            pady=(10, 25)
        )


    def animate_typing(self):

        if self.tagline_index <= len(self.TAGLINE):

            self.tagline_label.config(
                text=self.TAGLINE[:self.tagline_index]
            )

            self.tagline_index += 1

            self.after(
                60,
                self.animate_typing
            )

    def animate_launch_glow(self):

        color = (
            "#4fc3f7"
            if self.glow_state
            else "#81d4fa"
        )

        self.launch_btn.config(
            bg=color
        )

        self.glow_state = (
            not self.glow_state
        )

        self.after(
            700,
            self.animate_launch_glow
        )

    def toggle_unit(self):

        value = self.weight_var.get().strip()

        try:

            if value:

                num = float(value)

                if self.current_unit == "kg":

                    self.weight_var.set(
                        f"{kg_to_lbs(num):.2f}"
                    )

                else:

                    self.weight_var.set(
                        f"{lbs_to_kg(num):.2f}"
                    )

        except ValueError:
            pass

        self.current_unit = (
            "lbs"
            if self.current_unit == "kg"
            else "kg"
        )

        self.unit_btn.config(
            text=f"Unit: {self.current_unit.upper()}"
        )


    def get_birth_date(self):

        if (
            self.day_var.get() == "Day"
            or self.month_var.get() == "Month"
            or self.year_var.get() == "Year"
        ):
            return None

        try:

            return date(
                int(self.year_var.get()),
                int(self.month_var.get()),
                int(self.day_var.get())
            )

        except Exception:
            return None

    def launch(self):

        self.error_label.config(text="")

        raw = self.weight_var.get().strip()

        try:

            weight = float(raw)

        except ValueError:

            self.error_label.config(
                text="Please enter a valid number."
            )
            return

        if weight <= 0:

            self.error_label.config(
                text="Weight must be greater than zero."
            )
            return

        if self.current_unit == "lbs":
            weight_kg = lbs_to_kg(weight)
        else:
            weight_kg = weight

        dob = self.get_birth_date()

        age = None

        if dob:
            age = calculate_earth_age(dob)

        self.app.show_results(
            weight_kg=weight_kg,
            dob=dob,
            earth_age=age
        )