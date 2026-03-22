#ifndef GRAPHBASE_H
#define GRAPHBASE_H

#include <vector>
#include <string>

class GraphBase {
public:
    virtual ~GraphBase() {}
    
    // Carga el grafo desde un archivo de texto (Edge List)
    virtual void loadData(const std::string& filename) = 0;
    
    // Ejecuta BFS desde un nodo inicial hasta una profundidad dada
    // Retorna una lista plana de aristas visitadas [u1, v1, u2, v2, ...]
    virtual std::vector<int> bfs(int startNode, int depth) = 0;
    
    // Retorna el ID del nodo con mayor grado
    virtual int getMaxDegreeNode() = 0;
    
    // Getters básicos
    virtual int getNodeCount() = 0;
    virtual int getEdgeCount() = 0;
};

#endif // GRAPHBASE_H
