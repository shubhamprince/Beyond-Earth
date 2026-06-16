import tkinter as tk
from PIL import Image, ImageTk
from calculator import generate_all_results, get_extremes
from data import PLANETS, BACKGROUND_COLOR, CARD_COLOR
from ui.popup import FunFactPopup


class ResultsScreen(tk.Frame):

    CARD_WIDTH = 380
    CARD_HEIGHT = 300  
    CARD_HEIGHT_BADGE = 340  
    COLUMNS = 3
    CARD_PADX = 10
    CARD_PADY = 20
    TOP_OFFSET = 190  

    def __init__(self, parent, app, weight_kg, earth_age=None):
        super().__init__(parent, bg=BACKGROUND_COLOR)

        self.app = app
        self.weight_kg = weight_kg
        self.earth_age = earth_age

        self.results = generate_all_results(weight_kg, earth_age)
        self.lightest_planet, self.heaviest_planet = get_extremes(self.results)

        self._bg_image = None       
        self._raw_bg = None         
        self._planet_images = {}   
        self._load_planet_images()
        self.build_ui()


    def _load_planet_images(self):
        """Pre-load all planet images at card size. Silently skips missing files."""
        IMG_SIZE = (100, 100)
        for result in self.results:
            name = result["name"]
            path = f"assets/planets/{name.lower()}.jpg"
            try:
                img = Image.open(path).resize(IMG_SIZE, Image.Resampling.LANCZOS)
                self._planet_images[name] = ImageTk.PhotoImage(img)
            except FileNotFoundError:
                self._planet_images[name] = None


    def build_ui(self):
        self.update_idletasks()
        sw = self.app.winfo_screenwidth()
        sh = self.app.winfo_screenheight()

        self.scrollbar = tk.Scrollbar(self, orient="vertical")
        self.scrollbar.pack(side="right", fill="y")

        self.canvas = tk.Canvas(
            self,
            bg=BACKGROUND_COLOR,
            highlightthickness=0,
            bd=0,
            yscrollcommand=self._on_yscroll_update,
        )
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.config(command=self._scroll_to)

        self._raw_bg = Image.open("assets/space_bg.png").resize(
            (sw, sh), Image.Resampling.LANCZOS
        )
        self._bg_image = ImageTk.PhotoImage(self._raw_bg)

        self._bg_id = self.canvas.create_image(0, 0, image=self._bg_image, anchor="nw")

        self._title_id = self.canvas.create_text(
            sw // 2, 70,
            text="🪐 Discover Yourself Beyond Earth",
            fill="#4fc3f7",
            font=("Courier New", 30, "bold"),
        )
        self._weight_id = self.canvas.create_text(
            sw // 2, 130,
            text=f"Your Weight on Earth: {self.weight_kg:.2f} kg",
            fill="#ffd54f",
            font=("Arial", 16, "bold"),
        )

        self._card_windows = []
        self._place_cards(sw)

        self._place_bottom(sw)

        self.canvas.update_idletasks()
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

        self.canvas.bind("<Configure>", self._on_resize)
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)


    def _get_scroll_offset_px(self):
        """Return the current top-of-viewport y in canvas pixels."""
        sr = self.canvas.cget("scrollregion")
        if not sr:
            return 0
        parts = list(map(float, sr.split()))
        total_h = parts[3] - parts[1]
        frac = self.canvas.yview()[0]
        return frac * total_h

    def _pin_background(self):
        """Move the background image so it always covers the visible area."""
        y_offset = self._get_scroll_offset_px()
        self.canvas.coords(self._bg_id, 0, y_offset)

    def _on_yscroll_update(self, first, last):
        """Called by the canvas whenever the view fraction changes."""
        self.scrollbar.set(first, last)
        self._pin_background()

    def _scroll_to(self, *args):
        """Proxy scrollbar → canvas, then re-pin background."""
        self.canvas.yview(*args)
        self._pin_background()

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        self._pin_background()


    def _place_cards(self, canvas_width):
        cols = self.COLUMNS
        card_w = self.CARD_WIDTH
        padx = self.CARD_PADX
        top = self.TOP_OFFSET
        ROW_STRIDE = 360  

        grid_w = cols * card_w + (cols - 1) * padx * 2
        start_x = (canvas_width - grid_w) // 2

        for index, result in enumerate(self.results):
            row = index // cols
            col = index % cols

            x = start_x + col * (card_w + padx * 2) + card_w // 2
            y = top + row * ROW_STRIDE

            card_frame = self._make_card_frame(self.canvas, result)

            win_id = self.canvas.create_window(
                x, y,
                window=card_frame,
                width=self.CARD_WIDTH,
                height=self.CARD_HEIGHT,
                anchor="n",
                tags="card",
            )
            self._card_windows.append((win_id, row, col))

        self._total_rows = (len(self.results) + cols - 1) // cols
        self._grid_bottom_y = top + self._total_rows * ROW_STRIDE
        self._ROW_STRIDE = ROW_STRIDE

    def _place_bottom(self, canvas_width):
        btn = tk.Button(
            self.canvas,
            text="🌍 Back To Earth",
            command=self.go_back,
            bg="#4fc3f7",
            fg="black",
            relief="flat",
            font=("Arial", 14, "bold"),
            padx=60,
            pady=15,
        )

        self._bottom_id = self.canvas.create_window(
            canvas_width // 2,
            self._grid_bottom_y + 40,
            window=btn,
            anchor="n",
        )


    def _make_card_frame(self, parent, result):
        planet_name = result["name"]
        accent = result["color"]

        border_color = accent
        border_width = 2
        badge = ""

        if planet_name == self.lightest_planet:
            border_color = "#81d4fa"
            border_width = 4
            badge = "Lightest Here 🪶"
        elif planet_name == self.heaviest_planet:
            border_color = "#ff7043"
            border_width = 4
            badge = "Heaviest Here 🏋️"

        card = tk.Frame(
            parent,
            bg=CARD_COLOR,
            highlightbackground=border_color,
            highlightthickness=border_width,
        )

        tk.Label(card, text=f"{result['emoji']} {planet_name}",
                 bg=CARD_COLOR, fg=accent,
                 font=("Courier New", 18, "bold")).pack(pady=(10, 2))

        if badge:
            tk.Label(card, text=badge, bg=CARD_COLOR, fg=border_color,
                     font=("Arial", 9, "bold")).pack()

        middle = tk.Frame(card, bg=CARD_COLOR)
        middle.pack(fill="x", padx=12, pady=(6, 2))

        photo = self._planet_images.get(planet_name)
        if photo:
            img_label = tk.Label(middle, image=photo, bg=CARD_COLOR)
            img_label.pack(side="left", padx=(4, 12), anchor="center")

        stats = tk.Frame(middle, bg=CARD_COLOR)
        stats.pack(side="left", anchor="center", fill="y")

        age_text = "Enter DOB for age" if result["age"] is None else result["age"]

        for label, value in [
            ("Weight",      f"{result['weight']:.2f} kg"),
            ("Age",         age_text),
            ("Jump Height", f"{result['jump_height']} m"),
        ]:
            tk.Label(stats, text=label,
                     bg=CARD_COLOR, fg="#b0bec5",
                     font=("Arial", 8)).pack(anchor="w")
            tk.Label(stats, text=value,
                     bg=CARD_COLOR, fg="white",
                     font=("Arial", 12, "bold")).pack(anchor="w", pady=(0, 4))

        tk.Label(card, text=result["escape"],
                 bg=CARD_COLOR, fg="#ffd54f", wraplength=340,
                 justify="center", font=("Arial", 9, "italic")).pack(pady=(4, 2))

        btn = tk.Button(card, text="Fun Fact ✨", bg=accent, fg="black",
                        relief="flat", font=("Arial", 10, "bold"),
                        command=lambda n=planet_name: self.show_fun_fact(n))
        btn.place(relx=0.5, rely=1.0, anchor="s", y=-12)

        return card


    def _on_resize(self, event):
        w = event.width
        sh = self.app.winfo_screenheight()

        self._raw_bg = Image.open("assets/space_bg.png").resize(
            (max(w, 1), sh), Image.Resampling.LANCZOS
        )
        self._bg_image = ImageTk.PhotoImage(self._raw_bg)
        self.canvas.itemconfig(self._bg_id, image=self._bg_image)
        self._pin_background()

        self.canvas.coords(self._title_id, w // 2, 70)
        self.canvas.coords(self._weight_id, w // 2, 130)

        cols = self.COLUMNS
        card_w = self.CARD_WIDTH
        padx = self.CARD_PADX
        top = self.TOP_OFFSET

        grid_w = cols * card_w + (cols - 1) * padx * 2
        start_x = (w - grid_w) // 2

        for win_id, row, col in self._card_windows:
            x = start_x + col * (card_w + padx * 2) + card_w // 2
            y = top + row * self._ROW_STRIDE
            self.canvas.coords(win_id, x, y)

        self.canvas.coords(self._bottom_id, w // 2, self._grid_bottom_y + 20)
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))


    def show_fun_fact(self, planet_name):
        self.app.play_whoosh()
        planet = PLANETS[planet_name]
        FunFactPopup(self, planet_name, planet["facts"], planet["color"])

    def go_back(self):
        self.app.play_whoosh()
        self.app.show_home()