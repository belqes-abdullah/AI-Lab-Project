
import customtkinter as ctk
from tkinter import messagebox

from algorithms.tower_of_hanoi import tower_of_hanoi


class TowerOfHanoiPage(ctk.CTkFrame):

    def __init__(self, parent, on_back):
        super().__init__(parent, fg_color="transparent")

        self.on_back = on_back
        self.moves = []
        self.current_step = 0
        self.disks = 3

        self.towers = {
            "A": [],
            "B": [],
            "C": []
        }

        self.create_interface()

    def create_interface(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=25, pady=20)

        ctk.CTkButton(
            header,
            text="← Back",
            width=90,
            command=self.on_back
        ).pack(side="left")

        ctk.CTkLabel(
            header,
            text="Tower of Hanoi",
            font=ctk.CTkFont(size=25, weight="bold")
        ).pack(side="left", padx=20)

        controls = ctk.CTkFrame(self, fg_color="transparent")
        controls.pack(pady=10)

        ctk.CTkLabel(
            controls,
            text="Number of Disks:",
            font=ctk.CTkFont(size=15, weight="bold")
        ).pack(side="left", padx=10)

        self.disk_option = ctk.CTkEntry(
            controls,
            width=100,
            placeholder_text="Enter number"
        )
        self.disk_option.insert(0, "3")
        self.disk_option.pack(side="left", padx=10)

        ctk.CTkButton(
            controls,
            text="Start",
            command=self.start_solution
        ).pack(side="left", padx=10)

        self.step_label = ctk.CTkLabel(
            self,
            text="Enter the number of disks and press Start.",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.step_label.pack(pady=10)

        self.canvas = ctk.CTkCanvas(
            self,
            width=750,
            height=330,
            bg="#F3F6F8",
            highlightthickness=0
        )
        self.canvas.pack(pady=10)

        navigation = ctk.CTkFrame(self, fg_color="transparent")
        navigation.pack(pady=15)

        self.previous_button = ctk.CTkButton(
            navigation,
            text="Previous",
            width=110,
            command=self.previous_step,
            state="disabled"
        )
        self.previous_button.pack(side="left", padx=10)

        self.next_button = ctk.CTkButton(
            navigation,
            text="Next",
            width=110,
            command=self.next_step,
            state="disabled"
        )
        self.next_button.pack(side="left", padx=10)

        self.draw_towers()

    def start_solution(self):
        try:
            self.disks = int(self.disk_option.get())

            if self.disks < 1 or self.disks > 10:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a whole number between 1 and 10."
            )
            return

        self.moves = tower_of_hanoi(
            self.disks, "A", "B", "C"
        )

        self.current_step = 0

        self.towers = {
            "A": list(range(self.disks, 0, -1)),
            "B": [],
            "C": []
        }

        self.show_step()

    def show_step(self):
        self.towers = {
            "A": list(range(self.disks, 0, -1)),
            "B": [],
            "C": []
        }

        for i in range(self.current_step):
            source, destination = self.moves[i]
            disk = self.towers[source].pop()
            self.towers[destination].append(disk)

        if self.current_step == 0:
            step_text = "Initial State"
        elif self.current_step == len(self.moves):
            step_text = "Goal State - Completed!"
        else:
            step_text = f"Step {self.current_step} / {len(self.moves)}"

        self.step_label.configure(text=step_text)

        self.draw_towers()

        self.previous_button.configure(
            state="normal" if self.current_step > 0 else "disabled"
        )

        self.next_button.configure(
            state="normal"
            if self.current_step < len(self.moves)
            else "disabled"
        )

    def next_step(self):
        if self.current_step < len(self.moves):
            self.current_step += 1
            self.show_step()

    def previous_step(self):
        if self.current_step > 0:
            self.current_step -= 1
            self.show_step()

    def draw_towers(self):
        self.canvas.delete("all")

        base_y = 285
        tower_x = {
            "A": 150,
            "B": 375,
            "C": 600
        }

        self.canvas.create_line(
            45, base_y, 705, base_y,
            fill="#193247",
            width=5
        )

        disk_gap = min(27, 190 / self.disks)

        for name, x in tower_x.items():

            self.canvas.create_line(
                x, 65, x, base_y,
                fill="#8795A1",
                width=7
            )

            self.canvas.create_text(
                x, 310,
                text=f"Tower {name}",
                fill="#203849",
                font=("Arial", 14, "bold")
            )

            for level, disk in enumerate(self.towers[name]):

                disk_width = 35 + disk * (75 / self.disks)

                y = base_y - 15 - level * disk_gap

                self.canvas.create_rectangle(
                    x - disk_width,
                    y - 10,
                    x + disk_width,
                    y + 10,
                    fill="#168F89",
                    outline="#116D69",
                    width=2
                )

                self.canvas.create_text(
                    x, y,
                    text=str(disk),
                    fill="white",
                    font=("Arial", 11, "bold")
                )
