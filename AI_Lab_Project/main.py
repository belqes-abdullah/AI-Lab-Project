
import customtkinter as ctk
from search_algorithms.search_page import SearchPage
from eight_puzzle_page import EightPuzzlePage
from tower_of_hanoi_page import TowerOfHanoiPage
from tsp_page import TSPPage
# ==========================================
# Application Configuration
# ==========================================

ctk.set_appearance_mode("light")

APP_NAME = "AI Algorithms & Problem Solving"
AUTHOR = "Belqes Abdullah Saeed Hussein"

COLORS = {
    "background": "#F3F6F8",
    "header": "#193247",
    "card": "#FFFFFF",
    "border": "#DFE6EB",
    "accent": "#168F89",
    "accent_light": "#E7F4F2",
    "title": "#203849",
    "text": "#647584",
    "muted": "#8795A1",
    "white": "#FFFFFF",
}


# ==========================================
# Main Application
# ==========================================

class AILabApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title(APP_NAME)
        self.geometry("1100x720")
        self.minsize(850, 620)

        self.configure(fg_color=COLORS["background"])

        self.create_header()
        self.create_home_page()
        self.create_footer()

    # ======================================
    # Header
    # ======================================

    def create_header(self):

        self.header = ctk.CTkFrame(
            self,
            fg_color=COLORS["header"],
            corner_radius=0,
            height=165
        )

        self.header.pack(fill="x")
        self.header.pack_propagate(False)

        ctk.CTkLabel(
            self.header,
            text="ARTIFICIAL INTELLIGENCE",
            font=("Arial", 11, "bold"),
            text_color="#79CFC5"
        ).pack(pady=(27, 8))

        ctk.CTkLabel(
            self.header,
            text="AI Algorithms & Problem Solving",
            font=("Arial", 29, "bold"),
            text_color=COLORS["white"]
        ).pack(pady=3)

        ctk.CTkLabel(
            self.header,
            text="Artificial Intelligence Laboratory",
            font=("Arial", 14),
            text_color="#C1D0DA"
        ).pack(pady=(5, 0))

    # ======================================
    # Home Page
    # ======================================

    def create_home_page(self):

        self.home_container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.home_container.pack(
            fill="both",
            expand=True,
            padx=65,
            pady=(27, 15)
        )

        self.home_container.grid_columnconfigure((0, 1), weight=1)
        self.home_container.grid_rowconfigure(0, weight=0)
        self.home_container.grid_rowconfigure((1, 2), weight=1)

        ctk.CTkLabel(
            self.home_container,
            text="Laboratory Topics",
            font=("Arial", 21, "bold"),
            text_color=COLORS["title"]
        ).grid(
            row=0,
            column=0,
            columnspan=2,
            pady=(0, 18)
        )

        self.create_card(
            self.home_container,
            1, 0,
            "01",
            "Search Algorithms",
            "BFS  |  DFS  |  UCS  |  IDS  |  DLS",
            self.show_search
        )

        self.create_card(
            self.home_container,
            1, 1,
            "02",
            "Eight Puzzle",
            "A* Search Algorithm",
            self.show_eight_puzzle
        )

        self.create_card(
            self.home_container,
            2, 0,
            "03",
            "Traveling Salesman Problem",
            "TSP",
            self.show_tsp
        )

        self.create_card(
            self.home_container,
            2, 1,
            "04",
            "Tower of Hanoi",
            "",
            self.show_hanoi
        )

    # ======================================
    # Card Design
    # ======================================

    def create_card(
        self,
        parent,
        row,
        column,
        number,
        title,
        description,
        command
    ):

        card = ctk.CTkFrame(
            parent,
            fg_color=COLORS["card"],
            corner_radius=14,
            border_width=1,
            border_color=COLORS["border"]
        )

        card.grid(
            row=row,
            column=column,
            padx=10,
            pady=9,
            sticky="nsew"
        )

        card.grid_columnconfigure(0, weight=1)

        number_label = ctk.CTkLabel(
            card,
            text=number,
            width=43,
            height=43,
            corner_radius=12,
            fg_color=COLORS["accent_light"],
            text_color=COLORS["accent"],
            font=("Arial", 16, "bold")
        )

        number_label.pack(pady=(23, 12))

        title_label = ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 18, "bold"),
            text_color=COLORS["title"],
            wraplength=350
        )

        title_label.pack(padx=10, pady=5)

        description_label = ctk.CTkLabel(
            card,
            text=description,
            font=("Arial", 12),
            text_color=COLORS["muted"]
        )

        description_label.pack(pady=(3, 18))

        # Clickable card
        for widget in (
            card,
            number_label,
            title_label,
            description_label
        ):
            widget.bind(
                "<Button-1>",
                lambda event, action=command: action()
            )

        # Hover effect
        def on_enter(event):
            card.configure(
                border_color=COLORS["accent"]
            )

        def on_leave(event):
            card.configure(
                border_color=COLORS["border"]
            )

        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)

    # ======================================
    # Footer
    # ======================================

    def create_footer(self):

        self.footer = ctk.CTkLabel(
            self,
            text=f"Developed by {AUTHOR}",
            font=("Arial", 11),
            text_color=COLORS["muted"]
        )

        self.footer.pack(pady=(0, 17))

    # ======================================
    # Temporary Pages
    # ======================================

    def show_page(self, title):

        window = ctk.CTkToplevel(self)
        window.title(title)
        window.geometry("750x550")
        window.configure(fg_color=COLORS["background"])

        ctk.CTkLabel(
            window,
            text=title,
            font=("Arial", 26, "bold"),
            text_color=COLORS["title"]
        ).pack(pady=60)

        ctk.CTkLabel(
            window,
            text="This workspace will be developed in the next stage.",
            font=("Arial", 14),
            text_color=COLORS["text"]
        ).pack()

    # ======================================
    # Search Algorithms Page
    # ======================================

    def show_search(self):

        self.header.pack_forget()
        self.home_container.pack_forget()
        self.footer.pack_forget()

        self.search_page = SearchPage(
            self,
            on_back=self.show_home
        )

        self.search_page.pack(fill="both", expand=True)

    # ======================================
    # Return to Home Page
    # ======================================

    def show_home(self):

        if hasattr(self, "search_page"):
            self.search_page.destroy()

        if hasattr(self, "eight_puzzle_page"):
            self.eight_puzzle_page.destroy()

        if hasattr(self, "hanoi_page"):
            self.hanoi_page.destroy()
            del self.hanoi_page

        if hasattr(self, "tsp_page"):
            self.tsp_page.destroy()
            del self.tsp_page

        self.header.pack(fill="x")

        self.home_container.pack(
            fill="both",
            expand=True,
            padx=65,
            pady=(27, 15)
        )

        self.footer.pack(pady=(0, 17))

    # ======================================
    # Other Pages
    # ======================================

    def show_eight_puzzle(self):

        self.header.pack_forget()
        self.home_container.pack_forget()
        self.footer.pack_forget()

        self.eight_puzzle_page = EightPuzzlePage(
            self,
            on_back=self.show_home
        )

        self.eight_puzzle_page.pack(fill="both", expand=True)

    def show_tsp(self):
        self.header.pack_forget()
        self.home_container.pack_forget()
        self.footer.pack_forget()

        self.tsp_page = TSPPage(
            self,
            on_back=self.show_home
        )
        self.tsp_page.pack(fill="both", expand=True)

    def show_hanoi(self):
        self.header.pack_forget()
        self.home_container.pack_forget()
        self.footer.pack_forget()

        self.hanoi_page = TowerOfHanoiPage(
            self,
            on_back=self.show_home
        )

        self.hanoi_page.pack(fill="both", expand=True)


# ==========================================
# Run Application
# ==========================================

if __name__ == "__main__":

    app = AILabApp()
    app.mainloop()
