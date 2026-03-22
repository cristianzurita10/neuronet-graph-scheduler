import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import time
import os
import sys

# Asegurarse de que podemos importar el modulo compilado
# Asumimos que se compila en el directorio raiz o en build
# Para desarrollo, a veces es util agregar el directorio actual
sys.path.append(os.getcwd())

try:
    import neuronet_core
except ImportError:
    st.error("No se pudo importar el módulo 'neuronet_core'. Asegúrate de haber compilado la extensión con 'python setup.py build_ext --inplace'.")
    st.stop()

st.set_page_config(page_title="NeuroNet", layout="wide")

st.title("NeuroNet: Análisis de Redes Masivas")
st.markdown("Sistema híbrido C++/Python para análisis de grafos de alto rendimiento.")

# Sidebar para controles
st.sidebar.header("Configuración")

# Estado de la aplicacion
if 'graph' not in st.session_state:
    st.session_state.graph = None
if 'graph_loaded' not in st.session_state:
    st.session_state.graph_loaded = False

# Carga de archivo
import tarfile
import shutil
import gzip

# Carga de archivo
uploaded_file = st.sidebar.file_uploader("Cargar Dataset (SNAP Format)", type=["txt", "gz", "tar"])
dataset_path = st.sidebar.text_input("O ruta local del archivo:", "web-Google.txt")

if st.sidebar.button("Cargar Grafo"):
    path_to_load = ""
    if uploaded_file is not None:
        # Guardar archivo subido temporalmente
        # Usamos el nombre original para detectar extensiones correctamente
        original_ext = os.path.splitext(uploaded_file.name)[1].lower()
        temp_filename = "temp_upload" + original_ext
        
        with open(temp_filename, "wb") as f:
            f.write(uploaded_file.getbuffer())
            
        # Lógica de descompresión inteligente
        try:
            # CASO 1: Archivo TAR (.tar, .tar.gz, .tgz)
            if tarfile.is_tarfile(temp_filename):
                with st.spinner('Descomprimiendo TAR/TAR.GZ...'):
                    with tarfile.open(temp_filename, "r:*") as tar:
                        # Buscar el archivo de texto más grande (probablemente el dataset)
                        candidates = [m for m in tar.getmembers() if m.isfile()]
                        if not candidates:
                            st.error("El archivo comprimido está vacío.")
                        else:
                            # Priorizar .txt, si no, el más grande
                            txt_files = [m for m in candidates if m.name.endswith('.txt')]
                            if txt_files:
                                target = max(txt_files, key=lambda m: m.size)
                            else:
                                target = max(candidates, key=lambda m: m.size)
                                
                            f_extracted = tar.extractfile(target)
                            with open("temp_dataset.txt", "wb") as out_f:
                                shutil.copyfileobj(f_extracted, out_f)
                            path_to_load = "temp_dataset.txt"
                            st.success(f"Archivo extraído: {target.name}")

            # CASO 2: Archivo GZIP simple (.gz, .txt.gz) - Común en SNAP
            elif temp_filename.endswith('.gz'):
                with st.spinner('Descomprimiendo GZIP...'):
                    with gzip.open(temp_filename, 'rb') as f_in:
                        with open("temp_dataset.txt", 'wb') as f_out:
                            shutil.copyfileobj(f_in, f_out)
                    path_to_load = "temp_dataset.txt"
                    st.success("Archivo GZIP descomprimido correctamente.")

            # CASO 3: Archivo de texto plano (.txt)
            else:
                shutil.move(temp_filename, "temp_dataset.txt")
                path_to_load = "temp_dataset.txt"
                
        except Exception as e:
            st.error(f"Error procesando el archivo: {e}")
            path_to_load = ""

    elif dataset_path:
        path_to_load = dataset_path
    elif dataset_path:
        path_to_load = dataset_path
    
    if path_to_load:
        st.session_state.graph = neuronet_core.PySparseGraph()
        
        start_time = time.time()
        with st.spinner('Cargando grafo en C++ Core...'):
            st.session_state.graph.load_data(path_to_load)
        end_time = time.time()
        
        st.session_state.graph_loaded = True
        st.success(f"Grafo cargado en {end_time - start_time:.4f} segundos.")
    else:
        st.warning("Por favor seleccione un archivo.")

# Panel Principal
if st.session_state.graph_loaded:
    g = st.session_state.graph
    
    # Metricas
    col1, col2, col3 = st.columns(3)
    col1.metric("Nodos", f"{g.get_node_count():,}")
    col2.metric("Aristas", f"{g.get_edge_count():,}")
    
    if st.button("Calcular Nodo Crítico (Mayor Grado)"):
        start_t = time.time()
        max_node = g.get_max_degree_node()
        end_t = time.time()
        col3.metric("Nodo Crítico", f"ID: {max_node}", f"{end_t - start_t:.5f}s")

    st.divider()
    
    # Simulacion BFS
    st.subheader("Simulación de Propagación (BFS)")
    
    if g.get_node_count() > 0:
        c1, c2 = st.columns(2)
        start_node = c1.number_input("Nodo Inicio", min_value=0, max_value=g.get_node_count()-1, value=0)
        depth = c2.slider("Profundidad de Búsqueda", 1, 5, 2)
        
        if st.button("Ejecutar Simulación"):
            start_t = time.time()
            # BFS retorna lista plana [u1, v1, u2, v2...]
            edges_flat = g.bfs(start_node, depth)
            end_t = time.time()
            
            st.info(f"Simulación completada en {end_t - start_t:.5f}s. Aristas encontradas: {len(edges_flat)//2}")
            
            if len(edges_flat) > 0:
                # Visualizacion con NetworkX
                st.write("Visualizando subgrafo resultante...")
                
                # Reconstruir lista de tuplas
                edges = []
                for i in range(0, len(edges_flat), 2):
                    edges.append((edges_flat[i], edges_flat[i+1]))
                
                # Crear grafo NX solo para visualizacion
                # Limitar visualizacion si es muy grande
                if len(edges) > 1000:
                    st.warning("El subgrafo es demasiado grande para visualizar (>1000 aristas). Mostrando los primeros 1000.")
                    edges = edges[:1000]
                
                G_vis = nx.DiGraph()
                G_vis.add_edges_from(edges)
                
                fig, ax = plt.subplots(figsize=(10, 8))
                pos = nx.spring_layout(G_vis, seed=42)
                
                # Dibujar
                nx.draw_networkx_nodes(G_vis, pos, node_size=300, node_color='skyblue', alpha=0.8)
                nx.draw_networkx_edges(G_vis, pos, alpha=0.5, edge_color='gray', arrows=True)
                nx.draw_networkx_labels(G_vis, pos, font_size=8)
                
                # Resaltar nodo inicio
                if start_node in pos:
                    nx.draw_networkx_nodes(G_vis, pos, nodelist=[start_node], node_color='red', node_size=500)
                
                st.pyplot(fig)
            else:
                st.warning("No se encontraron aristas desde este nodo.")
    else:
        st.error("El grafo no tiene nodos. Verifica el formato del archivo cargado.")

else:
    st.info("Carga un dataset para comenzar.")
