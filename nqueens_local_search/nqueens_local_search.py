# nqueens_local_search.py
import random, math

def conflicts(board):
    n=len(board)
    c=0
    for i in range(n):
        for j in range(i+1,n):
            if board[i]==board[j] or abs(board[i]-board[j])==abs(i-j):
                c+=1
    return c

def random_board(n): return [random.randrange(n) for _ in range(n)]

def hill_climbing(n, max_iter=1000):
    board=random_board(n)
    for _ in range(max_iter):
        c=conflicts(board)
        if c==0: return board
        neigh=[]
        for i in range(n):
            for j in range(n):
                if j!=board[i]:
                    nb=board[:]
                    nb[i]=j
                    neigh.append((conflicts(nb),nb))
        neigh.sort(key=lambda x:x[0])
        if neigh and neigh[0][0]<c:
            board=neigh[0][1]
        else: break
    return board

def simulated_annealing(n, max_iter=10000):
    board=random_board(n)
    T=1.0
    for t in range(1,max_iter+1):
        c=conflicts(board)
        if c==0: return board
        i=random.randrange(n)
        j=random.randrange(n)
        nb=board[:]; nb[i]=j
        nc=conflicts(nb)
        if nc<c or random.random()<math.exp((c-nc)/T):
            board=nb
        T=max(0.01, T*0.995)
    return board

def genetic_algorithm(n, pop_size=50, gens=500):
    def mutate(b):
        b=b[:]
        b[random.randrange(n)]=random.randrange(n)
        return b
    def crossover(p1,p2):
        cut=random.randrange(n)
        return p1[:cut]+p2[cut:]
    pop=[random_board(n) for _ in range(pop_size)]
    for _ in range(gens):
        scored=sorted([(conflicts(b),b) for b in pop], key=lambda x:x[0])
        if scored[0][0]==0: return scored[0][1]
        new=[scored[i][1] for i in range(pop_size//2)]
        while len(new)<pop_size:
            p1,p2=random.sample(new,2)
            child=crossover(p1,p2)
            if random.random()<0.3: child=mutate(child)
            new.append(child)
        pop=new
    return scored[0][1]

def print_board(sol):
    n=len(sol)
    for i in range(n):
        print(" ".join("Q" if sol[i]==j else "." for j in range(n)))
    print()

if __name__ == "__main__":
    n=12
    hc=hill_climbing(n)
    sa=simulated_annealing(n)
    ga=genetic_algorithm(n)
    print("Hill Climbing conflicts:", conflicts(hc))
    print_board(hc)
    print("Simulated Annealing conflicts:", conflicts(sa))
    print_board(sa)
    print("Genetic Algorithm conflicts:", conflicts(ga))
    print_board(ga)
