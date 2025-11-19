import time, os, heapq

MAZE_TEMPLATE = [
    "WWWWWWWWWWWWWWWWW",
    "W00W000000000W0W",
    "WWW0W0W0WWWWWWW0W",
    "W000W0W00000W000W",
    "W0W0W0WWWW0WW0W0W",
    "W0W000000W000W0W",
    "W0W0WWWW0W0W0W0W",
    "W000W0000W0W0M0W",
    "W0WWWWWWW0W0W0W",
    "W00S000000000EW",
    "WWWWWWWWWWWWWWWWW",
]

walls = set()
p_pos, m_pos, exit_pos = None, None, None

# Map into (row, col) tuples
for r, row in enumerate(MAZE_TEMPLATE):
    for c, char in enumerate(row):
        if char == 'W': walls.add((r, c))
        elif char == 'S': p_pos = (r, c)
        elif char == 'E': exit_pos = (r, c)
        elif char == 'M': m_pos = (r, c)

def get_distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def solve_next_step(start, target, avoider=None):
    # Priority Queue
    queue = [(0, start, [])] 
    seen = {start}

    while queue:
        _, current, path = heapq.heappop(queue)

        if current == target: 
            return path[0] if path else start

        r, c = current
        
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nxt = (r + dr, c + dc)
            
            if nxt not in walls and nxt not in seen:
                seen.add(nxt)
                
                # Heuristics
                dist_to_goal = get_distance(nxt, target)
                dist_to_bad = get_distance(nxt, avoider) if avoider else 0
                
                # Solver Logic: Low dist to exit, High dist to minotaur
                # Chaser Logic: Low dist to solver 
                priority = len(path) + dist_to_goal - dist_to_bad
                
                heapq.heappush(queue, (priority, nxt, path + [nxt]))
    return start 

# Loop
while p_pos != exit_pos and p_pos != m_pos:
    # 1. Draw Board
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Theseus (T) vs Minotaur (M)\n")
    for r in range(len(MAZE_TEMPLATE)):
        line = ""
        for c in range(len(MAZE_TEMPLATE[0])):
            pos = (r, c)
            if pos == p_pos:    line += " T "
            elif pos == m_pos:  line += " M "
            elif pos == exit_pos:line += " E "
            elif pos in walls:  line += "WWW"
            else:               line += "   "
        print(line)

    # 2. Solver Move (Maximize distance from M, Minimize distance to Exit)
    p_pos = solve_next_step(p_pos, exit_pos, avoider=m_pos)
    
    if p_pos == m_pos: break # Caught immediately
    
    # 3. Minotaur Move (Minimize distance to P)
    m_pos = solve_next_step(m_pos, p_pos)

    time.sleep(0.5)

print("\n" + ("GAME OVER: You were eaten!" if p_pos == m_pos else "VICTORY: You escaped!"))