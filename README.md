# AI Algorithms & Problem Solving

## Overview

**AI Algorithms & Problem Solving** is a Python-based desktop application developed as part of the Artificial Intelligence Laboratory course. It brings together several Artificial Intelligence algorithms and problem-solving techniques in one interactive graphical application.

The application allows users to explore algorithms, provide inputs, run solutions, and visualize the results through an easy-to-use interface.

## Project Overview

The application consists of four main sections:

### 1. Search Algorithms

This section provides an interactive environment for creating and exploring graphs and trees using different search algorithms.

Supported algorithms:
- Breadth-First Search (BFS)
- Depth-First Search (DFS)
- Uniform-Cost Search (UCS)
- Depth-Limited Search (DLS)
- Iterative Deepening Search (IDS)

#### Interface Features

- **Graph and Tree Modes:** Switch between graph and tree structures.
- **Node Creation:** Add nodes with custom names and place them anywhere on the canvas.
- **Node Connections:** Connect nodes to create relationships between them.
- **Node Selection:** Select start and goal nodes for the search process.
- **Node Editing:** Rename, move, and delete nodes.
- **Connection Management:** Disconnect existing connections and manage relationships between nodes.
- **Edge Costs:** Assign, edit, and display connection costs for Uniform-Cost Search (UCS).
- **Search Visualization:** View the search process through automatic animation or step-by-step navigation.
- **Result Display:** View the resulting path or visited order and the total path cost for UCS.
- **Input Validation:** Receive feedback when required inputs are missing or invalid.
- **Reset and Clear Options:** Reset search results or clear the entire graph to start again.

### 2. Eight Puzzle

This section solves the Eight Puzzle problem using the A* Search algorithm with the Manhattan Distance heuristic.

Users can enter an initial puzzle configuration and explore the solution through its displayed steps.

### 3. Tower of Hanoi

This section demonstrates the Tower of Hanoi problem using a recursive solution.

Users can select the number of disks and navigate through the moves required to solve the puzzle.

### 4. Traveling Salesman Problem (TSP)

This section demonstrates the Traveling Salesman Problem using a Brute Force approach.

It calculates distances between cities using Euclidean distance and displays the resulting route using Matplotlib.

The application supports selecting between 3 and 9 cities.

## Application Screenshots

### Main Menu
![Main Menu](screenshots/main-menu.png)

### Search Algorithms
![Search Algorithms](screenshots/search-algorithms.png)

### Eight Puzzle
![Eight Puzzle](screenshots/eight-puzzle.png)

### Tower of Hanoi
![Tower of Hanoi](screenshots/tower-of-hanoi.png)

### Traveling Salesman Problem (TSP)
![TSP](screenshots/tsp.png)

## Technologies Used

- **Python:** Main programming language.
- **CustomTkinter:** Used to build the graphical user interface.
- **Matplotlib:** Used for visualizing routes and results.

## Project Structure

```text
AI-Lab-Project/
│
├── AI_Lab_Project/
│   ├── algorithms/
│   ├── search_algorithms/
│   ├── main.py
│   ├── eight_puzzle_page.py
│   ├── tower_of_hanoi_page.py
│   └── tsp_page.py
│
├── Course_Materials/
│   ├── Codes/
│   └── AI_Labs.pdf
│
├── screenshots/
│   ├── main-menu.png
│   ├── search-algorithms.png
│   ├── eight-puzzle.png
│   ├── tower-of-hanoi.png
│   └── tsp.png
│
└── README.md
```

## Installation and Usage

### Requirements

- Python 3
- CustomTkinter
- Matplotlib

### Install Dependencies

Run the following command to install the required libraries:

```bash
pip install customtkinter matplotlib
```

### Run the Application

Navigate to the application directory:

```bash
cd AI_Lab_Project
```

Then run:

```bash
python main.py
```

## Academic Information

- **Course:** Artificial Intelligence Laboratory
- **Academic Level:** Fourth Year – Semester 7
- **Project Title:** AI Algorithms & Problem Solving
- **Developer:** Belqes Abdullah Saeed Hussein
- **Academic Year:** 2026–2027
- **Submission Date:** December 10, 2026
