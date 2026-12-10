
import customtkinter as ctk
import tkinter as tk

from algorithms.graph_search import GraphSearch


# ==========================================
# Colors
# ==========================================

COLORS = {
    "background": "#F3F6F8",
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
# Search Algorithms Page
# ==========================================

class SearchPage(ctk.CTkFrame):

    def __init__(self, parent, on_back):
        super().__init__(parent, fg_color=COLORS["background"])

        self.on_back = on_back

        # Graph data
        self.nodes = {}
        self.edges = []
        self.edge_costs = {}

        # Tree data
        self.parent_nodes = {}
        self.structure_type = "Graph"

        self.selected_node = None
        self.connect_nodes = []

        self.mode = "select"
        self.pending_node_name = None

        self.dragging_node = None
        self.edit_nodes = []

        self.start_node = None
        self.goal_node = None

        # Search results
        self.visited_order = []
        self.current_step = 0
        self.animation_id = None

        # IDS step-by-step state
        self.ids_depth = 0
        self.ids_path = None
        self.ids_show_path_next = False
        self.ids_finished = False

        self.create_interface()

    # ======================================
    # Main Interface
    # ======================================

    def create_interface(self):
        top_bar = ctk.CTkFrame(self, fg_color="transparent")
        top_bar.pack(fill="x", padx=22, pady=(12, 0))

        ctk.CTkButton(
            top_bar,
            text="← Back to Home",
            width=140,
            height=36,
            command=self.on_back
        ).pack(side="left")

        ctk.CTkLabel(
            self,
            text="Search Algorithms",
            font=("Arial", 26, "bold"),
            text_color=COLORS["title"]
        ).pack(pady=(20, 5))

        ctk.CTkLabel(
            self,
            text="Create and explore your own graph",
            font=("Arial", 13),
            text_color=COLORS["text"]
        ).pack(pady=(0, 15))

        self.workspace = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.workspace.pack(
            fill="both",
            expand=True,
            padx=22,
            pady=(0, 20)
        )

        self.workspace.grid_columnconfigure(1, weight=1)
        self.workspace.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_canvas()

    # ======================================
    # Sidebar
    # ======================================

    def create_sidebar(self):

        sidebar = ctk.CTkFrame(
            self.workspace,
            width=270,
            fg_color=COLORS["card"],
            corner_radius=12,
            border_width=1,
            border_color=COLORS["border"]
        )

        sidebar.grid(
            row=0,
            column=0,
            sticky="ns",
            padx=(0, 15)
        )

        sidebar.grid_propagate(False)

        ctk.CTkLabel(
            sidebar,
            text="Graph Controls",
            font=("Arial", 17, "bold"),
            text_color=COLORS["title"]
        ).pack(pady=(15, 10))

        # Status message
        self.status = ctk.CTkLabel(
            sidebar,
            text="Ready",
            font=("Arial", 12),
            text_color=COLORS["accent"],
            width=230,
            height=45,
            wraplength=210,
            justify="center"
        )

        self.status.pack(
            padx=12,
            pady=(0, 8)
        )

        # Control buttons
        buttons = [
            ("Add Node", self.add_node_mode),
            ("Connect Nodes", self.connect_mode),
            ("Set Start", self.set_start),
            ("Set Goal", self.set_goal),
            ("Clear Graph", self.clear_graph)
        ]

        for label, command in buttons:

            ctk.CTkButton(
                sidebar,
                text=label,
                command=command,
                height=35,
                corner_radius=8,
                fg_color=COLORS["accent"],
                hover_color="#11736E",
                font=("Arial", 13, "bold")
            ).pack(
                fill="x",
                padx=18,
                pady=4
            )

        # Instructions
        ctk.CTkLabel(
            sidebar,
            text="Instructions",
            font=("Arial", 14, "bold"),
            text_color=COLORS["title"]
        ).pack(pady=(12, 5))

        ctk.CTkLabel(
            sidebar,
            text=(
                "1. Click Add Node.\n"
                "2. Enter a node name.\n"
                "3. Click on the canvas.\n"
                "4. Connect two nodes.\n"
                "5. Select Start and Goal."
            ),
            font=("Arial", 12),
            text_color=COLORS["text"],
            justify="left",
            wraplength=225
        ).pack(
            padx=15,
            anchor="w"
        )

    # ======================================
    # Drawing Canvas
    # ======================================

    def create_canvas(self):

        drawing_frame = ctk.CTkFrame(
            self.workspace,
            fg_color=COLORS["card"],
            corner_radius=12,
            border_width=1,
            border_color=COLORS["border"]
        )

        drawing_frame.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        drawing_frame.grid_rowconfigure(0, weight=1)
        drawing_frame.grid_columnconfigure(0, weight=1)

        self.canvas = tk.Canvas(
            drawing_frame,
            bg="white",
            highlightthickness=0
        )

        self.canvas.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=5,
            pady=(5, 0)
        )

        self.canvas.bind("<Button-1>", self.canvas_click)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.stop_drag)
        self.canvas.bind("<Button-3>", self.show_context_menu)

        # Search controls
        control_bar = ctk.CTkFrame(
            drawing_frame,
            fg_color="transparent"
        )

        control_bar.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=12,
            pady=12
        )

        # Structure selection
        ctk.CTkLabel(
            control_bar,
            text="Structure:",
            font=("Arial", 12, "bold"),
            text_color=COLORS["title"]
        ).pack(side="left", padx=(0, 5))

        self.structure_menu = ctk.CTkOptionMenu(
            control_bar,
            values=["Graph", "Tree"],
            width=90,
            height=32,
            command=self.change_structure
        )

        self.structure_menu.pack(side="left", padx=4)

        # Algorithm selection
        ctk.CTkLabel(
            control_bar,
            text="Algorithm:",
            font=("Arial", 12, "bold"),
            text_color=COLORS["title"]
        ).pack(side="left", padx=(8, 5))

        self.algorithm_menu = ctk.CTkOptionMenu(
            control_bar,
            values=["BFS", "DFS", "UCS", "DLS", "IDS"],
            width=85,
            height=32,
            fg_color=COLORS["accent"],
            button_color=COLORS["accent"],
            button_hover_color="#11736E"
        )

        self.algorithm_menu.pack(side="left", padx=4)

        ctk.CTkButton(
            control_bar,
            text="Run",
            width=65,
            height=32,
            command=self.run_search
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            control_bar,
            text="Next Step",
            width=85,
            height=32,
            fg_color="#647584",
            hover_color="#4F606D",
            command=self.next_step
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            control_bar,
            text="Reset",
            width=65,
            height=32,
            fg_color="#8795A1",
            hover_color="#687985",
            command=self.reset_search
        ).pack(side="left", padx=3)

        self.result_label = ctk.CTkLabel(
            drawing_frame,
            text="Visited order: —",
            font=("Arial", 12, "bold"),
            text_color=COLORS["title"],
            wraplength=650
        )

        self.result_label.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=15,
            pady=(0, 12)
        )

    # ======================================
    # Change Structure
    # ======================================

    def change_structure(self, value):

        if self.nodes or self.edges:

            self.structure_menu.set(self.structure_type)

            self.status.configure(
                text="Clear the current drawing before changing structure."
            )
            return

        self.structure_type = value

        self.status.configure(
            text=f"{value} mode selected."
        )

    # ======================================
    # Redraw Graph
    # ======================================

    def redraw(self):

        self.canvas.delete("all")

        # Draw edges
        for first, second in self.edges:

            x1, y1 = self.nodes[first]
            x2, y2 = self.nodes[second]

            self.canvas.create_line(
                x1, y1,
                x2, y2,
                fill="#AAB8C2",
                width=2
            )

            # Show edge cost if available
            edge = (first, second)

            if edge in self.edge_costs:

                cost = self.edge_costs[edge]

                mid_x = (x1 + x2) / 2
                mid_y = (y1 + y2) / 2

                self.canvas.create_rectangle(
                    mid_x - 15,
                    mid_y - 12,
                    mid_x + 15,
                    mid_y + 12,
                    fill="#E7F4F2",
                    outline="#168F89",
                    width=1
                )

                self.canvas.create_text(
                    mid_x,
                    mid_y,
                    text=f"{cost:g}",
                    font=("Arial", 10, "bold"),
                    fill="#168F89"
                )

        # Draw nodes
        for node_id, (x, y) in self.nodes.items():

            if node_id == self.start_node:

                fill = "#D8F2E5"
                outline = "#239B68"

            elif node_id == self.goal_node:

                fill = "#FCE4E4"
                outline = "#D65B5B"

            elif node_id in self.visited_order[:self.current_step]:

                fill = "#DCEBFA"
                outline = "#3979B9"

            elif node_id == self.selected_node:

                fill = COLORS["accent_light"]
                outline = COLORS["accent"]

            else:

                fill = "#F3F6F8"
                outline = "#8195A3"

            tag = f"node_{node_id}"

            self.canvas.create_oval(
                x - 25, y - 25,
                x + 25, y + 25,
                fill=fill,
                outline=outline,
                width=2,
                tags=(tag,)
            )

            self.canvas.create_text(
                x, y,
                text=node_id,
                font=("Arial", 12, "bold"),
                fill=COLORS["title"],
                tags=(tag,)
            )

            self.canvas.tag_bind(
                tag,
                "<Button-1>",
                lambda event, n=node_id: self.on_node_click(n)
            )

    # ======================================
    # Add Node
    # ======================================

    def add_node_mode(self):

        dialog = ctk.CTkInputDialog(
            text="Enter the node name:",
            title="Add Node"
        )

        node_name = dialog.get_input()

        if node_name is None:
            return

        node_name = node_name.strip()

        if not node_name:

            self.status.configure(
                text="Node name cannot be empty."
            )
            return

        if node_name in self.nodes:

            self.status.configure(
                text="This node name already exists."
            )
            return

        self.pending_node_name = node_name
        self.mode = "add"

        self.status.configure(
            text=f"Click on the canvas to place node {node_name}."
        )

    def canvas_click(self, event):

        if self.mode != "add":
            return

        node_id = self.pending_node_name

        if not node_id:
            return

        self.stop_animation()
        self.clear_search_result()

        self.nodes[node_id] = (event.x, event.y)

        self.pending_node_name = None
        self.mode = "select"
        self.selected_node = node_id

        self.status.configure(
            text=f"Node {node_id} added successfully."
        )

        self.redraw()

    # ======================================
    # Select Node
    # ======================================
    def on_node_click(self, node_id):

        self.selected_node = node_id

        if self.mode == "connect":

            if node_id not in self.connect_nodes:
                self.connect_nodes.append(node_id)

            if len(self.connect_nodes) == 2:

                first, second = self.connect_nodes

                if first != second:

                    self.stop_animation()
                    self.clear_search_result()

                    if self.structure_type == "Graph":

                        edge = (first, second)

                        if (
                            edge not in self.edges
                            and (second, first) not in self.edges
                        ):

                            self.edges.append(edge)
                            self.status.configure(text="Connection completed.")

                        else:
                            self.status.configure(
                                text="These nodes are already connected."
                            )

                    else:

                        if second in self.parent_nodes:

                            self.status.configure(
                                text=f"{second} already has a parent."
                            )

                        elif self.creates_tree_cycle(first, second):

                            self.status.configure(
                                text="This connection creates a cycle."
                            )

                        else:

                            self.parent_nodes[second] = first
                            self.edges.append((first, second))
                            self.status.configure(
                                text="Parent-child connection completed."
                            )

                else:
                    self.status.configure(
                        text="Cannot connect a node to itself."
                    )

                self.connect_nodes.clear()
                self.mode = "select"

        else:

            self.dragging_node = node_id

            self.status.configure(
                text=f"Selected node: {node_id}"
            )

        self.redraw()
    # ======================================
    # Check Tree Cycle
    # ======================================

    def creates_tree_cycle(self, parent, child):

        current = parent

        while current in self.parent_nodes:

            current = self.parent_nodes[current]

            if current == child:
                return True

        return parent == child

    # ======================================
    # Connect Nodes
    # ======================================

    def connect_mode(self):

        if len(self.nodes) < 2:

            self.status.configure(
                text="Add at least two nodes first."
            )
            return

        self.mode = "connect"
        self.connect_nodes.clear()

        if self.structure_type == "Tree":

            self.status.configure(
                text="Select the parent first, then its child."
            )

        else:

            self.status.configure(
                text="Click the first node, then the second node."
            )

    # ======================================
    # Set Start Node
    # ======================================

    def set_start(self):

        if self.selected_node is None:

            self.status.configure(
                text="Select a node first."
            )
            return

        self.stop_animation()
        self.clear_search_result()

        self.start_node = self.selected_node

        self.status.configure(
            text=f"Start node: {self.start_node}"
        )

        self.redraw()

    # ======================================
    # Set Goal Node
    # ======================================

    def set_goal(self):

        if self.selected_node is None:

            self.status.configure(
                text="Select a node first."
            )
            return

        self.stop_animation()
        self.clear_search_result()

        self.goal_node = self.selected_node

        self.status.configure(
            text=f"Goal node: {self.goal_node}"
        )

        self.redraw()

    # ======================================
    # Build Adjacency List
    # ======================================

    def build_graph(self):

        graph = {
            node: [] for node in self.nodes
        }

        for first, second in self.edges:

            graph[first].append(second)

            if self.structure_type == "Graph":
                graph[second].append(first)

        return graph

    # ======================================
    # Build Weighted Graph for UCS
    # ======================================

    def build_weighted_graph(self):

        graph = {
            node: [] for node in self.nodes
        }

        for first, second in self.edges:

            cost = self.edge_costs[(first, second)]

            graph[first].append((second, cost))

            if self.structure_type == "Graph":
                graph[second].append((first, cost))

        return graph

    # ======================================
    # Ask for Missing Edge Costs
    # ======================================

    def ensure_edge_costs(self):

        for first, second in self.edges:

            edge = (first, second)

            if edge in self.edge_costs:
                continue

            dialog = ctk.CTkInputDialog(
                text=f"Enter cost for {first} → {second}:",
                title="UCS - Edge Cost"
            )

            value = dialog.get_input()

            if value is None:
                self.status.configure(text="UCS cancelled.")
                return False

            try:
                cost = float(value)

                if cost < 0:
                    raise ValueError

            except ValueError:
                self.status.configure(
                    text="Invalid cost. Enter a number ≥ 0."
                )
                return False

            self.edge_costs[edge] = cost

        return True

    # ======================================
    # Run Search Algorithm
    # ======================================
    def run_search(self):

        self.stop_animation()
        self.clear_search_result()

        if not self.nodes:
            self.status.configure(text="Please add nodes first.")
            return

        if self.start_node is None:
            self.status.configure(text="Please select Start.")
            return

        algorithm = self.algorithm_menu.get()

        if algorithm == "UCS":

            if self.goal_node is None:
                self.status.configure(text="Please select Goal for UCS.")
                return

            if not self.ensure_edge_costs():
                return

            graph = self.build_weighted_graph()
            solver = GraphSearch(graph)

            path, total_cost = solver.ucs(
                self.start_node,
                self.goal_node
            )

            if path is None:
                self.visited_order = []
                self.result_label.configure(
                    text="Lowest Cost Path: Not found | Total Cost: —"
                )
                self.status.configure(text="No path found.")
                self.redraw()
                return

            self.visited_order = path

            self.result_label.configure(
                text="Lowest Cost Path: "
                + " → ".join(path)
                + f" | Total Cost: {total_cost:g}"
            )

        else:

            if self.goal_node is None:
                self.status.configure(text="Please select Goal.")
                return

            graph = self.build_graph()
            solver = GraphSearch(graph)

            if algorithm == "BFS":
                self.visited_order = solver.bfs(
                    self.start_node, self.goal_node
                )

            elif algorithm == "DFS":
                self.visited_order = solver.dfs(
                    self.start_node, self.goal_node
                )

            elif algorithm == "DLS":

                dialog = ctk.CTkInputDialog(
                    text="Enter depth limit:",
                    title="Depth-Limited Search"
                )

                value = dialog.get_input()

                if value is None:
                    return

                try:
                    limit = int(value)
                    if limit < 0:
                        raise ValueError
                except ValueError:
                    self.status.configure(
                        text="Enter a valid depth limit (0 or greater)."
                    )
                    return

                path = solver.dls(
                    self.start_node, self.goal_node, limit
                )

                self.visited_order = path if path else []

            elif algorithm == "IDS":

                self.ids_depth = 0
                self.ids_path = None
                self.ids_show_path_next = False
                self.ids_finished = False

                self.visited_order = []
                self.current_step = 0

                self.result_label.configure(
                    text="IDS is ready. Press Next Step."
                )

                self.status.configure(
                    text="Press Next Step to start Iterative Deepening Search."
                )

                return

            if self.visited_order:
                self.result_label.configure(
                    text=f"{algorithm} Path: "
                    + " → ".join(self.visited_order)
                )
            else:
                self.result_label.configure(
                    text=f"{algorithm}: Path not found."
                )
                self.status.configure(text="No path found.")
                self.redraw()
                return
        self.current_step = 0

        self.status.configure(text="Running automatically...")

        self.play_animation()
    # ======================================
    # Automatic Animation
    # ======================================

    def play_animation(self):

        if self.current_step >= len(self.visited_order):

            self.animation_id = None
            self.status.configure(text="Search completed.")
            return

        self.current_step += 1
        self.redraw()

        self.animation_id = self.after(
            650,
            self.play_animation
        )

    # ======================================
    # Next Step
    # ======================================
    def next_step(self):

        self.stop_animation()

        # Calculate the search if it has not been run yet
        if not self.visited_order:

            if not self.nodes:
                self.status.configure(text="Please add nodes first.")
                return

            if self.start_node is None:
                self.status.configure(text="Please select Start.")
                return

            algorithm = self.algorithm_menu.get()

            if algorithm == "IDS":

                if self.ids_finished:
                    return

                if self.goal_node is None:
                    self.status.configure(text="Please select Goal.")
                    return

                graph = self.build_graph()
                solver = GraphSearch(graph)

                # If the solution was already found, do not repeat IDS
                if self.ids_show_path_next:
                    self.visited_order = self.ids_path
                    self.current_step = len(self.visited_order)

                    self.result_label.configure(
                        text="IDS Path: "
                        + " → ".join(self.ids_path)
                    )

                    self.redraw()
                    self.status.configure(text="Search completed.")
                    self.ids_show_path_next = False
                    return

                # Search at the current depth
                self.result_label.configure(
                    text=f"Searching at depth: {self.ids_depth}"
                )

                path = solver.dls(
                    self.start_node,
                    self.goal_node,
                    self.ids_depth
                )

                if path is not None:
                    self.ids_path = path
                    self.ids_show_path_next = True

                    self.result_label.configure(
                        text="Searching at depth: "
                        + str(self.ids_depth)
                        + " | Solution found!"
                    )

                    self.status.configure(
                        text="Press Next Step to display the path."
                    )

                else:
                    self.ids_depth += 1

                    if self.ids_depth >= len(self.nodes):
                        self.result_label.configure(
                            text="IDS: Path not found."
                        )
                        self.status.configure(
                            text="Search completed. No path found."
                        )
                        self.ids_finished = True
                    else:
                        self.status.configure(
                            text="Press Next Step to continue."
                        )

                return

            if algorithm == "UCS":

                if self.goal_node is None:
                    self.status.configure(
                        text="Please select Goal for UCS."
                    )
                    return

                if not self.ensure_edge_costs():
                    return

                graph = self.build_weighted_graph()
                solver = GraphSearch(graph)

                path, total_cost = solver.ucs(
                    self.start_node,
                    self.goal_node
                )

                if path is None:
                    self.result_label.configure(
                        text="Lowest Cost Path: Not found | Total Cost: —"
                    )
                    self.status.configure(text="No path found.")
                    return

                self.visited_order = path

                self.result_label.configure(
                    text="Lowest Cost Path: "
                    + " → ".join(path)
                    + f" | Total Cost: {total_cost:g}"
                )
            else:

                if self.goal_node is None:
                    self.status.configure(text="Please select Goal.")
                    return

                graph = self.build_graph()
                solver = GraphSearch(graph)

                if algorithm == "BFS":
                    self.visited_order = solver.bfs(
                        self.start_node, self.goal_node
                    )

                elif algorithm == "DFS":
                    self.visited_order = solver.dfs(
                        self.start_node, self.goal_node
                    )

                elif algorithm == "DLS":

                    dialog = ctk.CTkInputDialog(
                        text="Enter depth limit:",
                        title="Depth-Limited Search"
                    )

                    value = dialog.get_input()

                    if value is None:
                        return

                    try:
                        limit = int(value)
                        if limit < 0:
                            raise ValueError
                    except ValueError:
                        self.status.configure(
                            text="Enter a valid depth limit."
                        )
                        return

                    path = solver.dls(
                        self.start_node, self.goal_node, limit
                    )

                    self.visited_order = path if path else []

                elif algorithm == "IDS":

                    path = solver.ids(
                        self.start_node, self.goal_node
                    )

                    self.visited_order = path if path else []

                if self.visited_order:
                    self.result_label.configure(
                        text=f"{algorithm} Path: "
                        + " → ".join(self.visited_order)
                    )
                else:
                    self.result_label.configure(
                        text=f"{algorithm}: Path not found."
                    )
                    self.status.configure(text="No path found.")
                    return
            self.current_step = 0

        # Show one step
        if self.current_step < len(self.visited_order):

            self.current_step += 1
            self.redraw()

            current_node = self.visited_order[self.current_step - 1]

            self.status.configure(
                text=f"Step {self.current_step}: Visited {current_node}"
            )

        if self.current_step == len(self.visited_order):

            self.status.configure(
                text="Search completed."
            )
    # ======================================
    # Stop Animation
    # ======================================

    def stop_animation(self):

        if self.animation_id is not None:

            self.after_cancel(self.animation_id)
            self.animation_id = None

    # ======================================
    # Clear Search Result
    # ======================================

    def clear_search_result(self):

        self.visited_order = []
        self.current_step = 0
        self.ids_depth = 0
        self.ids_path = None
        self.ids_show_path_next = False
        self.ids_finished = False

        if hasattr(self, "result_label"):
            self.result_label.configure(
                text="Visited order: —"
            )

        if hasattr(self, "canvas"):
            self.redraw()

    # ======================================
    # Reset Search
    # ======================================

    def reset_search(self):

        self.stop_animation()
        self.clear_search_result()

        self.status.configure(
            text="Search result reset."
        )

    # ======================================
    # Clear Graph
    # ======================================

    def clear_graph(self):

        self.stop_animation()

        self.nodes.clear()
        self.edges.clear()
        self.edge_costs.clear()
        self.parent_nodes.clear()
        self.connect_nodes.clear()

        self.selected_node = None
        self.dragging_node = None
        self.start_node = None
        self.goal_node = None

        self.pending_node_name = None
        self.mode = "select"

        self.clear_search_result()

        self.status.configure(
            text="Graph cleared successfully."
        )

        self.redraw()

    # ======================================
    # Move Nodes
    # ======================================

    def on_drag(self, event):

        if self.dragging_node is None:
            return

        if self.mode != "select":
            return

        self.stop_animation()
        self.clear_search_result()

        self.nodes[self.dragging_node] = (event.x, event.y)

        self.redraw()

    def stop_drag(self, event):

        self.dragging_node = None

    # ======================================
    # Right Click Context Menu
    # ======================================
    def show_context_menu(self, event):

        selected_node = None

        for node_id, (x, y) in self.nodes.items():

            distance = (
                (event.x - x) ** 2 +
                (event.y - y) ** 2
            ) ** 0.5

            if distance <= 25:
                selected_node = node_id
                break

        if selected_node is None:
            return

        self.selected_node = selected_node

        menu = tk.Menu(self, tearoff=0)

        menu.add_command(
            label="Rename Node",
            command=lambda: self.rename_node(selected_node)
        )

        menu.add_command(
            label="Set as Start",
            command=lambda: self.set_node_as_start(selected_node)
        )

        menu.add_command(
            label="Set as Goal",
            command=lambda: self.set_node_as_goal(selected_node)
        )

        connections = []

        for first, second in self.edges:

            if first == selected_node:
                connections.append((second, (first, second)))

            elif second == selected_node:
                connections.append((first, (first, second)))

        if connections:

            menu.add_separator()

            connections_menu = tk.Menu(menu, tearoff=0)

            for neighbor, edge in connections:

                connection_menu = tk.Menu(
                    connections_menu,
                    tearoff=0
                )

                connection_menu.add_command(
                    label=f"Disconnect from {neighbor}",
                    command=lambda e=edge: self.disconnect_connection(e)
                )

                if self.algorithm_menu.get() == "UCS":

                    connection_menu.add_command(
                        label=f"Change Cost with {neighbor}",
                        command=lambda e=edge: self.edit_edge_cost(e)
                    )

                connections_menu.add_cascade(
                    label=f"Connection with {neighbor}",
                    menu=connection_menu
                )

            menu.add_cascade(
                label="Manage Connections",
                menu=connections_menu
            )

        menu.add_separator()

        menu.add_command(
            label="Delete Node",
            command=lambda: self.delete_node(selected_node)
        )

        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def edit_edge_cost(self, edge):

        dialog = ctk.CTkInputDialog(
            text=f"Enter the new cost for {edge[0]} - {edge[1]}:",
            title="Change Connection Cost"
        )

        new_cost = dialog.get_input()

        if new_cost is None:
            return

        try:
            new_cost = float(new_cost)

            if new_cost < 0:
                raise ValueError

        except ValueError:
            self.status.configure(
                text="Please enter a valid non-negative number."
            )
            return

        self.stop_animation()
        self.clear_search_result()

        self.edge_costs[edge] = new_cost

        self.status.configure(
            text=f"Connection cost updated to {new_cost}."
        )

        self.redraw()

    def disconnect_connection(self, edge):

        self.stop_animation()
        self.clear_search_result()

        first, second = edge

        if edge in self.edges:
            self.edges.remove(edge)

        self.edge_costs.pop(edge, None)

        if self.structure_type == "Tree":

            if self.parent_nodes.get(second) == first:
                self.parent_nodes.pop(second, None)

            elif self.parent_nodes.get(first) == second:
                self.parent_nodes.pop(first, None)

        self.status.configure(
            text=f"Connection between {first} and {second} removed."
        )

        self.redraw()
    # ======================================
    # Rename Node
    # ======================================

    def rename_node(self, old_name):

        dialog = ctk.CTkInputDialog(
            text="Enter the new node name:",
            title="Rename Node"
        )

        new_name = dialog.get_input()

        if new_name is None:
            return

        new_name = new_name.strip()

        if not new_name:
            self.status.configure(text="Node name cannot be empty.")
            return

        if new_name in self.nodes:
            self.status.configure(text="This node name already exists.")
            return

        self.stop_animation()
        self.clear_search_result()

        self.nodes[new_name] = self.nodes.pop(old_name)

        self.edges = [
            (
                new_name if first == old_name else first,
                new_name if second == old_name else second
            )
            for first, second in self.edges
        ]

        new_costs = {}

        for (first, second), cost in self.edge_costs.items():

            first = new_name if first == old_name else first
            second = new_name if second == old_name else second

            new_costs[(first, second)] = cost

        self.edge_costs = new_costs

        if old_name in self.parent_nodes:
            self.parent_nodes[new_name] = self.parent_nodes.pop(old_name)

        for child, parent in list(self.parent_nodes.items()):
            if parent == old_name:
                self.parent_nodes[child] = new_name

        if self.start_node == old_name:
            self.start_node = new_name

        if self.goal_node == old_name:
            self.goal_node = new_name

        self.selected_node = new_name

        self.status.configure(text=f"Node renamed to {new_name}.")
        self.redraw()

    def set_node_as_start(self, node_id):

        self.stop_animation()
        self.clear_search_result()

        self.start_node = node_id
        self.selected_node = node_id

        self.status.configure(text=f"Start node: {node_id}")
        self.redraw()

    def set_node_as_goal(self, node_id):

        self.stop_animation()
        self.clear_search_result()

        self.goal_node = node_id
        self.selected_node = node_id

        self.status.configure(text=f"Goal node: {node_id}")
        self.redraw()

    # ======================================
    # Delete Node
    # ======================================

    def delete_node(self, node_id):

        self.stop_animation()
        self.clear_search_result()

        self.nodes.pop(node_id, None)

        self.edges = [
            (first, second)
            for first, second in self.edges
            if first != node_id and second != node_id
        ]

        self.edge_costs = {
            edge: cost
            for edge, cost in self.edge_costs.items()
            if node_id not in edge
        }

        self.parent_nodes.pop(node_id, None)

        self.parent_nodes = {
            child: parent
            for child, parent in self.parent_nodes.items()
            if child != node_id and parent != node_id
        }

        if self.start_node == node_id:
            self.start_node = None

        if self.goal_node == node_id:
            self.goal_node = None

        if self.selected_node == node_id:
            self.selected_node = None

        self.status.configure(text=f"Node {node_id} deleted.")
        self.redraw()
