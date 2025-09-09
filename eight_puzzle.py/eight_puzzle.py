# eight_puzzle.py
import heapq
import random

def is_solvable(state):
    inv = 0
    nums = [x for x in state if x != 0]
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            if nums[i] > nums[j]:
                inv += 1
    # Với 8-puzzle, số nghịch đảo phải chẵn thì mới giải được
    return inv % 2 == 0

def random_start():
    state = list(range(9))
    while True:
        random.shuffle(state)
        if is_solvable(state):
            return tuple(state)

def manhattan(state):
    return sum(abs((v-1)//3 - i//3) + abs((v-1)%3 - i%3)
               for i,v in enumerate(state) if v)

def neighbors(state):
    i = state.index(0)
    x, y = divmod(i, 3)
    for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
        nx, ny = x+dx, y+dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            j = nx*3+ny
            new = list(state)
            new[i], new[j] = new[j], new[i]
            yield tuple(new)

def reconstruct(came, state):
    path = []
    while state in came:
        path.append(state)
        state = came[state]
    path.append(state)
    return path[::-1]

def greedy_best_first(start, h):
    frontier = [(h(start), start)]
    came, visited = {}, {start}
    expanded = 0
    while frontier:
        _, state = heapq.heappop(frontier)
        expanded += 1
        if state == (1,2,3,4,5,6,7,8,0):
            return reconstruct(came, state), expanded
        for nb in neighbors(state):
            if nb not in visited:
                visited.add(nb)
                came[nb] = state
                heapq.heappush(frontier, (h(nb), nb))
    return None, expanded

def a_star(start, h):
    frontier = [(h(start), 0, start)]
    came, g = {}, {start:0}
    expanded = 0
    while frontier:
        f, cost, state = heapq.heappop(frontier)
        expanded += 1
        if state == (1,2,3,4,5,6,7,8,0):
            return reconstruct(came, state), expanded
        for nb in neighbors(state):
            new_g = cost+1
            if nb not in g or new_g < g[nb]:
                g[nb] = new_g
                came[nb] = state
                heapq.heappush(frontier, (new_g+h(nb), new_g, nb))
    return None, expanded

def pretty(path):
    out = []
    for step, s in enumerate(path):
        out.append(f"Step {step}:")
        out.append("\n".join(
            " ".join(str(x or ' ') for x in s[i:i+3]) for i in (0,3,6)
        ))
        out.append("")
    return "\n".join(out)

if __name__ == "__main__":
    while True:
        start = random_start()   # sinh trạng thái ngẫu nhiên có thể giải
        print("Random start state:", start)

        path_g, exp_g = greedy_best_first(start, manhattan)
        if path_g:
            print("Greedy (Manhattan): steps =", len(path_g)-1, "expanded =", exp_g)
            print(pretty(path_g))
        else:
            print("Greedy: No solution found (expanded =", exp_g, ")")

        path_a, exp_a = a_star(start, manhattan)
        if path_a:
            print("A* (Manhattan): steps =", len(path_a)-1, "expanded =", exp_a)
            print(pretty(path_a))
        else:
            print("A*: No solution found (expanded =", exp_a, ")")

        again = input("\nBạn có muốn giải lại không? (y/n): ").strip().lower()
        if again != 'y':
            print("Chương trình kết thúc.")
            break




