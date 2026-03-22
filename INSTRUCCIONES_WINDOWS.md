# Guía de Instalación y Ejecución para Windows

Parece que tu computadora no reconoce los comandos de Python. Sigue estos pasos para solucionarlo:

## Paso 1: Abrir la Terminal
En tu editor (VS Code), ve al menú de arriba:
*   **Ver** -> **Terminal**
*   O presiona las teclas `Ctrl` + `Ñ` (o `Ctrl` + `Shift` + `Ñ`).

## Paso 2: Verificar e Instalar Python
Escribe esto en la terminal y presiona Enter:
```powershell
python --version
```
*   **Si sale un error** (como "no se reconoce..."):
    1.  Abre la **Microsoft Store** en Windows.
    2.  Busca "Python 3.11" (o la versión más reciente).
    3.  Dale a "Obtener" o "Instalar".
    4.  **IMPORTANTE:** Cierra y vuelve a abrir VS Code para que detecte el cambio.

## Paso 3: Instalar Compilador de C++ (Necesario para NeuroNet)
Tu proyecto usa C++, así que necesitas las herramientas de compilación.
1.  Descarga **Visual Studio Build Tools** (busca eso en Google o ve a visualstudio.microsoft.com/downloads/).
2.  Al instalar, marca la casilla que dice: **"Desarrollo para el escritorio con C++"**.
3.  Instala y reinicia si te lo pide.

## Paso 4: Ejecutar el Proyecto
Una vez que tengas Python y el compilador, vuelve a la terminal de VS Code y ejecuta estos 3 comandos uno por uno:

1.  Instalar librerías:
    ```powershell
    pip install -r requirements.txt
    ```

2.  Compilar el código (Crear el motor):
    ```powershell
    python setup.py build_ext --inplace
    ```

3.  Iniciar el programa:
    ```powershell
    streamlit run gui/app.py
    ```
