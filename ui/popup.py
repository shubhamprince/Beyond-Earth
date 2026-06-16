"""
popup.py

Stylish space-themed popup used for displaying
planet fun facts.
"""

import tkinter as tk

from data import BACKGROUND_COLOR


class FunFactPopup(tk.Toplevel):
    def __init__(self, parent, planet_name, facts, accent_color):
        super().__init__(parent)

        self.title(f"{planet_name} ✨")
        self.configure(bg=BACKGROUND_COLOR)

        self.geometry("500x350")
        self.resizable(False, False)

        self.transient(parent)
        self.grab_set()

        self._center(parent)

        # ---------------------------------
        # Header
        # ---------------------------------

        header = tk.Label(
            self,
            text=f"{planet_name} ✨",
            bg=BACKGROUND_COLOR,
            fg=accent_color,
            font=("Courier New", 20, "bold")
        )
        header.pack(pady=(20, 10))

        # ---------------------------------
        # Subtitle
        # ---------------------------------

        subtitle = tk.Label(
            self,
            text="Interesting facts from across the universe",
            bg=BACKGROUND_COLOR,
            fg="white",
            font=("Arial", 10)
        )
        subtitle.pack()

        # ---------------------------------
        # Facts Area
        # ---------------------------------

        facts_frame = tk.Frame(
            self,
            bg="#0f1e3c",
            highlightbackground=accent_color,
            highlightthickness=2
        )
        facts_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        for index, fact in enumerate(facts, start=1):

            lbl = tk.Label(
                facts_frame,
                text=f"{index}. {fact}",
                bg="#0f1e3c",
                fg="white",
                justify="left",
                wraplength=400,
                anchor="w",
                font=("Arial", 11)
            )

            lbl.pack(
                fill="x",
                padx=15,
                pady=10
            )

        # ---------------------------------
        # Close Button
        # ---------------------------------

        close_btn = tk.Button(
            self,
            text="Close",
            command=self.destroy,
            bg=accent_color,
            fg="black",
            activebackground=accent_color,
            font=("Arial", 11, "bold"),
            bd=0,
            padx=20,
            pady=8,
            cursor="hand2"
        )
        close_btn.pack(pady=(0, 20))

    # =====================================
    # Center Popup
    # =====================================

    def _center(self, parent):
        self.update_idletasks()

        width = 500
        height = 350

        x = (
            parent.winfo_rootx()
            + (parent.winfo_width() // 2)
            - (width // 2)
        )

        y = (
            parent.winfo_rooty()
            + (parent.winfo_height() // 2)
            - (height // 2)
        )

        self.geometry(
            f"{width}x{height}+{x}+{y}"
        )