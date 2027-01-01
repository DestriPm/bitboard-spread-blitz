import sys
import os

def simulate_debug(H, W, C, K, D, R, grid):
    board = [[0]*W for _ in range(H)]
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

    dr = [-1, 0, 0, 1]
    dc = [0, -1, 1, 0]

    for step in range(K):
        current_occupied = []
        for r in range(H):
            for c in range(W):
                v = board[r][c]
                if v > 0:
                    current_occupied.append((r, c, v))

        claims = {}
        contested_next = set()
        
        for r, c, col in current_occupied:
            for k_dir in range(len(dr)):
                nr = r + dr[k_dir]
                nc = c + dc[k_dir]
                if 0 <= nr < H and 0 <= nc < W:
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

        changed = False
        for (nr, nc), col in claims.items():
            if board[nr][nc] == 0:
                board[nr][nc] = col
                changed = True
        for (nr, nc) in contested_next:
            if board[nr][nc] == 0:
                board[nr][nc] = -2
                changed = True

        print(f"Step {step+1}: claims={len(claims)}, contested={len(contested_next)}, changed={changed}")
        if not changed:
            break

    counts = [0] * (C + 1)
    for r in range(H):
        for c in range(W):
            v = board[r][c]
            if v > 0:
                counts[v] += 1
            elif v == -2:
                counts[C] += 1
    return counts[1:] + [counts[C]]

grid = [
"A....###############",
".....###############",
"....B###############",
"####################",
"####################",
"####################",
"####################",
"####################",
"####################",
"####################",
"####################",
"####################",
"####################",
"####################",
"####################",
"####################",
"####################",
"####################",
"####################",
"####################"
]
print(simulate_debug(20, 20, 2, 10, 4, 0, grid))
