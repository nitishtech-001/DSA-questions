import collections
import heapq
import matplotlib.animation as animation
import matplotlib.pyplot as plt
import numpy as np

# --- GRID CONFIGURATION ---
ndim = 12
# 0 = Empty Space, 1 = Block Box (Wall), 2 = Start, 3 = Goal
GRID = np.array(
    [ [i for i in range(ndim)] for j in range(ndim) ]
)

ROWS, COLS = GRID.shape
START = tuple(np.argwhere(GRID == 2)[0])
GOAL = tuple(np.argwhere(GRID == 3)[0])

# Movement vectors (Up, Down, Left, Right)
ACTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def get_neighbors(row, col):
    """Returns valid open neighbor matrix coordinates."""
    neighbors = []
    for dr, dc in ACTIONS:
        nr, nc = row + dr, col + dc
        if 0 <= nr < ROWS and 0 <= nc < COLS:
            if GRID[nr][nc] != 1:  # Cannot pass through a black block box
                neighbors.append((nr, nc))
    return neighbors


# --- ALGORITHM GENERATORS FOR ANIMATION ---


def run_bfs():
    """Yields matrix grid states step-by-step for Breadth-First Search."""
    queue = collections.deque([START])
    parent = {START: None}
    states = []

    # Frame tracking matrix: 0=Unvisited, 1=Wall, 2=Frontier, 3=Visited, 4=Path
    frame_grid = np.zeros_like(GRID)
    frame_grid[GRID == 1] = 1

    while queue:
        curr = queue.popleft()
        if curr == GOAL:
            break

        if curr != START:
            frame_grid[curr] = 3  # Mark as completely visited

        for neighbor in get_neighbors(*curr):
            if neighbor not in parent:
                parent[neighbor] = curr
                queue.append(neighbor)
                if neighbor != GOAL:
                    frame_grid[neighbor] = 2  # Mark as frontier (yellow)

        states.append(np.copy(frame_grid))

    # Trace back path
    curr = GOAL
    while curr is not None:
        if curr != START and curr != GOAL:
            frame_grid[curr] = 4  # Green Path
        curr = parent.get(curr)
        states.append(np.copy(frame_grid))

    return states


def run_dijkstra():
    """Yields grid states step-by-step for Dijkstra's Algorithm."""
    # Priority Queue stores: (cost, (row, col))
    pq = [(0, START)]
    parent = {START: None}
    distances = {START: 0}
    states = []

    frame_grid = np.zeros_like(GRID)
    frame_grid[GRID == 1] = 1

    while pq:
        dist, curr = heapq.heappop(pq)

        if curr == GOAL:
            break
        if dist > distances.get(curr, float("inf")):
            continue

        if curr != START:
            frame_grid[curr] = 3  # Mark Visited

        for neighbor in get_neighbors(*curr):
            # Assume edge weight cost between grid pixels is 1
            new_dist = dist + 1
            if new_dist < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_dist
                parent[neighbor] = curr
                heapq.heappush(pq, (new_dist, neighbor))
                if neighbor != GOAL:
                    frame_grid[neighbor] = 2  # Frontier

        states.append(np.copy(frame_grid))

    # Trace back path
    curr = GOAL
    while curr is not None:
        if curr != START and curr != GOAL:
            frame_grid[curr] = 4
        curr = parent.get(curr)
        states.append(np.copy(frame_grid))

    return states


# --- MATPLOTLIB ANIMATION ENGINE ---


def animate_algorithm(algorithm_name="BFS"):
    """Renders the step-by-step grid navigation array."""
    if algorithm_name.upper() == "BFS":
        frames = run_bfs()
    else:
        frames = run_dijkstra()

    fig, ax = plt.subplots(figsize=(6, 6))
    plt.title(
        f"MIT Grid Navigation Matrix ({algorithm_name})",
        fontsize=12,
        fontweight="bold",
    )

    # Custom Color Map: 0=Blue, 1=Black, 2=Yellow, 3=Red, 4=Green
    from matplotlib.colors import ListedColormap

    cmap = ListedColormap(["#add8e6", "#1a1a1a", "#ffd700", "#ff4500", "#32cd32"])

    # Draw initial frame elements
    im = ax.imshow(frames[0], cmap=cmap, vmin=0, vmax=4)

    # Label Start and Goal markers explicitly
    ax.text(START[1], START[0], "S", ha="center", va="center", color="blue", weight="bold")
    ax.text(GOAL[1], GOAL[0], "G", ha="center", va="center", color="darkgreen", weight="bold")

    # Clean layout lines
    ax.set_xticks(np.arange(-0.5, COLS, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, ROWS, 1), minor=True)
    ax.grid(which="minor", color="white", linestyle="-", linewidth=1.5)
    ax.tick_params(which="both", bottom=False, left=False, labelbottom=False, labelleft=False)

    def update(frame_idx):
        im.set_array(frames[frame_idx])
        return [im]

    # Create smooth navigation animation sequences
    ani = animation.FuncAnimation(
        fig, update, frames=len(frames), interval=150, blit=True, repeat=False
    )
    plt.show()


# Run the visualizer animation
if __name__ == "__main__":
    # Change string parameter to "Dijkstra" to see weights navigation variant
    animate_algorithm("BFS")
