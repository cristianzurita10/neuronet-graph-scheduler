# NeuroNet: Análisis de Redes Masivas Híbrido C++/Python

Este proyecto combina el rendimiento de C++ para el procesamiento de grafos con la facilidad de uso de Python (Streamlit) para la visualización.

## Requisitos Previos

1.  **Python 3.8+** instalado.
2.  **Compilador de C++**:
    *   En Windows: **Visual Studio Build Tools** (con "Desktop development with C++").
    *   En Linux/Mac: `gcc` o `clang`.

## Instalación y Ejecución

Sigue estos pasos en tu terminal (PowerShell o CMD) dentro de la carpeta del proyecto:

### 1. Instalar Dependencias
Instala las librerías necesarias de Python:
```bash
pip install -r requirements.txt
```

### 2. Compilar el Núcleo de C++
Debes compilar la extensión de Cython para que Python pueda usar el código C++. El flag `--inplace` coloca el archivo compilado en la carpeta actual.
```bash
python setup.py build_ext --inplace
```
*Si este paso falla, asegúrate de tener instalado un compilador de C++.*

### 3. Ejecutar la Aplicación
Inicia la interfaz gráfica con Streamlit:
```bash
streamlit run gui/app.py
```

## Estructura del Proyecto

*   `cpp/`: Código fuente C++ (Grafo disperso, BFS).
*   `cython/`: Archivo `.pyx` que conecta C++ con Python.
*   `gui/`: Interfaz de usuario con Streamlit.
*   `setup.py`: Script de configuración para la compilación.
