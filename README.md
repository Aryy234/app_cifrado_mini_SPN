# 🔐 Mini-SPN Cifrador/Descifrador

Aplicación de cifrado basada en **Mini-SPN (Substitution-Permutation Network)** con interfaz gráfica.

## 📋 Descripción

Este proyecto implementa un cifrador educativo que utiliza:
- **Sustitución (S-Box)**: Reemplaza cada nibble por otro valor
- **Permutación (P-Box)**: Reordena la posición de los nibbles
- **Cifrado por bloques**: Opera sobre bloques de 16 bits (2 bytes)

## 🗂️ Estructura del Proyecto

```
app_cifrado/
│
├── main.py           # Punto de entrada de la aplicación
├── crypto_engine.py  # Motor de cifrado/descifrado (algoritmos)
├── gui.py           # Interfaz gráfica de usuario
└── README.md        # Este archivo
```

### Responsabilidades de cada archivo:

#### `crypto_engine.py`
- Define las tablas S-Box, P-Box y sus inversas
- Implementa las operaciones de sustitución y permutación
- Funciones de cifrado/descifrado de bloques
- Funciones de cifrado/descifrado de texto completo

#### `gui.py`
- Clase `CifradoApp` que maneja toda la interfaz gráfica
- Métodos para crear y organizar widgets
- Gestión de eventos (botones, campos de texto)
- Validación de entrada del usuario
- Mensajes de error y confirmación

#### `main.py`
- Inicializa la aplicación Tkinter
- Punto de entrada del programa

## 🚀 Uso

### Ejecutar la aplicación:
```bash
python main.py
```

### Cifrar un texto:
1. Escribe el texto en el campo "Texto a cifrar"
2. Presiona el botón "🔒 Cifrar"
3. El resultado aparecerá en formato hexadecimal
4. Opcionalmente, copia el resultado con "📋 Copiar"

### Descifrar un texto:
1. Pega el texto hexadecimal en el campo "Texto cifrado"
2. Presiona el botón "🔓 Descifrar"
3. El texto original aparecerá en "Texto descifrado"

## 🔑 Características Técnicas

- **Tamaño de bloque**: 16 bits (2 bytes)
- **Número de rondas**: 4 (configurables mediante `ROUND_KEYS`)
- **Claves de ronda**: 4 claves de 16 bits cada una
- **Codificación**: UTF-8
- **Padding**: Null bytes cuando es necesario

## ⚠️ Nota Importante

Este es un **cifrador educativo** diseñado para demostrar los conceptos de sustitución y permutación. **NO debe usarse para cifrado real en producción**, ya que:
- Bloques muy pequeños (16 bits)
- Claves no derivadas de forma segura
- Sin gestión de vectores de inicialización (IV)
- Sin autenticación de mensajes

## 🎓 Propósito Académico

Ideal para:
- Comprender cómo funcionan los cifradores de bloques
- Aprender sobre redes de sustitución-permutación
- Demostrar conceptos de criptografía simétrica
- Proyectos educativos de seguridad informática

## 📦 Requisitos

- Python 3.7+
- Tkinter (incluido con Python en Windows)

## 📄 Licencia

Proyecto educativo - Uso libre para fines académicos
