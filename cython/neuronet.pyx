# distutils: language = c++

from libcpp.vector cimport vector
from libcpp.string cimport string

# Declaracion de la clase C++
cdef extern from "../cpp/GraphBase.h":
    pass

cdef extern from "../cpp/SparseGraph.h":
    cdef cppclass SparseGraph:
        SparseGraph() except +
        void loadData(string filename)
        vector[int] bfs(int startNode, int depth)
        int getMaxDegreeNode()
        int getNodeCount()
        int getEdgeCount()

# Clase Wrapper de Python
cdef class PySparseGraph:
    cdef SparseGraph* c_graph  # Puntero a la instancia C++

    def __cinit__(self):
        self.c_graph = new SparseGraph()

    def __dealloc__(self):
        del self.c_graph

    def load_data(self, filename: str):
        """Carga el dataset desde un archivo."""
        # Codificar string python a bytes para C++
        cdef string c_filename = filename.encode('utf-8')
        self.c_graph.loadData(c_filename)

    def bfs(self, start_node: int, depth: int):
        """Ejecuta BFS y retorna lista de aristas (flat list)."""
        return self.c_graph.bfs(start_node, depth)

    def get_max_degree_node(self):
        """Retorna el ID del nodo con mayor grado."""
        return self.c_graph.getMaxDegreeNode()

    def get_node_count(self):
        return self.c_graph.getNodeCount()

    def get_edge_count(self):
        return self.c_graph.getEdgeCount()
