import customtkinter as ctk
import pygame.mixer
import pyttsx3
import threading
import os
import sys
from tkinter import messagebox

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# --- Configuration ---
IPA_SOUNDS_FOLDER = "IPA_SOUNDS"
WORDS_SOUNDS_FOLDER = "WORDS_SOUNDS"
COLOR_BG = "black"
COLOR_ACCENT = "#333333"

pygame.mixer.init()

# Mapped precisely to the provided Silicon Pad Layout
# Mapped precisely to the provided Silicon Pad Layout
DEFAULT_MAP = {
    # Number Row
    '1': {'ipa_file': 'door.mp3', 'word_file': 'door_en_gb_1.mp3', 'ipa': '/ɔː/', 'word': 'Door'},
    '2': {'ipa_file': 'cat.mp3', 'word_file': 'cat_en_gb_1.mp3', 'ipa': '/æ/', 'word': 'Cat'},
    '3': {'ipa_file': 'up.mp3', 'word_file': 'up.mp3', 'ipa': '/ʌ/', 'word': 'Up'},
    '4': {'ipa_file': 'far.mp3', 'word_file': 'far.mp3', 'ipa': '/ɑː/', 'word': 'Far'},
    '5': {'ipa_file': 'on.mp3', 'word_file': 'ON.mp3', 'ipa': '/ɒ/', 'word': 'On'},
    '6': {'ipa_file': 'bed.mp3', 'word_file': 'bed_en_gb_1.mp3', 'ipa': '/e/', 'word': 'Bed'},
    '7': {'ipa_file': 'teacher.mp3', 'word_file': 'teacher_en_gb_1.mp3', 'ipa': '/ə/', 'word': 'Teacher'},
    '8': {'ipa_file': '3bird.mp3', 'word_file': 'bird_en_gb_1.mp3', 'ipa': '/ɜː/', 'word': 'Bird'},
    '9': {'ipa_file': 'good.mp3', 'word_file': 'good_en_gb_1.mp3', 'ipa': '/ʊ/', 'word': 'Good'},
    '0': {'ipa_file': 'shoot.mp3', 'word_file': 'shoot_en_gb_1.mp3', 'ipa': '/uː/', 'word': 'Shoot'},
    '-': {'ipa_file': 'sheep.mp3', 'word_file': 'sheep_en_gb_1.mp3', 'ipa': '/iː/', 'word': 'Sheep'},
    '=': {'ipa_file': 'ship.mp3', 'word_file': 'ship_en_gb_1.mp3', 'ipa': '/ɪ/', 'word': 'Ship'},

    # QWERTY Row
    'q': {'ipa_file': 'pea.mp3', 'word_file': 'pea_en_gb_1.mp3', 'ipa': '/p/', 'word': 'Pea'},
    'w': {'ipa_file': 'wet.mp3', 'word_file': 'wet_en_gb_1.mp3', 'ipa': '/w/', 'word': 'Wet'},
    'e': {'ipa_file': 'love.mp3', 'word_file': 'love_en_gb_1.mp3', 'ipa': '/l/', 'word': 'Love'},
    'r': {'ipa_file': 'red.mp3', 'word_file': 'RED.mp3', 'ipa': '/r/', 'word': 'Red'},
    't': {'ipa_file': 'tea.mp3', 'word_file': 'tea_en_gb_1.mp3', 'ipa': '/t/', 'word': 'Tea'},
    'y': {'ipa_file': 'j-usual.mp3', 'word_file': 'usual.mp3', 'ipa': '/j/', 'word': 'Usual'},
    'u': {'ipa_file': 'cheese.mp3', 'word_file': 'cheese_en_gb_1.mp3', 'ipa': '/tʃ/', 'word': 'Cheese'},
    'i': {'ipa_file': 'shall.mp3', 'word_file': 'shall_en_gb_1.mp3', 'ipa': '/ʃ/', 'word': 'Shall'},
    'o': {'ipa_file': 'television.mp3', 'word_file': 'television_en_gb_1.mp3', 'ipa': '/ʒ/', 'word': 'Television'},
    'p': {'ipa_file': 'Tourist.mp3', 'word_file': 'tourist_en_gb_1.mp3', 'ipa': '/ʊə/', 'word': 'Tourist'},
    '[': {'ipa_file': 'boy.mp3', 'word_file': 'boy_en_gb_1.mp3', 'ipa': '/ɔɪ/', 'word': 'Boy'},
    ']': {'ipa_file': 'show_.mp3', 'word_file': 'show_en_gb_1.mp3', 'ipa': '/əʊ/', 'word': 'Show'},

    # Home Row
    'a': {'ipa_file': 'sing.mp3', 'word_file': 'sing_en_gb_1.mp3', 'ipa': '/ŋ/', 'word': 'Sing'},
    's': {'ipa_file': 'see.mp3', 'word_file': 'see_en_gb_1.mp3', 'ipa': '/s/', 'word': 'See'},
    'd': {'ipa_file': 'dog.mp3', 'word_file': 'dog_en_gb_1.mp3', 'ipa': '/d/', 'word': 'Dog'},
    'f': {'ipa_file': 'fly.mp3', 'word_file': 'fly.mp3', 'ipa': '/f/', 'word': 'Fly'},
    'g': {'ipa_file': 'go.mp3', 'word_file': 'go_en_gb_1.mp3', 'ipa': '/g/', 'word': 'Go'},
    'h': {'ipa_file': 'hat.mp3', 'word_file': 'hat_en_gb_1.mp3', 'ipa': '/h/', 'word': 'Hat'},
    'j': {'ipa_file': 'June.mp3', 'word_file': 'june_en_gb_1.mp3', 'ipa': '/dʒ/', 'word': 'June'},
    'k': {'ipa_file': 'car.mp3', 'word_file': 'car.mp3', 'ipa': '/k/', 'word': 'Car'},
    'l': {'ipa_file': 'eə-hair.mp3', 'word_file': 'hair_en_gb_1.mp3', 'ipa': '/eə/', 'word': 'Hair'},
    ';': {'ipa_file': 'my.mp3', 'word_file': 'my.mp3', 'ipa': '/aɪ/', 'word': 'My'},
    '\'': {'ipa_file': 'cow.mp3', 'word_file': 'cow.mp3', 'ipa': '/aʊ/', 'word': 'Cow'},

    # Bottom Row
    'z': {'ipa_file': 'zoo.mp3', 'word_file': 'zoo_en_gb_1.mp3', 'ipa': '/z/', 'word': 'Zoo'},
    'x': {'ipa_file': 'think.mp3', 'word_file': 'think_en_gb_1.mp3', 'ipa': '/θ/', 'word': 'Think'},
    'c': {'ipa_file': 'this.mp3', 'word_file': 'this_en_gb_1.mp3', 'ipa': '/ð/', 'word': 'This'},
    'v': {'ipa_file': 'video.mp3', 'word_file': 'video_en_gb_1.mp3', 'ipa': '/v/', 'word': 'Video'},
    'b': {'ipa_file': 'boat.mp3', 'word_file': 'boat_en_gb_1.mp3', 'ipa': '/b/', 'word': 'Boat'},
    'n': {'ipa_file': 'now.mp3', 'word_file': 'now_en_gb_1.mp3', 'ipa': '/n/', 'word': 'Now'},
    'm': {'ipa_file': 'man.mp3', 'word_file': 'MAN.mp3', 'ipa': '/m/', 'word': 'Man'},
    ',': {'ipa_file': 'wait.mp3', 'word_file': 'wait_en_gb_1.mp3', 'ipa': '/eɪ/', 'word': 'Wait'},
    '.': {'ipa_file': 'ɪə_here_.mp3', 'word_file': 'here_en_gb_1.mp3', 'ipa': '/ɪə/', 'word': 'Here'}
}

