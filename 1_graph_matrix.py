class Graph:

    def __init__(self,vertex):
        self.mat = [[0] * vertex for _ in range(vertex)]
        self.size = vertex

    def add_edges(self,src,dest):
        if 0 <= src < self.size and 0 <= dest < self.size:
            self.mat[src][dest] = 1
            self.mat[dest][src] = 1
        else:
            print("Invalid edge")

    def print_edges(self):
        for row in self.mat:
            print(" ".join(map(str,row)))


g = Graph(5)
g.add_edges(0,1)
g.add_edges(0,2)
g.add_edges(1,3)
g.add_edges(2,4)
g.add_edges(3,4)
g.add_edges(2,3)
g.print_edges()