
import customtkinter as ctk
from tkinter import messagebox

from algorithms.eight_puzzle import a_star_solver, GOAL_STATE


class EightPuzzlePage(ctk.CTkFrame):

    def __init__(self, parent, on_back):
        super().__init__(parent, fg_color="transparent")

        self.on_back = on_back
        self.solution = []
        self.current_step = 0
        self.entries = []
        self.solution_cells = []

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
            text="Eight Puzzle – A* Search",
            font=ctk.CTkFont(size=25, weight="bold")
        ).pack(side="left", padx=20)

        ctk.CTkLabel(
            self,
            text="Enter numbers from 0 to 8. Zero represents the empty space.",
            font=ctk.CTkFont(size=14)
        ).pack(pady=10)

        # Three boards in one horizontal row
        boards = ctk.CTkFrame(self, fg_color="transparent")
        boards.pack(pady=10)

        # Initial State
        input_frame = ctk.CTkFrame(boards)
        input_frame.pack(side="left", padx=12)

        ctk.CTkLabel(
            input_frame,
            text="Initial State",
            font=ctk.CTkFont(size=18, weight="bold")
        ).pack(pady=10)

        input_grid = ctk.CTkFrame(input_frame, fg_color="transparent")
        input_grid.pack(padx=10, pady=10)

        for r in range(3):
            row = []
            for c in range(3):
                entry = ctk.CTkEntry(
                    input_grid,
                    width=55,
                    height=55,
                    justify="center",
                    font=ctk.CTkFont(size=22, weight="bold")
                )
                entry.grid(row=r, column=c, padx=4, pady=4)
                row.append(entry)
            self.entries.append(row)

        ctk.CTkButton(
            input_frame,
            text="Clear",
            fg_color="gray",
            command=self.clear_input
        ).pack(pady=10)

        # Goal State
        goal_frame = ctk.CTkFrame(boards)
        goal_frame.pack(side="left", padx=12)

        ctk.CTkLabel(
            goal_frame,
            text="Goal State",
            font=ctk.CTkFont(size=18, weight="bold")
        ).pack(pady=10)

        goal_grid = ctk.CTkFrame(goal_frame, fg_color="transparent")
        goal_grid.pack(padx=10, pady=10)

        for r in range(3):
            for c in range(3):
                value = GOAL_STATE[r][c]
                ctk.CTkLabel(
                    goal_grid,
                    text="" if value == 0 else str(value),
                    width=55,
                    height=55,
                    corner_radius=8,
                    fg_color="#245B70",
                    font=ctk.CTkFont(size=22, weight="bold")
                ).grid(row=r, column=c, padx=4, pady=4)

        # Solution
        self.result_frame = ctk.CTkFrame(boards)
        self.result_frame.pack(side="left", padx=12)

        ctk.CTkLabel(
            self.result_frame,
            text="Solution",
            font=ctk.CTkFont(size=18, weight="bold")
        ).pack(pady=10)

        self.step_label = ctk.CTkLabel(
            self.result_frame,
            text="Enter the initial state and press Solve."
        )
        self.step_label.pack(pady=5)

        self.solution_grid = ctk.CTkFrame(
            self.result_frame,
            fg_color="transparent"
        )
        self.solution_grid.pack(padx=10, pady=10)

        for r in range(3):
            row = []
            for c in range(3):
                cell = ctk.CTkLabel(
                    self.solution_grid,
                    text="",
                    width=55,
                    height=55,
                    corner_radius=8,
                    fg_color="#245B70",
                    font=ctk.CTkFont(size=22, weight="bold")
                )
                cell.grid(row=r, column=c, padx=4, pady=4)
                row.append(cell)
            self.solution_cells.append(row)

        self.moves_label = ctk.CTkLabel(
            self.result_frame,
            text="Total moves: -"
        )
        self.moves_label.pack(pady=5)

        # Solve button
        ctk.CTkButton(
            self,
            text="Solve using A*",
            height=40,
            font=ctk.CTkFont(size=16, weight="bold"),
            command=self.solve_puzzle
        ).pack(pady=15)

        # Navigation buttons
        navigation = ctk.CTkFrame(self, fg_color="transparent")
        navigation.pack(pady=10)

        self.previous_button = ctk.CTkButton(
            navigation,
            text="Previous",
            width=100,
            command=self.previous_step,
            state="disabled"
        )
        self.previous_button.pack(side="left", padx=8)

        self.next_button = ctk.CTkButton(
            navigation,
            text="Next",
            width=100,
            command=self.next_step,
            state="disabled"
        )
        self.next_button.pack(side="left", padx=8)

    def clear_input(self):
        for row in self.entries:
            for entry in row:
                entry.delete(0, "end")

        self.clear_solution()

    def get_initial_board(self):
        try:
            values = []

            for row in self.entries:
                for entry in row:
                    values.append(int(entry.get().strip()))

            if sorted(values) != list(range(9)):
                raise ValueError

            return tuple(
                tuple(values[i:i + 3])
                for i in range(0, 9, 3)
            )

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Enter numbers 0 to 8 exactly once."
            )
            return None

    def solve_puzzle(self):
        initial_board = self.get_initial_board()

        if initial_board is None:
            return

        self.clear_solution()

        self.step_label.configure(text="Solving...")
        self.update_idletasks()

        self.solution = a_star_solver(initial_board)

        if not self.solution:
            messagebox.showinfo("Result", "No solution found.")
            return

        self.current_step = 0

        self.moves_label.configure(
            text=f"Total moves: {len(self.solution) - 1}"
        )

        self.show_step()

    def show_step(self):
        board = self.solution[self.current_step]

        self.step_label.configure(
            text=f"Step {self.current_step} / {len(self.solution) - 1}"
        )

        for r in range(3):
            for c in range(3):
                value = board[r][c]

                self.solution_cells[r][c].configure(
                    text="" if value == 0 else str(value)
                )

        self.previous_button.configure(
            state="normal" if self.current_step > 0 else "disabled"
        )

        self.next_button.configure(
            state="normal"
            if self.current_step < len(self.solution) - 1
            else "disabled"
        )

    def next_step(self):
        if self.current_step < len(self.solution) - 1:
            self.current_step += 1
            self.show_step()

    def previous_step(self):
        if self.current_step > 0:
            self.current_step -= 1
            self.show_step()

    def clear_solution(self):
        self.solution = []
        self.current_step = 0

        self.step_label.configure(
            text="Enter the initial state and press Solve."
        )

        self.moves_label.configure(text="Total moves: -")

        for row in self.solution_cells:
            for cell in row:
                cell.configure(text="")

        self.previous_button.configure(state="disabled")
        self.next_button.configure(state="disabled")
