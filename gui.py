"""
gui.py
Interfaz gráfica de usuario para el cifrador
Responsabilidad: Manejar toda la interfaz visual y la interacción con el usuario
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from crypto_engine import encrypt_name, decrypt_name, ROUND_KEYS


class CifradoApp:
    """Aplicación de interfaz gráfica para cifrado/descifrado Mini-SPN"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Mini-SPN Cifrador/Descifrador")
        self.root.geometry("700x800")
        self.root.resizable(True, True)
        
        # Configurar estilo
        self._configurar_estilo()
        
        # Crear interfaz
        self._crear_interfaz()
    
    def _configurar_estilo(self):
        """Configura el tema visual de la aplicación"""
        style = ttk.Style()
        style.theme_use('clam')
    
    def _crear_interfaz(self):
        """Construye todos los elementos de la interfaz gráfica"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky="nsew")
        
        # Configurar grid para que sea responsive
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        
        # Título
        self._crear_titulo(main_frame)
        
        # Sección de cifrado
        self._crear_seccion_cifrado(main_frame)
        
        # Sección de descifrado
        self._crear_seccion_descifrado(main_frame)
        
        # Botones de control
        self._crear_botones_control(main_frame)
        
        # Información
        self._crear_info(main_frame)
    
    def _crear_titulo(self, parent):
        """Crea el título de la aplicación"""
        title_label = ttk.Label(parent, text="🔐 Cifrador Mini-SPN", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, pady=10)
    
    def _crear_seccion_cifrado(self, parent):
        """Crea la sección de cifrado con sus controles"""
        cifrado_frame = ttk.LabelFrame(parent, text="Cifrado", padding="10")
        cifrado_frame.grid(row=1, column=0, sticky="ew", pady=5)
        cifrado_frame.columnconfigure(0, weight=1)
        
        # Label y campo de texto plano
        ttk.Label(cifrado_frame, text="Texto a cifrar:").grid(row=0, column=0, sticky="w")
        self.texto_plano = scrolledtext.ScrolledText(
            cifrado_frame, height=4, width=60, 
            wrap=tk.WORD, font=('Consolas', 10)
        )
        self.texto_plano.grid(row=1, column=0, sticky="ew", pady=5)
        
        # Botón cifrar
        btn_cifrar = ttk.Button(cifrado_frame, text="🔒 Cifrar", command=self.cifrar_texto)
        btn_cifrar.grid(row=2, column=0, pady=5)
        
        # Label y campo de texto cifrado
        ttk.Label(cifrado_frame, text="Texto cifrado (Hexadecimal):").grid(row=3, column=0, sticky="w")
        self.texto_cifrado = scrolledtext.ScrolledText(
            cifrado_frame, height=4, width=60, 
            wrap=tk.WORD, font=('Consolas', 10), bg='#f0f0f0'
        )
        self.texto_cifrado.grid(row=4, column=0, sticky="ew", pady=5)
        
        # Botón copiar
        btn_copiar_cifrado = ttk.Button(
            cifrado_frame, text="📋 Copiar", 
            command=lambda: self.copiar_texto(self.texto_cifrado)
        )
        btn_copiar_cifrado.grid(row=5, column=0, pady=2)
    
    def _crear_seccion_descifrado(self, parent):
        """Crea la sección de descifrado con sus controles"""
        descifrado_frame = ttk.LabelFrame(parent, text="Descifrado", padding="10")
        descifrado_frame.grid(row=2, column=0, sticky="ew", pady=5)
        descifrado_frame.columnconfigure(0, weight=1)
        
        # Label y campo de texto hexadecimal
        ttk.Label(descifrado_frame, text="Texto cifrado (Hexadecimal):").grid(row=0, column=0, sticky="w")
        self.texto_hex = scrolledtext.ScrolledText(
            descifrado_frame, height=4, width=60, 
            wrap=tk.WORD, font=('Consolas', 10)
        )
        self.texto_hex.grid(row=1, column=0, sticky="ew", pady=5)
        
        # Botón descifrar
        btn_descifrar = ttk.Button(descifrado_frame, text="🔓 Descifrar", command=self.descifrar_texto)
        btn_descifrar.grid(row=2, column=0, pady=5)
        
        # Label y campo de texto descifrado
        ttk.Label(descifrado_frame, text="Texto descifrado:").grid(row=3, column=0, sticky="w")
        self.texto_descifrado = scrolledtext.ScrolledText(
            descifrado_frame, height=4, width=60, 
            wrap=tk.WORD, font=('Consolas', 10), bg='#f0f0f0'
        )
        self.texto_descifrado.grid(row=4, column=0, sticky="ew", pady=5)
        
        # Botón copiar
        btn_copiar_descifrado = ttk.Button(
            descifrado_frame, text="📋 Copiar", 
            command=lambda: self.copiar_texto(self.texto_descifrado)
        )
        btn_copiar_descifrado.grid(row=5, column=0, pady=2)
    
    def _crear_botones_control(self, parent):
        """Crea los botones de control general"""
        btn_limpiar = ttk.Button(parent, text="🗑️ Limpiar todo", command=self.limpiar_todo)
        btn_limpiar.grid(row=3, column=0, pady=10)
    
    def _crear_info(self, parent):
        """Crea la etiqueta de información al pie"""
        info_label = ttk.Label(
            parent, 
            text="Mini-SPN con Sustitución y Permutación | Bloques de 16 bits",
            font=('Arial', 8), foreground='gray'
        )
        info_label.grid(row=4, column=0, pady=5)
    
    # --- Métodos de acción ---
    
    def cifrar_texto(self):
        """Cifra el texto ingresado por el usuario"""
        try:
            texto = self.texto_plano.get("1.0", tk.END).strip()
            if not texto:
                messagebox.showwarning("Advertencia", "Por favor ingresa un texto a cifrar")
                return
            
            # Cifrar usando el motor de cifrado
            cipher = encrypt_name(texto, ROUND_KEYS)
            hex_result = cipher.hex()
            
            # Mostrar resultado
            self.texto_cifrado.delete("1.0", tk.END)
            self.texto_cifrado.insert("1.0", hex_result)
            
            messagebox.showinfo("Éxito", "¡Texto cifrado correctamente!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al cifrar: {str(e)}")
    
    def descifrar_texto(self):
        """Descifra el texto hexadecimal ingresado por el usuario"""
        try:
            hex_texto = self.texto_hex.get("1.0", tk.END).strip()
            if not hex_texto:
                messagebox.showwarning("Advertencia", "Por favor ingresa un texto hexadecimal a descifrar")
                return
            
            # Remover espacios y saltos de línea
            hex_texto = hex_texto.replace(" ", "").replace("\n", "")
            
            # Descifrar usando el motor de cifrado
            cipher_bytes = bytes.fromhex(hex_texto)
            texto_descifrado = decrypt_name(cipher_bytes, ROUND_KEYS)
            
            if texto_descifrado is None:
                messagebox.showerror("Error", "No se pudo descifrar el texto correctamente")
                return
            
            # Mostrar resultado
            self.texto_descifrado.delete("1.0", tk.END)
            self.texto_descifrado.insert("1.0", texto_descifrado)
            
            messagebox.showinfo("Éxito", "¡Texto descifrado correctamente!")
            
        except ValueError:
            messagebox.showerror("Error", "El texto hexadecimal no es válido")
        except Exception as e:
            messagebox.showerror("Error", f"Error al descifrar: {str(e)}")
    
    def copiar_texto(self, text_widget):
        """Copia el contenido de un widget de texto al portapapeles"""
        texto = text_widget.get("1.0", tk.END).strip()
        if texto:
            self.root.clipboard_clear()
            self.root.clipboard_append(texto)
            messagebox.showinfo("Copiado", "Texto copiado al portapapeles")
        else:
            messagebox.showwarning("Advertencia", "No hay texto para copiar")
    
    def limpiar_todo(self):
        """Limpia todos los campos de texto de la aplicación"""
        self.texto_plano.delete("1.0", tk.END)
        self.texto_cifrado.delete("1.0", tk.END)
        self.texto_hex.delete("1.0", tk.END)
        self.texto_descifrado.delete("1.0", tk.END)