current_key_map = {k: k for k in DEFAULT_MAP.keys()}

class AccessibleIPAApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("IPA Accessibility Tool")
        self.geometry("900x600")
        self.resizable(False, False)

        ctk.set_appearance_mode("Dark")
        self.configure(fg_color="black")

        self.app_volume = 1.0

        self.container = ctk.CTkFrame(self, fg_color="black")
        self.container.pack(fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.loaded_ipa_sounds = {}
        self.loaded_word_sounds = {}
        self.load_sounds()

        self.frames = {}
        self.current_frame = None

        self.init_screens()
        self.show_screen("Welcome")
        self.bind("<Key>", self.global_key_handler)

    def load_sounds(self):
        """Loads audio files into isolated dictionaries for appropriate routing."""
        for key, data in DEFAULT_MAP.items():
            # Load IPA sounds
            ipa_path = os.path.join(IPA_SOUNDS_FOLDER, data['ipa_file'])
            if os.path.exists(ipa_path):
                self.loaded_ipa_sounds[key] = pygame.mixer.Sound(ipa_path)
                self.loaded_ipa_sounds[key].set_volume(self.app_volume)
            else:
                print(f"Warning: Missing file - {ipa_path}")

            # Load Word sounds
            word_path = os.path.join(WORDS_SOUNDS_FOLDER, data['word_file'])
            if os.path.exists(word_path):
                self.loaded_word_sounds[key] = pygame.mixer.Sound(word_path)
                self.loaded_word_sounds[key].set_volume(self.app_volume)
            else:
                print(f"Warning: Missing file - {word_path}")

    def speak(self, text):
        def _speak_thread(text_to_say):
            try:
                temp_engine = pyttsx3.init()
                temp_engine.setProperty('rate', 150)
                temp_engine.say(text_to_say)
                temp_engine.runAndWait()
            except Exception as e:
                print(f"TTS Error: {e}")

        threading.Thread(target=_speak_thread, args=(text,), daemon=True).start()

    def update_volume(self, value):
        self.app_volume = float(value)
        for sound in self.loaded_ipa_sounds.values():
            sound.set_volume(self.app_volume)
        for sound in self.loaded_word_sounds.values():
            sound.set_volume(self.app_volume)

    def init_screens(self):
        for ScreenClass in (WelcomeScreen, HomeScreen, IPALearningScreen,
                            WordExampleScreen, SettingsScreen, RemapControlsScreen, SoundSettingsScreen):
            page_name = ScreenClass.__name__.replace("Screen", "")
            frame = ScreenClass(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

    def show_screen(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()
        self.current_frame = page_name

        screen_speech_map = {
            "Home": "Screen changed to Home.",
            "IPALearning": "Screen changed to Learning Sounds.",
            "WordExample": "Screen changed to Word Examples.",
            "Settings": "Screen changed to Settings.",
            "RemapControls": "Screen changed to Customized Controls.",
            "SoundSettings": "Screen changed to Sound Playback Settings."
        }

        speech_text = screen_speech_map.get(page_name, f"Screen changed to {page_name}")
        if page_name == "Welcome":
            speech_text += ". Hello and welcome to your journey of learning IPA sounds and structure."
        self.speak(speech_text)

    def global_key_handler(self, event):
        if self.current_frame in ["IPALearning", "WordExample"]:
            char = event.char.lower()
            if char in current_key_map:
                original_ref = current_key_map[char]
                sound_data = DEFAULT_MAP[original_ref]

                # Dynamic sound routing based on UI context
                if self.current_frame == "IPALearning" and original_ref in self.loaded_ipa_sounds:
                    self.loaded_ipa_sounds[original_ref].play()
                elif self.current_frame == "WordExample" and original_ref in self.loaded_word_sounds:
                    self.loaded_word_sounds[original_ref].play()

                self.frames[self.current_frame].update_display(char, sound_data)


# --- Screen Definitions ---

class WelcomeScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="black")
        center_frame = ctk.CTkFrame(self, fg_color="black")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        label = ctk.CTkLabel(center_frame, text="Welcome to IPA Learning\n\nJourney of Sounds and Structure",
                             font=("Arial", 28, "bold"), text_color="white", justify="center")
        label.pack(pady=30)
        btn = ctk.CTkButton(center_frame, text="ENTER PROGRAM", font=("Arial", 18, "bold"),
                            fg_color=COLOR_ACCENT, hover_color="#555555",
                            command=lambda: controller.show_screen("Home"))
        btn.pack(pady=20)


class HomeScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="black")
        center_frame = ctk.CTkFrame(self, fg_color="black")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        btn1 = ctk.CTkButton(center_frame, text="1. Learning IPA Sounds", height=50, width=300,
                             fg_color=COLOR_ACCENT, font=("Arial", 16),
                             command=lambda: controller.show_screen("IPALearning"))
        btn1.pack(pady=10)
        btn2 = ctk.CTkButton(center_frame, text="2. Word Examples", height=50, width=300,
                             fg_color=COLOR_ACCENT, font=("Arial", 16),
                             command=lambda: controller.show_screen("WordExample"))
        btn2.pack(pady=10)
        btn3 = ctk.CTkButton(center_frame, text="3. Settings", height=50, width=300,
                             fg_color=COLOR_ACCENT, font=("Arial", 16),
                             command=lambda: controller.show_screen("Settings"))
        btn3.pack(pady=10)


class IPALearningScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="black")
        self.controller = controller
        center_frame = ctk.CTkFrame(self, fg_color="black")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        instr = ctk.CTkLabel(center_frame, text="Press a key...", font=("Arial", 14), text_color="#AAAAAA")
        instr.pack(pady=(0, 20))
        self.key_label = ctk.CTkLabel(center_frame, text="Key: --", font=("Arial", 40), text_color="white")
        self.key_label.pack(pady=10)
        self.ipa_label = ctk.CTkLabel(center_frame, text="/--/", font=("Arial", 80, "bold"), text_color="#00FF00")
        self.ipa_label.pack(pady=10)

        back = ctk.CTkButton(self, text="BACK", fg_color="#550000", command=lambda: controller.show_screen("Home"))
        back.pack(side="bottom", pady=30)

    def update_display(self, key_char, data):
        self.key_label.configure(text=f"Key: {key_char.upper()}")
        self.ipa_label.configure(text=f"{data['ipa']}")


class WordExampleScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="black")
        self.controller = controller
        center_frame = ctk.CTkFrame(self, fg_color="black")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        instr = ctk.CTkLabel(center_frame, text="Press a key for example...", font=("Arial", 14), text_color="#AAAAAA")
        instr.pack(pady=(0, 30))
        self.result_label = ctk.CTkLabel(center_frame, text="/--/ ...", font=("Arial", 50, "bold"), text_color="white")
        self.result_label.pack(pady=20)

        back = ctk.CTkButton(self, text="BACK", fg_color="#550000", command=lambda: controller.show_screen("Home"))
        back.pack(side="bottom", pady=30)

    def update_display(self, key_char, data):
        self.result_label.configure(text=f"{data['ipa']}  ->  {data['word'].upper()}")


class SettingsScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="black")
        center_frame = ctk.CTkFrame(self, fg_color="black")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        btn1 = ctk.CTkButton(center_frame, text="Customized Controls (Remap)", height=50, width=300,
                             fg_color=COLOR_ACCENT,
                             command=lambda: controller.show_screen("RemapControls"))
        btn1.pack(pady=20)

        btn2 = ctk.CTkButton(center_frame, text="Sound Playback Settings", height=50, width=300,
                             fg_color=COLOR_ACCENT,
                             command=lambda: controller.show_screen("SoundSettings"))
        btn2.pack(pady=20)

        back = ctk.CTkButton(self, text="BACK", fg_color="#550000", command=lambda: controller.show_screen("Home"))
        back.pack(side="bottom", pady=30)


class SoundSettingsScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="black")
        self.controller = controller

        center_frame = ctk.CTkFrame(self, fg_color="black")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(center_frame, text="Application Volume", font=("Arial", 16, "bold"), text_color="white").pack(
            pady=(0, 5))
        self.vol_slider = ctk.CTkSlider(center_frame, from_=0, to=1, number_of_steps=10, width=400,
                                        command=self.on_volume_change)
        self.vol_slider.set(1.0)
        self.vol_slider.pack(pady=(0, 5))

        vol_ruler = ctk.CTkFrame(center_frame, fg_color="black")
        vol_ruler.pack(pady=(0, 30))
        ctk.CTkLabel(vol_ruler, text="Mute", width=120, anchor="w", text_color="gray").grid(row=0, column=0)
        ctk.CTkLabel(vol_ruler, text="50%", width=120, anchor="center", text_color="gray").grid(row=0, column=1)
        ctk.CTkLabel(vol_ruler, text="100%", width=120, anchor="e", text_color="gray").grid(row=0, column=2)

        back = ctk.CTkButton(self, text="BACK", fg_color="#550000", command=lambda: controller.show_screen("Settings"))
        back.pack(side="bottom", pady=30)

    def on_volume_change(self, value):
        self.controller.update_volume(value)


class RemapControlsScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="black")
        self.controller = controller
        self.entries = {}

        center_frame = ctk.CTkFrame(self, fg_color="black")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        header_frame = ctk.CTkFrame(center_frame, fg_color="transparent")
        header_frame.pack(pady=(0, 5))
        headers = ["Key", "Word", "IPA", "New Key"]
        for i, h in enumerate(headers):
            ctk.CTkLabel(header_frame, text=h, font=("Arial", 12, "bold"), width=100, text_color="white").grid(row=0,
                                                                                                               column=i)

        table_frame = ctk.CTkScrollableFrame(center_frame, width=450, height=300, fg_color="#111111")
        table_frame.pack(pady=5)

        row = 0
        for key, data in DEFAULT_MAP.items():
            ctk.CTkLabel(table_frame, text=key.upper(), width=100, text_color="white").grid(row=row, column=0)
            ctk.CTkLabel(table_frame, text=data['word'], width=100, text_color="white").grid(row=row, column=1)
            ctk.CTkLabel(table_frame, text=data['ipa'], width=100, text_color="white").grid(row=row, column=2)

            entry = ctk.CTkEntry(table_frame, width=80, placeholder_text=key.upper())
            entry.grid(row=row, column=3, padx=10, pady=2)
            self.entries[key] = entry
            row += 1

        save_btn = ctk.CTkButton(center_frame, text="SAVE MAPPING", fg_color="green", command=self.save_mapping)
        save_btn.pack(pady=15)

        back = ctk.CTkButton(self, text="BACK", fg_color="#550000", command=lambda: controller.show_screen("Settings"))
        back.pack(side="bottom", pady=30)

    def save_mapping(self):
        global current_key_map
        new_map = {}
        for original_key, entry_widget in self.entries.items():
            new_input = entry_widget.get().lower().strip()
            if new_input:
                new_map[new_input] = original_key
            else:
                new_map[original_key] = original_key
        current_key_map = new_map
        self.controller.speak("Settings Saved. Keys have been updated.")
        messagebox.showinfo("Saved", "Key mappings updated successfully.")


if __name__ == "__main__":
    app = AccessibleIPAApp()
    app.mainloop()