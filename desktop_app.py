import customtkinter as ctk
from PIL import Image
import webbrowser

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Face Academic System")
        self.geometry("1000x600")
        self.resizable(False, False)

        # ---------------- COLORS ----------------
        self.wine = "#5a0b1c"
        self.wine_dark = "#2b0a12"
        self.wine_light = "#7a1026"

        self.configure(fg_color=self.wine_dark)

        # ---------------- SIDEBAR ----------------
        self.sidebar = ctk.CTkFrame(
            self,
            width=240,
            fg_color=self.wine
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # ---------------- LOGO ----------------
        logo_image = ctk.CTkImage(
            light_image=Image.open("VXN TRANS.png"),
            dark_image=Image.open("VXN TRANS.png"),
            size=(140, 140)
        )

        self.logo = ctk.CTkLabel(
            self.sidebar,
            image=logo_image,
            text=""
        )
        self.logo.pack(pady=(25, 10))

        # ---------------- SCHOOL NAME ----------------
        ctk.CTkLabel(
            self.sidebar,
            text="WEST AFRICAN UNION UNIVERSITY",
            font=("Arial", 14, "bold"),
            text_color="white",
            wraplength=200,
            justify="center"
        ).pack(pady=(0, 20))

        # ---------------- MENU ----------------
        ctk.CTkLabel(
            self.sidebar,
            text="MENU",
            font=("Arial", 16, "bold"),
            text_color="white"
        ).pack(pady=(0, 15))

        # ---------------- BUTTON STYLE ----------------
        btn_style = {
            "fg_color": self.wine_light,
            "hover_color": "#3b0a14",
            "text_color": "white",
            "corner_radius": 8,
            "width": 190,
            "height": 40,
            "font": ("Arial", 13, "bold")
        }

        # ---------------- BUTTONS ----------------
        ctk.CTkButton(
            self.sidebar,
            text="Admin Login",
            command=lambda: self.open_link("http://127.0.0.1:8000/admin/"),
            **btn_style
        ).pack(pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="Student Login",
            command=lambda: self.open_link("http://127.0.0.1:8000/login/"),
            **btn_style
        ).pack(pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="Register Student",
            command=lambda: self.open_link("http://127.0.0.1:8000/register/"),
            **btn_style
        ).pack(pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="Verify Face",
            command=lambda: self.open_link("http://127.0.0.1:8000/verify/"),
            **btn_style
        ).pack(pady=8)

        # ---------------- MAIN AREA ----------------
        self.main = ctk.CTkFrame(
            self,
            fg_color=self.wine_dark
        )
        self.main.pack(side="right", expand=True, fill="both")

        ctk.CTkLabel(
            self.main,
            text="FACE ACADEMIC SYSTEM",
            font=("Arial", 28, "bold"),
            text_color="white"
        ).pack(pady=(180, 10))

        ctk.CTkLabel(
            self.main,
            text="Click any menu button to access the system",
            font=("Arial", 15),
            text_color="lightgray"
        ).pack()

        # ---------------- FOOTER ----------------
        ctk.CTkLabel(
            self.sidebar,
            text="Face Recognition System",
            font=("Arial", 10),
            text_color="lightgray"
        ).pack(side="bottom", pady=15)

    # ---------------- OPEN LINKS ----------------
    def open_link(self, url):
        webbrowser.open(url)


if __name__ == "__main__":
    app = App()
    app.mainloop()