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

    def print_graph(self):
        for vertex in self.adjlist:
            print(vertex,"-> ", self.adjlist[vertex], end="\n")


    def dfs(self, vertex, visited=None):

        if visited is None:
            visited = set()

        visited.add(vertex)
        print(vertex, end=" ")

         
        Loop starting
        for neighbor in self.adjlist[vertex]:
            if neighbor not in visited:
                self.dfs(neighbor, visited)



G = Graph()
G.add_edge(10,20)
G.add_edge(20, 30)
G.add_edge(10, 40)
G.add_edge(40, 30)
G.add_edge(20, 40)
G.add_edge(40, 50)
G.add_edge(30, 50)
G.print_graph()

print("\nDFS Traversal:")
G.dfs(10)