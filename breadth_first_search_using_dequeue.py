from collections import deque

class Graph:

    def __init__(self):
        self.adjlist = {}

    def add_vertex(self,vertex):
        if vertex not in self.adjlist:
            self.adjlist[vertex] = []

    def add_edge(self,src,dest):
        self.add_vertex(src)
        self.add_vertex(dest)
        self.adjlist[src].append(dest)
        self.adjlist[dest].append(src)

    def bfs(self,start):
        visited = set() # creating an empty visited set
        queue = deque() # creating an empty queue in beginning to insert nodes
        visited.add(start) #adding starting node in set 
        queue.append(start) #inserting starting node in queue to print and adding it's neighbouring nodes
        while queue: #checking if the queue is not empty
            vertex = queue.popleft() #removing first element from queue and adding in vertex to print
            print(vertex, end=" ")
            for neighbour in self.adjlist[vertex]: #picking up the neighbouring nodes and adding in the queue
                visited.add(neighbour)
                queue.append(neighbour)





#Creating Graph

G = Graph()

G.add_edge(10, 20)
G.add_edge(20, 30)
G.add_edge(10, 40)
G.add_edge(40, 30)
G.add_edge(20, 40)
G.add_edge(40, 50)
G.add_edge(30, 50)

G.print_graph()

print("\nBFS Traversal:")
G.bfs(10)