import sys
import os

"""
Bitboard Spread Blitz: Exact Multi-Source Dilation Solver in Python 3.13
Optimized grid simulation supporting 4/8 neighborhoods, toroidal wrapping, and step limits.
(Revision 1: optimized neighborhood iterations and data structures)
"""

def solve():
    """Main entrypoint for reading input and printing simulation output counts."""
    path = None
    input_dir = "/input"
    if os.path.exists(input_dir):
        files = os.listdir(input_dir)
        if files:
            path = os.path.join(input_dir, files[0])
    
    if not path:
        if len(sys.argv) > 1:
            path = sys.argv[1]

    if path and os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
    else:
        content = sys.stdin.read()

    if not content.strip():
        return

    lines = content.splitlines()
    i = 0
    out_lines = []

    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        parts = line.split()
        if len(parts) != 6:
            i += 1
            continue
        H, W, C, K, D, R = map(int, parts)
        i += 1
        grid = []
        for _ in range(H):
            grid.append(lines[i])
            i += 1

        ans = simulate(H, W, C, K, D, R, grid)
        for val in ans:
            out_lines.append(str(val))

    print("\n".join(out_lines))

def simulate(H: int, W: int, C: int, K: int, D: int, R: int, grid: list[str]) -> list[int]:
    """Simulate multi-source dilation on the grid for K steps with connectivity D and wrapping R."""
    colors_present = set()
    
    for r in range(H):
        row_str = grid[r]
        for c in range(W):
            ch = row_str[c]
            if ch == '#':
                board[r][c] = -1
            elif ch == '.':
                board[r][c] = 0
            else:
                col_id = ord(ch) - ord('A') + 1
                board[r][c] = col_id
                colors_present.add(col_id)

    if K == 0 or not colors_present:
        color_counts = [0] * (C + 1) # 1-indexed for color
        contested_count = 0
        for r in range(H):
            for c in range(W):
                v = board[r][c]
                if 1 <= v <= C:
                    color_counts[v] += 1
                elif v == -2:
                    contested_count += 1
        return color_counts[1:] + [contested_count]

    if D == 8:
        # 8-connected neighborhood (including diagonals and corner-touching obstacles)
        dr = [-1, -1, -1, 0, 0, 1, 1, 1]
        dc = [-1, 0, 1, -1, 1, -1, 0, 1]
    else:
        # 4-connected neighborhood (orthogonal)
        dr = [-1, 0, 0, 1]
        dc = [0, -1, 1, 0]

    for step in range(K):
        # Synchronous cellular automaton update:
        # Snapshot currently occupied color cells before evaluating expansion claims
        current_occupied = []
        for r in range(H):
            for c in range(W):
                v = board[r][c]
                if 1 <= v <= C:
                    current_occupied.append((r, c, v))

        if not current_occupied:
            break

        claims = {} # (r, c) -> color
        contested_next = set()
        
        for r, c, col in current_occupied:
            for k_dir in range(len(dr)):
                nr = r + dr[k_dir]
                nc = c + dc[k_dir]
                if R == 1:
                    nr %= H
                    nc %= W
                else:
                    if nr < 0 or nr >= H or nc < 0 or nc >= W:
                        continue
                
                target = board[nr][nc]
                if target == 0:
                    if (nr, nc) in contested_next:
                        continue
                    if (nr, nc) in claims:
                        if claims[(nr, nc)] != col:
                            contested_next.add((nr, nc))
                            del claims[(nr, nc)]
                    else:
                        claims[(nr, nc)] = col

        if not claims and not contested_next:
            break

        changed = False
        for (nr, nc), col in claims.items():
            if board[nr][nc] == 0:
                board[nr][nc] = col
                changed = True
        for (nr, nc) in contested_next:
            if board[nr][nc] == 0:
                board[nr][nc] = -2
                changed = True

        if not changed:
            break

    color_counts = [0] * (C + 1)
    contested_count = 0
    for r in range(H):
        for c in range(W):
            v = board[r][c]
            if 1 <= v <= C:
                color_counts[v] += 1
            elif v == -2:
                contested_count += 1
    return color_counts[1:] + [contested_count]

if __name__ == "__main__":
    solve()
