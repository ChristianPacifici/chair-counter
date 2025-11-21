# chair_counter/plan_parser.py

import re
import sys
from collections import defaultdict, deque
from typing import List, Dict, Tuple, Callable

ITEM_TYPES = 'WPSC'
CountDict = Dict[str, int]
ResultDict = Dict[str, CountDict]


def is_wall(char: str) -> bool:
    return char in '+-|/\\' or char in '\n'

def parse_2d_plan(document_text: str) -> Tuple[ResultDict, CountDict]:

    lines = document_text.strip().split('\n')
    if not lines or not lines[0].strip():
        return {}, {}
    grid: List[List[str]] = [list(line) for line in lines]
    rows = len(grid)
    cols = max(len(row) for row in grid)

    for row in grid:
        row.extend([' '] * (cols - len(row)))

    room_starts: Dict[Tuple[int, int], str] = {}
    for y in range(rows):
        line_str = ''.join(grid[y])
        # Find all room names enclosed in parentheses e.g., (Kitchen)
        matches = list(re.finditer(r'\(([^)]+)\)', line_str))
        for match in matches:
            # Clean and normalize the room name
            name = match.group(1).strip().lower().replace(' ', '_')
            # Calculate a point near the center of the room name text
            start_x = match.start(1)
            center_x = start_x + len(match.group(1)) // 2
            room_starts[(y, center_x)] = name

    # 3. Flood Fill to Assign Cells to Rooms
    visited: List[List[bool]] = [[False] * cols for _ in range(rows)]
    # Maps (y, x) cell coordinates to room name
    cell_to_room: Dict[Tuple[int, int], str] = {}


    def flood_fill(start_y: int, start_x: int, room_name: str):
        """
        Performs a Breadth-First Search (BFS) to find all connected, non-wall
        cells starting from (start_y, start_x) and assigns them the room_name.
        """

        def check_adiacent_nieghbors(q: deque[tuple[int, int]], room_name: str, x: int, y: int):
            for dy, dx in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                ny, nx = y + dy, x + dx
                check_bounds(nx, ny, q, room_name)

        def check_bounds(nx: int, ny: int, q: deque[tuple[int, int]], room_name: str):
            if (0 <= ny < rows and 0 <= nx < cols and
                    not visited[ny][nx] and
                    not is_wall(grid[ny][nx])):
                visited[ny][nx] = True
                cell_to_room[(ny, nx)] = room_name
                q.append((ny, nx))


        if (start_y >= rows or start_x >= cols or
                visited[start_y][start_x] or is_wall(grid[start_y][start_x])):
            return

        q: deque[Tuple[int, int]] = deque([(start_y, start_x)])
        visited[start_y][start_x] = True
        cell_to_room[(start_y, start_x)] = room_name

        while q:
            y, x = q.popleft()
            check_adiacent_nieghbors(q, room_name, x, y)

    flood_fill_from_identifier(flood_fill, room_starts)
    room_counts: ResultDict = defaultdict(lambda: {t: 0 for t in ITEM_TYPES})

    for (y, x), room in cell_to_room.items():
        c = grid[y][x]
        if c in ITEM_TYPES:
            room_counts[room][c] += 1

    final_room_counts: ResultDict = dict(room_counts)

    total_counts = total_count(final_room_counts)

    return final_room_counts, total_counts


def flood_fill_from_identifier(flood_fill: Callable[[int, int, str], None], room_starts: dict[tuple[int, int], str]):
    for (y, x), name in room_starts.items():
        flood_fill(y, x, name)


def total_count(final_room_counts: dict[str, dict[str, int]]) -> dict[str, int]:
    # 5. Calculate Total Counts
    total_counts: CountDict = {t: 0 for t in ITEM_TYPES}
    for cnt in final_room_counts.values():
        for t in ITEM_TYPES:
            total_counts[t] += cnt.get(t, 0)  # Use .get for safety
    return total_counts


def main(file_path):
    import os


    if not os.path.exists(file_path):
        print(f"Errpr: file '{file_path}' not found.")
        sys.exit(1)

    data_path = os.path.join(os.path.dirname(__file__), '..', 'resources', file_path)

    try:
        with open(data_path, 'r') as f:
            document_text = f.read()
    except FileNotFoundError:
        print(f"Error: Input file not found at {data_path}")
        print(f"Please ensure {file_path} is in the 'resources' directory.")
        exit(1)

    room_counts, total_counts = parse_2d_plan(document_text)

    # Print results in the original format
    for room, cnt in sorted(room_counts.items()):
        print(f"{room}:")
        for t in ITEM_TYPES:
            if cnt[t] > 0:
                print(f"  {t}: {cnt[t]}")
    print()

    print("total:")
    for t in ITEM_TYPES:
        if total_counts[t] > 0:
            print(f"  {t}: {total_counts[t]}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Error, File Name not provided")
        sys.exit(1)
    file_path = sys.argv[1]
    main(file_path)