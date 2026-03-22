from setuptools import setup, Extension
from Cython.Build import cythonize
import os

# Definir la extension
extensions = [
    Extension(
        name="neuronet_core",
        sources=["cython/neuronet.pyx", "cpp/SparseGraph.cpp"],
        include_dirs=["cpp"],
        language="c++",
        extra_compile_args=["/std:c++14"] if os.name == 'nt' else ["-std=c++14"],
    )
]

setup(
    name="neuronet_core",
    ext_modules=cythonize(extensions, compiler_directives={'language_level': "3"}),
)
