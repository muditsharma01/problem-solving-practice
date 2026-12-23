class Graph:

    def __init__(self):
        self.adjlist = {}

    def add_vertex(self,vertex):
        if vertex not in self.adjlist:
            self.adjlist[vertex] = []

    def add_edge(self,src,dest,weight):

        self.add_vertex(src)
        self.add_vertex(dest)

        self.adjlist[src].append((dest,weight))
        self.adjlist[dest].append((src,weight))

    def print_graph(self):
        for vertex in self.adjlist:
            print(vertex," -> ", self.adjlist[vertex], end="\n")


G = Graph()

G.add_edge(10, 20, 5)
G.add_edge(20, 30, 8)
G.add_edge(10, 40, 3)
G.add_edge(40, 30, 6)
G.add_edge(20, 40, 4)
G.add_edge(40, 50, 7)
G.add_edge(30, 50, 2)

G.print_graph()