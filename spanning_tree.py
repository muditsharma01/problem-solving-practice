class Graph:

    def __init__(self):
        self.adjlist = {}

    def add_vertex (self,vertex):
        if vertex not in self.adjlist:
            self.adjlist[vertex] = []

    def add_edge(self,src,dest):
        self.add_vertex(src)
        self.add_vertex(dest)
        self.adjlist[src].append(dest)
        self.adjlist[dest].append(src)

    def spanning_tree(self, vertex, visited=None, tree=None):
        if visited is None:
            visited = set()
            tree = []

        visited.add(vertex)

        for neighbour in self.adjlist[vertex]:
            if neighbour not in visited:
                visited.add(neighbour)
                tree.append((vertex,neighbour))
                self.spanning_tree(neighbour, visited,tree)

        return tree

G = Graph()

G.add_edge(10, 20)
G.add_edge(20, 30)
G.add_edge(10, 40)
G.add_edge(40, 30)
G.add_edge(20, 40)
G.add_edge(40, 50)
G.add_edge(30, 50)



print("\nSpanning Tree:")
print(G.spanning_tree(10))