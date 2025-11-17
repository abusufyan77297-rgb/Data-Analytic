import tkinter as tk
from tkinter import messagebox
import time
import threading
from collections import deque

# --- Grid Configuration ---
ROWS, COLS = 5, 5
CELL_SIZE = 80
OBSTACLES = {(1, 1), (2, 3), (3, 1), (3, 3)}  # blocked cells

# Directions for 4-way movement (up, down, left, right)
DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

# --- BFS Pathfinding ---
def bfs_search(start, goal, update_ui, show_final):
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        (r, c), path = queue.popleft()
        update_ui((r, c), "visited")
        time.sleep(0.3)

        if (r, c) == goal:
            show_final(path)
            return

        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in OBSTACLES and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append(((nr, nc), path + [(nr, nc)]))

    show_final(None)

# --- UI Setup ---
class GridBFSApp:
    def _init_(self, root):
        self.root = root
        self.root.title("🧭 Grid Navigation Agent (BFS)")
        self.root.geometry("600x550")
        self.root.config(bg="#f8fafc")

        tk.Label(root, text="Grid Navigation Agent (BFS)", font=("Helvetica", 18, "bold"), bg="#f8fafc").pack(pady=10)

        # Canvas
        self.canvas = tk.Canvas(root, width=COLS * CELL_SIZE, height=ROWS * CELL_SIZE, bg="white", highlightthickness=1, highlightbackground="#ccc")
        self.canvas.pack(pady=10)

        # Start and Goal
        self.start = (0, 1)
        self.goal = (4, 4)

        # Draw initial grid
        self.cells = {}
        self.draw_grid()

        # Start button
        tk.Button(root, text="Start Simulation", command=self.start_simulation,
                  bg="#2563eb", fg="white", font=("Helvetica", 11, "bold"), padx=10, pady=5).pack(pady=10)

    def draw_grid(self):
        for r in range(ROWS):
            for c in range(COLS):
                x1, y1 = c * CELL_SIZE, r * CELL_SIZE
                x2, y2 = x1 + CELL_SIZE, y1 + CELL_SIZE

                color = "#ffffff"
                if (r, c) in OBSTACLES:
                    color = "#333333"  # obstacle
                elif (r, c) == self.start:
                    color = "deepskyblue"
                elif (r, c) == self.goal:
                    color = "limegreen"

                rect = self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="#999")
                self.cells[(r, c)] = rect

    def update_cell(self, cell, state):
        if cell in [self.start, self.goal]:
            return
        color = {"visited": "#93c5fd", "path": "#facc15"}[state]
        self.canvas.itemconfig(self.cells[cell], fill=color)
        self.canvas.update()

    def start_simulation(self):
        for cell in self.cells:
            if cell not in OBSTACLES and cell not in [self.start, self.goal]:
                self.canvas.itemconfig(self.cells[cell], fill="white")

        def run_bfs():
            bfs_search(self.start, self.goal, self.update_cell, self.show_final_path)

        threading.Thread(target=run_bfs).start()

    def show_final_path(self, path):
        if not path:
            messagebox.showwarning("No Path Found", "❌ The agent could not reach the goal.")
            return

        for cell in path:
            if cell not in [self.start, self.goal]:
                self.update_cell(cell, "path")
                time.sleep(0.2)

        messagebox.showinfo("Path Found", f"✅ Path found!\n\nSteps: {len(path) - 1}\n\nPath:\n{path}")

# --- Run App ---
if __name__ == "_main_":
    root = tk.Tk()
    app = GridBFSApp(root)
    root.mainloop()