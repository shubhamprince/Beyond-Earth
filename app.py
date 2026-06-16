import os
import tkinter as tk
from tkinter import messagebox

import pygame

from data import WINDOW_WIDTH, WINDOW_HEIGHT
from ui.home_screen import HomeScreen
from ui.results_screen import ResultsScreen


class BeyondEarthApp(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("Beyond Earth 🚀")

        try:
            self.state("zoomed")
        except:
            self.geometry(
                f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}"
            )

        self.minsize(1100, 700)

        self.current_frame = None

        self.user_weight_kg = None
        self.user_dob = None
        self.user_age = None

        self.is_muted = False
        self.audio_available = False

        self._initialize_audio()

        self.show_home()

    def _initialize_audio(self):

        try:

            pygame.mixer.init()

            music_path = os.path.join(
                "assets",
                "sounds",
                "background.wav"
            )

            if os.path.exists(music_path):

                pygame.mixer.music.load(
                    music_path
                )

                pygame.mixer.music.set_volume(
                    0.35
                )

                pygame.mixer.music.play(-1)

            self.audio_available = True

        except Exception as e:

            print(
                "Audio unavailable:",
                e
            )

            self.audio_available = False

    def toggle_mute(self):

        self.is_muted = not self.is_muted

        if not self.audio_available:
            return

        if self.is_muted:

            pygame.mixer.music.set_volume(
                0
            )

        else:

            pygame.mixer.music.set_volume(
                0.35
            )

    def play_whoosh(self):

        if not self.audio_available:
            return

        if self.is_muted:
            return

        try:

            sound_path = os.path.join(
                "assets",
                "sounds",
                "whoosh.wav"
            )

            if os.path.exists(sound_path):

                sound = pygame.mixer.Sound(
                    sound_path
                )

                sound.set_volume(
                    0.5
                )

                sound.play()

        except Exception as e:

            print(
                "Sound error:",
                e
            )

    def clear_screen(self):

        if self.current_frame:
            self.current_frame.destroy()

    def show_home(self):

        self.clear_screen()

        self.current_frame = HomeScreen(
            parent=self,
            app=self
        )

        self.current_frame.pack(
            fill="both",
            expand=True
        )

    def show_results(
        self,
        weight_kg,
        dob=None,
        earth_age=None
    ):

        self.user_weight_kg = weight_kg
        self.user_dob = dob
        self.user_age = earth_age

        self.clear_screen()

        self.current_frame = ResultsScreen(
            parent=self,
            app=self,
            weight_kg=weight_kg,
            earth_age=earth_age
        )

        self.current_frame.pack(
            fill="both",
            expand=True
        )

    def show_error(
        self,
        message
    ):

        messagebox.showerror(
            "Beyond Earth",
            message
        )