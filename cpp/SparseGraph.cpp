#include "SparseGraph.h"
#include <iostream>
#include <fstream>
#include <sstream>
#include <queue>
#include <algorithm>
#include <map>

SparseGraph::SparseGraph() : numNodes(0), numEdges(0) {}

SparseGraph::~SparseGraph() {}

void SparseGraph::loadData(const std::string& filename) {
    std::cout << "[C++ Core] Cargando dataset '" << filename << "'..." << std::endl;
    
    std::ifstream file(filename);
    if (!file.is_open()) {
        std::cerr << "[C++ Core] Error: No se pudo abrir el archivo." << std::endl;
        return;
    }

    std::vector<std::pair<int, int>> edges;
    int u, v;
    int maxNodeId = 0;
    std::string line;

    // Leer linea por linea
    while (std::getline(file, line)) {
        if (line.empty() || line[0] == '#') continue; // Saltar comentarios
        std::stringstream ss(line);
        if (ss >> u >> v) {
            edges.push_back({u, v});
            // Asumimos grafo no dirigido para este ejemplo, o dirigido segun el dataset.
            // Los datasets de SNAP como web-Google son dirigidos.
            // Si queremos hacerlo no dirigido, descomentar la siguiente linea:
            // edges.push_back({v, u}); 
            
            if (u > maxNodeId) maxNodeId = u;
            if (v > maxNodeId) maxNodeId = v;
        }
    }
    file.close();

    numNodes = maxNodeId + 1;
    numEdges = edges.size();

    std::cout << "[C++ Core] Carga completa. Nodos: " << numNodes << " | Aristas: " << numEdges << std::endl;

    // Construir CSR
    // 1. Ordenar aristas por nodo origen
    std::sort(edges.begin(), edges.end());

    // 2. Llenar row_ptr y col_ind
    row_ptr.assign(numNodes + 1, 0);
    col_ind.reserve(numEdges);

    int currentSrc = 0;
    int edgeCount = 0;
    
    // Inicializar row_ptr[0]
    row_ptr[0] = 0;

    for (const auto& edge : edges) {
        int src = edge.first;
        int dest = edge.second;

        // Llenar huecos si hay nodos sin aristas salientes
        while (currentSrc < src) {
            currentSrc++;
            row_ptr[currentSrc] = edgeCount;
        }

        col_ind.push_back(dest);
        edgeCount++;
    }

    // Llenar el resto de row_ptr
    while (currentSrc < numNodes) {
        currentSrc++;
        row_ptr[currentSrc] = edgeCount;
    }

    std::cout << "[C++ Core] Estructura CSR construida." << std::endl;
}

int SparseGraph::getNodeCount() {
    return numNodes;
}

int SparseGraph::getEdgeCount() {
    return numEdges;
}

int SparseGraph::getMaxDegreeNode() {
    int maxDegree = -1;
    int maxNode = -1;

    for (int i = 0; i < numNodes; ++i) {
        int degree = row_ptr[i+1] - row_ptr[i];
        if (degree > maxDegree) {
            maxDegree = degree;
            maxNode = i;
        }
    }
    return maxNode;
}

std::vector<int> SparseGraph::bfs(int startNode, int depth) {
    std::cout << "[C++ Core] Ejecutando BFS nativo desde nodo " << startNode << " profundidad " << depth << "..." << std::endl;
    
    std::vector<int> resultEdges; // Formato: [u1, v1, u2, v2, ...]
    
    if (startNode < 0 || startNode >= numNodes) {
        return resultEdges;
    }

    std::vector<bool> visited(numNodes, false);
    std::vector<int> currentLevel;
    std::vector<int> nextLevel;

    visited[startNode] = true;
    currentLevel.push_back(startNode);

    int currentDepth = 0;

    while (currentDepth < depth && !currentLevel.empty()) {
        nextLevel.clear();
        
        for (int u : currentLevel) {
            // Iterar vecinos usando CSR
            int startIdx = row_ptr[u];
            int endIdx = row_ptr[u+1];

            for (int i = startIdx; i < endIdx; ++i) {
                int v = col_ind[i];
                
                // Agregar arista al resultado (para visualizacion)
                resultEdges.push_back(u);
                resultEdges.push_back(v);

                if (!visited[v]) {
                    visited[v] = true;
                    nextLevel.push_back(v);
                }
            }
        }
        
        currentLevel = nextLevel;
        currentDepth++;
    }
    
    std::cout << "[C++ Core] BFS terminado. Aristas encontradas: " << resultEdges.size() / 2 << std::endl;
    return resultEdges;
}
