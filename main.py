"""
main.py
Punto de entrada principal de la aplicación
Responsabilidad: Inicializar y ejecutar la aplicación
"""

import tkinter as tk
from gui import CifradoApp


def main():
    """Función principal que inicia la aplicación"""
    root = tk.Tk()
    app = CifradoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
