# 🔐 Explicación Técnica: Cifrador Mini-SPN

## 📚 Índice
1. [Introducción](#introducción)
2. [¿Qué es un SPN?](#qué-es-un-spn)
3. [Conceptos Fundamentales](#conceptos-fundamentales)
4. [Componentes del Cifrador](#componentes-del-cifrador)
5. [Proceso de Cifrado Paso a Paso](#proceso-de-cifrado-paso-a-paso)
6. [Proceso de Descifrado Paso a Paso](#proceso-de-descifrado-paso-a-paso)
7. [Ejemplo Práctico](#ejemplo-práctico)
8. [Arquitectura del Código](#arquitectura-del-código)
9. [Conclusiones](#conclusiones)

---

## 🎯 Introducción

### ¿Qué vamos a aprender?

En esta presentación aprenderemos cómo funciona un **cifrador de bloques** usando técnicas de:
- **Sustitución**: Cambiar valores por otros según una tabla
- **Permutación**: Reordenar la posición de los elementos

Este es el mismo principio que usan cifradores profesionales como **AES** (Advanced Encryption Standard), pero simplificado para fines educativos.

### ¿Por qué es importante?

La criptografía protege:
- 🔒 Nuestras contraseñas
- 💳 Transacciones bancarias
- 📱 Mensajes de WhatsApp
- 🌐 Navegación web (HTTPS)

---

## 🧩 ¿Qué es un SPN?

### Substitution-Permutation Network (Red de Sustitución-Permutación)

Un **SPN** es un método de cifrado que combina dos operaciones matemáticas:

```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│ SUSTITUCIÓN │  →   │ PERMUTACIÓN  │  →   │ MEZCLA CON  │
│   (S-Box)   │      │   (P-Box)    │      │    CLAVE    │
└─────────────┘      └──────────────┘      └─────────────┘
```

Estas operaciones se repiten varias veces (rondas) para hacer el cifrado más seguro.

### Analogía del mundo real

Imagina que tienes un mensaje secreto:

1. **Sustitución**: Es como un código secreto donde cada letra se reemplaza por otra
   - Ejemplo: A→Z, B→Y, C→X
   
2. **Permutación**: Es como barajar las letras cambiando su orden
   - Ejemplo: "HOLA" → "LAOH"

---

## 📖 Conceptos Fundamentales

### 1. ¿Qué es un Nibble?

- Un **nibble** = 4 bits
- Un **byte** = 8 bits = 2 nibbles

```
Byte: 1 0 1 1 0 1 0 0
      └─nibble─┘└─nibble─┘
         B         4
```

### 2. ¿Qué es un Bloque?

- Nuestro cifrador trabaja con bloques de **16 bits** (2 bytes)
- Cada bloque contiene **4 nibbles**

```
Bloque de 16 bits:
┌────────┬────────┬────────┬────────┐
│Nibble 0│Nibble 1│Nibble 2│Nibble 3│
│  4bits │  4bits │  4bits │  4bits │
└────────┴────────┴────────┴────────┘
```

### 3. Hexadecimal (base 16)

El sistema hexadecimal representa valores de 0 a 15:

| Decimal | Binario | Hexadecimal |
|---------|---------|-------------|
| 0       | 0000    | 0           |
| 1       | 0001    | 1           |
| ...     | ...     | ...         |
| 10      | 1010    | A           |
| 11      | 1011    | B           |
| 12      | 1100    | C           |
| 13      | 1101    | D           |
| 14      | 1110    | E           |
| 15      | 1111    | F           |

---

## 🔧 Componentes del Cifrador

### 1. S-Box (Caja de Sustitución)

**Propósito**: Confundir los datos reemplazando cada nibble por otro valor.

```python
SBOX = [0xE, 0x4, 0xD, 0x1, 0x2, 0xF, 0xB, 0x8, 
        0x3, 0xA, 0x6, 0xC, 0x5, 0x9, 0x0, 0x7]
```

**¿Cómo funciona?**

| Entrada | Salida |
|---------|--------|
| 0       | E      |
| 1       | 4      |
| 2       | D      |
| 3       | 1      |
| ...     | ...    |

**Ejemplo visual**:
```
Nibble de entrada: 5  →  S-Box[5]  →  Salida: F
```

### 2. P-Box (Caja de Permutación)

**Propósito**: Difundir los cambios reordenando las posiciones.

```python
PBOX = [2, 0, 3, 1]
```

**¿Cómo funciona?**

```
Posiciones originales:  [N0, N1, N2, N3]
                          ↓   ↓   ↓   ↓
Posiciones después:     [N2, N0, N3, N1]
```

**Ejemplo visual**:
```
Antes:  [A, B, C, D]
         ↓  ↓  ↓  ↓
Después:[C, A, D, B]
```

### 3. Claves de Ronda

```python
ROUND_KEYS = [0x3A94, 0xF3C1, 0xA56F, 0x0123]
```

- Tenemos **4 claves** de 16 bits cada una
- Se usan para "mezclar" el texto en cada ronda
- Operación: **XOR** (O Exclusiva)

**¿Qué es XOR?**

| Bit A | Bit B | A XOR B |
|-------|-------|---------|
| 0     | 0     | 0       |
| 0     | 1     | 1       |
| 1     | 0     | 1       |
| 1     | 1     | 0       |

**Propiedad importante**: Si `A XOR B = C`, entonces `C XOR B = A` (reversible)

---

## 🔒 Proceso de Cifrado Paso a Paso

### Diagrama General

```
┌──────────────┐
│ Texto Plano  │ "Hola"
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Convertir a  │ [0x48, 0x6F, 0x6C, 0x61]
│    Bytes     │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│  Dividir en  │ [0x48,0x6F] | [0x6C,0x61]
│   Bloques    │  Bloque 1   |  Bloque 2
└──────┬───────┘
       │
       ▼
┌──────────────────────────────────────┐
│     CIFRAR CADA BLOQUE (16 bits)     │
├──────────────────────────────────────┤
│  1. XOR con Clave 0                  │
│  2. Ronda 1: S-Box → P-Box → XOR K1  │
│  3. Ronda 2: S-Box → P-Box → XOR K2  │
│  4. Ronda 3: S-Box → P-Box → XOR K3  │
│  5. Ronda final: S-Box → XOR K3      │
└──────────────────────────────────────┘
       │
       ▼
┌──────────────┐
│   Resultado  │ Texto Cifrado (hex)
│  Hexadecimal │
└──────────────┘
```

### Paso 1: Preparación del Texto

**Entrada**: `"Ariel"`

```python
# Convertir a bytes UTF-8
texto = "Ariel"
bytes_texto = texto.encode('utf-8')  
# Resultado: [0x41, 0x72, 0x69, 0x65, 0x6C]
```

**Verificar longitud par**:
```python
# 5 bytes → impar → agregar padding
# Resultado final: [0x41, 0x72, 0x69, 0x65, 0x6C, 0x00]
```

### Paso 2: Dividir en Bloques

```
Bloques de 2 bytes (16 bits):
┌────────────┬────────────┬────────────┐
│  Bloque 1  │  Bloque 2  │  Bloque 3  │
│ 0x41, 0x72 │ 0x69, 0x65 │ 0x6C, 0x00 │
└────────────┴────────────┴────────────┘
```

### Paso 3: Cifrar Cada Bloque

**Ejemplo con Bloque 1**: `0x4172`

#### Estado Inicial
```
Bloque: 0x4172 = 0100 0001 0111 0010
Nibbles: [4, 1, 7, 2]
```

#### Ronda 0: XOR Inicial
```
Estado:   0x4172
XOR       0x3A94  (Clave 0)
──────────────────
Resultado: 0x7BE6 = [7, B, E, 6]
```

#### Ronda 1: S-Box
```
Entrada:  [7, B, E, 6]
          ↓  ↓  ↓  ↓
S-Box:    [8, 6, 7, C]  ← Consultar tabla SBOX
```

#### Ronda 1: P-Box
```
Entrada:   [8, 6, 7, C]
Posición:  [0, 1, 2, 3]
           ↓  ↓  ↓  ↓
P-Box:     [7, 8, C, 6]  ← Reordenar según PBOX
```

#### Ronda 1: XOR con Clave
```
Estado:   0x78C6
XOR       0xF3C1  (Clave 1)
──────────────────
Resultado: 0x8B07
```

**Se repiten las rondas 2 y 3...**

#### Ronda Final: Solo S-Box + XOR
```
S-Box → XOR con última clave
```

**Resultado final del Bloque 1**: `0xXXXX` (valor cifrado)

### Paso 4: Concatenar Resultados

```
Bloques cifrados: [Bloque1_cifrado, Bloque2_cifrado, Bloque3_cifrado]
Convertir a hexadecimal: "a5b3c7d2e9f1..."
```

---

## 🔓 Proceso de Descifrado Paso a Paso

### Concepto Clave

El descifrado es el **proceso inverso** del cifrado:

```
CIFRADO:   Texto → [S-Box → P-Box → XOR] → Cifrado
DESCIFRADO: Cifrado → [XOR → P-Box⁻¹ → S-Box⁻¹] → Texto
```

### Operaciones Inversas

#### 1. S-Box Inversa

```python
# Si SBOX[3] = 1, entonces INV_SBOX[1] = 3
INV_SBOX = [14, 3, 4, 8, 1, 12, 10, 15, 7, 13, 9, 6, 11, 2, 0, 5]
```

#### 2. P-Box Inversa

```python
# Si PBOX = [2, 0, 3, 1]
# Entonces INV_PBOX = [1, 3, 0, 2]
```

### Proceso Completo

```
┌──────────────┐
│Texto Cifrado │ (hexadecimal)
│  (hex input) │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│  Convertir   │ bytes.fromhex()
│   a Bytes    │
└──────┬───────┘
       │
       ▼
┌──────────────────────────────────────┐
│   DESCIFRAR CADA BLOQUE (16 bits)    │
├──────────────────────────────────────┤
│  1. XOR con última clave             │
│  2. S-Box⁻¹                          │
│  3. Ronda inv: XOR → P-Box⁻¹ → S-Box⁻¹│
│  4. ... repetir rondas inversas      │
│  5. XOR con primera clave            │
└──────────────────────────────────────┘
       │
       ▼
┌──────────────┐
│  Quitar      │ Remover padding (0x00)
│  Padding     │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│Texto Original│ "Ariel"
└──────────────┘
```

---

## 💡 Ejemplo Práctico Completo

### Cifrar "Hi"

#### Paso 1: Preparación
```
Texto: "Hi"
Bytes: [0x48, 0x69]  ← 'H' = 0x48, 'i' = 0x69
Bloques: 1 bloque de 16 bits
```

#### Paso 2: Representación en Nibbles
```
0x48 = 0100 1000 → Nibbles: [4, 8]
0x69 = 0110 1001 → Nibbles: [6, 9]
Bloque completo: [4, 8, 6, 9]
```

#### Paso 3: Proceso de Cifrado

**Ronda Inicial (XOR con K0 = 0x3A94)**
```
  0x4869
⊕ 0x3A94
─────────
  0x72FD  → Nibbles: [7, 2, F, D]
```

**Ronda 1: Sustitución**
```
Nibbles: [7, 2, F, D]
S-Box:   [8, D, 7, 2]
```

**Ronda 1: Permutación**
```
Antes: [8, D, 7, 2]  posiciones [0,1,2,3]
PBOX:  [2, 0, 3, 1]  ← nueva posición
Después: [7, 8, 2, D]
```

**Ronda 1: XOR con K1**
```
  0x782D
⊕ 0xF3C1
─────────
  0x8BEC
```

*...continúan las rondas 2 y 3...*

**Resultado Final**: Por ejemplo `0xA7B3` (en hexadecimal)

#### Paso 4: Mostrar Resultado
```
Texto original: "Hi"
Texto cifrado:  "a7b3"
```

### Descifrar "a7b3"

```
Entrada: "a7b3"
Bytes: 0xA7B3
↓
Aplicar proceso inverso
↓
Resultado: [0x48, 0x69]
↓
Decodificar UTF-8
↓
Texto: "Hi" ✓
```

---

## 🏗️ Arquitectura del Código

### Estructura de Archivos

```
app_cifrado/
│
├── main.py              ← Punto de entrada
├── crypto_engine.py     ← Motor de cifrado
├── gui.py              ← Interfaz gráfica
└── README.md           ← Documentación
```

### Diagrama de Flujo del Sistema

```
┌─────────────────────────────────────────┐
│            main.py                      │
│  - Inicializa la aplicación             │
│  - Crea ventana principal               │
└────────────┬────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────┐
│            gui.py                       │
│  - Clase CifradoApp                     │
│  - Interfaz de usuario                  │
│  - Manejo de eventos                    │
└────────────┬────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────┐
│        crypto_engine.py                 │
│  - Tablas S-Box, P-Box                  │
│  - Funciones de cifrado                 │
│  - Funciones de descifrado              │
│  - Conversión de datos                  │
└─────────────────────────────────────────┘
```

### Responsabilidades

#### 1. `main.py` - Controlador Principal
```python
- Crear ventana Tkinter
- Instanciar aplicación
- Iniciar loop de eventos
```

#### 2. `gui.py` - Capa de Presentación
```python
- Crear interfaz visual
- Capturar entrada del usuario
- Mostrar resultados
- Validar datos
- Mostrar mensajes de error/éxito
```

#### 3. `crypto_engine.py` - Lógica de Negocio
```python
- Implementar algoritmos matemáticos
- Gestionar S-Box y P-Box
- Cifrar/descifrar bloques
- Manejar conversiones de datos
```

### Flujo de Datos

```
Usuario escribe "Hola"
        │
        ▼
    [gui.py]
cifrar_texto()
        │
        ▼
[crypto_engine.py]
encrypt_name("Hola", KEYS)
        │
        ├─► Convertir a bytes
        ├─► Dividir en bloques
        ├─► Cifrar cada bloque
        └─► Devolver bytes cifrados
        │
        ▼
    [gui.py]
Convierte a hex y muestra
        │
        ▼
Usuario ve: "a7b3c9d5..."
```

---

## 🎓 Conceptos de Seguridad

### ¿Por qué es seguro un SPN?

#### 1. Confusión (S-Box)
- Pequeños cambios en el texto plano → Grandes cambios en el cifrado
- Imposible predecir la salida sin conocer la S-Box

**Ejemplo**:
```
Entrada: 0x0001  Salida: 0xE4D1
Entrada: 0x0002  Salida: 0xE4DD  ← Muy diferente
```

#### 2. Difusión (P-Box)
- Un bit cambiado afecta muchos bits en la salida
- Propaga los cambios por todo el bloque

**Ejemplo**:
```
Sin permutación: Un cambio afecta 1 nibble
Con permutación: Un cambio afecta todos los nibbles
```

#### 3. Múltiples Rondas
- Cada ronda aumenta la complejidad
- 4 rondas hacen muy difícil revertir sin las claves

### Limitaciones de este Cifrador

⚠️ **Este es un cifrador EDUCATIVO, NO usar en producción**

| Aspecto | Problema | Solución Profesional |
|---------|----------|---------------------|
| Tamaño de bloque | 16 bits (muy pequeño) | AES usa 128 bits |
| Claves | Hardcodeadas | Derivación de claves (KDF) |
| Modo de operación | ECB (inseguro) | CBC, GCM, etc. |
| Autenticación | No tiene | HMAC, GCM tags |
| IV | No usa | Vector de inicialización aleatorio |

---

## 🔍 Comparación con AES

### Similitudes

| Aspecto | Mini-SPN | AES |
|---------|----------|-----|
| Tipo | SPN | SPN |
| S-Box | ✓ | ✓ |
| Permutación | Simple P-Box | ShiftRows + MixColumns |
| Rondas | 4 | 10/12/14 |
| XOR con clave | ✓ | ✓ |

### Diferencias

| Aspecto | Mini-SPN | AES |
|---------|----------|-----|
| Tamaño de bloque | 16 bits | 128 bits |
| Tamaño de clave | 16 bits | 128/192/256 bits |
| S-Box | 16 entradas | 256 entradas |
| Complejidad | Educativa | Militar/Empresarial |
| Seguridad | Baja | Muy Alta |

---

## 📊 Visualización del Proceso

### Tabla de Estados (Ejemplo "AB")

| Paso | Operación | Entrada (hex) | Salida (hex) |
|------|-----------|---------------|--------------|
| 0 | Texto plano | 4142 | 4142 |
| 1 | XOR K0 | 4142 ⊕ 3A94 | 7BD6 |
| 2 | S-Box | 7BD6 | 8C27 |
| 3 | P-Box | 8C27 | 2C87 |
| 4 | XOR K1 | 2C87 ⊕ F3C1 | DF46 |
| ... | ... | ... | ... |
| Final | Resultado | | **XXXX** |

### Representación Visual de una Ronda

```
┌─────────────────────────────────────────────┐
│              RONDA COMPLETA                 │
├─────────────────────────────────────────────┤
│                                             │
│  Entrada: [7, B, D, 6]                     │
│                                             │
│  ┌──────────────┐                          │
│  │   S-BOX      │  → [8, 6, 2, C]         │
│  └──────────────┘                          │
│         ↓                                   │
│  ┌──────────────┐                          │
│  │   P-BOX      │  → [2, 8, C, 6]         │
│  └──────────────┘                          │
│         ↓                                   │
│  ┌──────────────┐                          │
│  │  XOR CLAVE   │  → [X, X, X, X]         │
│  └──────────────┘                          │
│                                             │
│  Salida: Estado para siguiente ronda       │
│                                             │
└─────────────────────────────────────────────┘
```

---

## 🧪 Probando el Código

### Test 1: Cifrado Simple

```python
from crypto_engine import encrypt_name, decrypt_name, ROUND_KEYS

# Cifrar
texto = "Hola"
cifrado = encrypt_name(texto, ROUND_KEYS)
print(f"Cifrado: {cifrado.hex()}")

# Descifrar
recuperado = decrypt_name(cifrado, ROUND_KEYS)
print(f"Descifrado: {recuperado}")

# Verificar
assert texto == recuperado  # ✓ Debe ser True
```

### Test 2: Diferentes Textos

```python
textos = ["A", "AB", "ABC", "Hola Mundo", "🔐"]

for texto in textos:
    cifrado = encrypt_name(texto, ROUND_KEYS)
    recuperado = decrypt_name(cifrado, ROUND_KEYS)
    print(f"{texto} → {cifrado.hex()} → {recuperado} ✓")
```

### Test 3: Mismo Texto, Mismo Resultado

```python
texto = "Python"

# Cifrar varias veces
c1 = encrypt_name(texto, ROUND_KEYS)
c2 = encrypt_name(texto, ROUND_KEYS)
c3 = encrypt_name(texto, ROUND_KEYS)

# Siempre debe dar el mismo resultado
assert c1 == c2 == c3  # ✓
```

---

## 💡 Conclusiones

### Lo que aprendimos

✅ **Conceptos de Criptografía**
- Sustitución y Permutación
- Cifrado de bloques
- Redes SPN

✅ **Implementación Práctica**
- Cómo programar un cifrador
- Estructura modular del código
- Interfaz gráfica con Python

✅ **Seguridad Informática**
- Por qué es importante cifrar
- Limitaciones de cifradores simples
- Diferencias con sistemas profesionales

### Aplicaciones en el Mundo Real

🌐 **Dónde se usa esto:**
- **HTTPS**: Cifra comunicaciones web
- **WhatsApp**: Cifrado de extremo a extremo
- **Bancos**: Protección de transacciones
- **VPN**: Túneles cifrados
- **Contraseñas**: Hash y cifrado

### Próximos Pasos

Para seguir aprendiendo:
1. Estudiar **AES** (Advanced Encryption Standard)
2. Aprender sobre **cifrado asimétrico** (RSA)
3. Investigar **funciones hash** (SHA-256)
4. Comprender **certificados digitales**
5. Practicar con **frameworks de seguridad**

---

## 📚 Recursos Adicionales

### Libros Recomendados
- "Introduction to Modern Cryptography" - Katz & Lindell
- "Applied Cryptography" - Bruce Schneier
- "The Code Book" - Simon Singh

### Cursos Online
- Coursera: Cryptography I (Stanford)
- edX: Cybersecurity Fundamentals
- YouTube: Computerphile (videos de criptografía)

### Herramientas
- CyberChef: Análisis de cifrados
- OpenSSL: Biblioteca de criptografía
- PyCryptodome: Python crypto library

---

## ❓ Preguntas Frecuentes

### ¿Por qué 16 bits y no más?

Para que sea **fácil de entender y visualizar**. Un cifrador real como AES usa 128 bits (¡16 bytes!), lo que sería muy complejo para aprender.

### ¿Se puede romper este cifrador?

**Sí, fácilmente.** Con solo 16 bits, hay solo 65,536 combinaciones posibles. Un atacante podría probar todas en segundos (fuerza bruta).

### ¿Por qué usar XOR?

XOR es **perfectamente reversible**: Si `A ⊕ B = C`, entonces `C ⊕ B = A`. Además, es muy rápido computacionalmente.

### ¿Qué pasa si cambio las claves?

Obtendrás un cifrado **completamente diferente**. Las claves son el secreto que solo tú y el receptor deben conocer.

### ¿Puedo usar esto para proteger mis datos?

**NO.** Este es un proyecto educativo. Para datos reales usa:
- `cryptography` library en Python
- AES-256-GCM
- Bibliotecas auditadas y probadas

---

## 🎯 Resumen Final

### En 3 puntos clave:

1. **SPN combina Sustitución + Permutación + XOR** para crear confusión y difusión

2. **El proceso se repite en múltiples rondas** para aumentar la seguridad

3. **Es reversible usando operaciones inversas** si tienes las claves correctas

### La fórmula mágica:

```
SEGURIDAD = Confusión (S-Box) + Difusión (P-Box) + Múltiples Rondas + Claves Secretas
```

### Mensaje final:

🔐 La criptografía es la base de la seguridad digital moderna. Este proyecto es solo el comienzo de un mundo fascinante donde las matemáticas protegen nuestra privacidad y seguridad en el mundo digital.

---

**¡Gracias por aprender con nosotros!** 🚀

*Proyecto educativo - Mini-SPN Cifrador*  
*Implementación en Python con Tkinter*
