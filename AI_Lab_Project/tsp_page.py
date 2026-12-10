
import customtkinter as ctk
from tkinter import messagebox

from algorithms.tsp import tsp_brute_force, plot_tsp_route


class TSPPage(ctk.CTkFrame):

    def __init__(self, parent, on_back):
        super().__init__(parent, fg_color="transparent")

        self.on_back = on_back
        self.coordinate_entries = []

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
            text="Traveling Salesman Problem",
            font=ctk.CTkFont(size=25, weight="bold")
        ).pack(side="left", padx=20)

        controls = ctk.CTkFrame(self, fg_color="transparent")
        controls.pack(pady=10)

        ctk.CTkLabel(
            controls,
            text="Number of Cities:",
            font=ctk.CTkFont(size=15, weight="bold")
        ).pack(side="left", padx=10)

        self.city_count_entry = ctk.CTkEntry(
            controls,
            width=100,
            placeholder_text="Enter number"
        )
        self.city_count_entry.insert(0, "5")
        self.city_count_entry.pack(side="left", padx=10)

        ctk.CTkButton(
            controls,
            text="Generate",
            command=self.generate_inputs
        ).pack(side="left", padx=10)

        self.inputs_frame = ctk.CTkScrollableFrame(
            self,
            width=500,
            height=230,
            label_text="City Coordinates"
        )
        self.inputs_frame.pack(pady=10)

        self.solve_button = ctk.CTkButton(
            self,
            text="Solve",
            width=150,
            command=self.solve_tsp,
            state="disabled"
        )
        self.solve_button.pack(pady=10)

        self.result_label = ctk.CTkLabel(
            self,
            text="Enter the number of cities and press Generate.",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        self.result_label.pack(pady=10)

    def generate_inputs(self):
        try:
            count = int(self.city_count_entry.get())

            if count < 3 or count > 9:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a whole number between 3 and 9."
            )
            return

        for widget in self.inputs_frame.winfo_children():
            widget.destroy()

        self.coordinate_entries = []

        for city in range(count):
            row = ctk.CTkFrame(
                self.inputs_frame,
                fg_color="transparent"
            )
            row.pack(fill="x", pady=5, padx=10)

            ctk.CTkLabel(
                row,
                text=f"City {city}:",
                width=80
            ).pack(side="left", padx=5)

            x_entry = ctk.CTkEntry(
                row,
                width=110,
                placeholder_text="X"
            )
            x_entry.pack(side="left", padx=5)

            y_entry = ctk.CTkEntry(
                row,
                width=110,
                placeholder_text="Y"
            )
            y_entry.pack(side="left", padx=5)

            self.coordinate_entries.append((x_entry, y_entry))

        self.solve_button.configure(state="normal")

        self.result_label.configure(
            text=f"Enter X and Y coordinates for {count} cities."
        )

    def solve_tsp(self):
        coords = {}

        try:
            for city, (x_entry, y_entry) in enumerate(
                self.coordinate_entries
            ):
                x = float(x_entry.get())
                y = float(y_entry.get())

                coords[city] = (x, y)

        except ValueError:
            messagebox.showerror(
                "Invalid Coordinates",
                "Please enter valid numbers for all X and Y coordinates."
            )
            return

        route, distance = tsp_brute_force(coords)

        route_text = " → ".join(map(str, route))
        route_text += f" → {route[0]}"

        self.result_label.configure(
            text=(
                f"Optimal Route: {route_text}\n"
                f"Total Distance: {distance:.2f}"
            )
        )

        plot_tsp_route(
            route,
            coords,
            title="Brute Force TSP Solution",
            total_dist=distance
        )
