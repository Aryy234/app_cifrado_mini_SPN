"""
crypto_engine.py
Motor de cifrado Mini-SPN (Substitution-Permutation Network)
Responsabilidad: Implementar los algoritmos de cifrado y descifrado
"""

# Tablas de Sustitución y Permutación
SBOX = [0xE, 0x4, 0xD, 0x1, 0x2, 0xF, 0xB, 0x8, 0x3, 0xA, 0x6, 0xC, 0x5, 0x9, 0x0, 0x7]
INV_SBOX = [SBOX.index(i) for i in range(16)]
PBOX = [2, 0, 3, 1]          # permutación de nibbles
INV_PBOX = [PBOX.index(i) for i in range(4)]

# Claves de ejemplo (16-bit cada una). En un cifrado real derive claves con KDF/expansión.
ROUND_KEYS = [0x3A94, 0xF3C1, 0xA56F, 0x0123]


def int_to_nibbles(x):
    """Convierte un entero de 16 bits en 4 nibbles (4 bits cada uno)"""
    return [(x >> 12) & 0xF, (x >> 8) & 0xF, (x >> 4) & 0xF, x & 0xF]


def nibbles_to_int(n):
    """Convierte 4 nibbles en un entero de 16 bits"""
    return (n[0] << 12) | (n[1] << 8) | (n[2] << 4) | n[3]


def sub_nibbles(state_int, sbox):
    """Aplica sustitución usando S-Box a cada nibble"""
    n = int_to_nibbles(state_int)
    n = [sbox[x] for x in n]
    return nibbles_to_int(n)


def permute_nibbles(state_int, pbox):
    """Aplica permutación reordenando los nibbles según P-Box"""
    n = int_to_nibbles(state_int)
    out = [None]*4
    for i in range(4):
        out[i] = n[pbox[i]]
    return nibbles_to_int(out)


def encrypt_block(block_bytes, round_keys):
    """
    Cifra un bloque de 2 bytes (16 bits) usando Mini-SPN
    
    Args:
        block_bytes: bytes de longitud 2
        round_keys: lista de claves de ronda
    
    Returns:
        bytes cifrados (2 bytes)
    """
    # Convertir bytes a entero de 16 bits
    state = (block_bytes[0] << 8) | block_bytes[1]
    
    # XOR inicial con primera clave de ronda
    state ^= round_keys[0]
    
    # Rondas intermedias: Sustitución -> Permutación -> XOR
    R = len(round_keys) - 1
    for r in range(1, R):
        state = sub_nibbles(state, SBOX)
        state = permute_nibbles(state, PBOX)
        state ^= round_keys[r]
    
    # Ronda final: Solo Sustitución -> XOR
    state = sub_nibbles(state, SBOX)
    state ^= round_keys[R]
    
    # Convertir de vuelta a bytes
    return bytes([(state >> 8) & 0xFF, state & 0xFF])


def decrypt_block(block_bytes, round_keys):
    """
    Descifra un bloque de 2 bytes (16 bits) usando Mini-SPN inverso
    
    Args:
        block_bytes: bytes cifrados de longitud 2
        round_keys: lista de claves de ronda
    
    Returns:
        bytes descifrados (2 bytes)
    """
    # Convertir bytes a entero de 16 bits
    state = (block_bytes[0] << 8) | block_bytes[1]
    
    # XOR con última clave de ronda
    state ^= round_keys[-1]
    
    # Sustitución inversa
    state = sub_nibbles(state, INV_SBOX)
    
    # Rondas inversas: XOR -> Permutación inversa -> Sustitución inversa
    R = len(round_keys) - 1
    for r in range(R-1, 0, -1):
        state ^= round_keys[r]
        state = permute_nibbles(state, INV_PBOX)
        state = sub_nibbles(state, INV_SBOX)
    
    # XOR con primera clave de ronda
    state ^= round_keys[0]
    
    # Convertir de vuelta a bytes
    return bytes([(state >> 8) & 0xFF, state & 0xFF])


def encrypt_name(name: str, round_keys):
    """
    Cifra una cadena de texto completa
    
    Args:
        name: texto a cifrar
        round_keys: lista de claves de ronda
    
    Returns:
        bytes cifrados
    """
    data = name.encode('utf-8')  # asumimos ASCII/UTF-8 simple
    
    # padding con null bytes para que la longitud sea múltiplo de 2
    if len(data) % 2 == 1:
        data += b'\x00'
    
    out = bytearray()
    # Cifrar cada bloque de 2 bytes
    for i in range(0, len(data), 2):
        out.extend(encrypt_block(data[i:i+2], round_keys))
    
    return bytes(out)


def decrypt_name(cipher_bytes: bytes, round_keys):
    """
    Descifra bytes cifrados a texto original
    
    Args:
        cipher_bytes: bytes cifrados
        round_keys: lista de claves de ronda
    
    Returns:
        texto descifrado o None si falla
    """
    out = bytearray()
    # Descifrar cada bloque de 2 bytes
    for i in range(0, len(cipher_bytes), 2):
        out.extend(decrypt_block(cipher_bytes[i:i+2], round_keys))
    
    # quitar padding null al final
    if out and out[-1] == 0:
        out = out[:-1]
    
    try:
        return out.decode('utf-8')
    except UnicodeDecodeError:
        return None
