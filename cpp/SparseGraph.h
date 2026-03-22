#ifndef SPARSEGRAPH_H
#define SPARSEGRAPH_H

#include "GraphBase.h"
#include <vector>
#include <string>
#include <algorithm>

class SparseGraph : public GraphBase {
private:
    int numNodes;
    int numEdges;
    
    // Estructura CSR (Compressed Sparse Row)
    // row_ptr: Indices donde empieza cada fila (nodo) en col_ind
    // col_ind: Indices de las columnas (vecinos)
    std::vector<int> row_ptr;
    std::vector<int> col_ind;

public:
    SparseGraph();
    ~SparseGraph();

    void loadData(const std::string& filename) override;
    std::vector<int> bfs(int startNode, int depth) override;
    int getMaxDegreeNode() override;
    int getNodeCount() override;
    int getEdgeCount() override;
};

#endif // SPARSEGRAPH_H
