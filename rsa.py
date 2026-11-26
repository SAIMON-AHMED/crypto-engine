from primes import is_prime

class InvalidKeyError(Exception):
    pass



def extended_gcd(a, b):
    if b == 0:
        return (a, 1, 0)
    
    (gcd, x, y) = extended_gcd(b, a % b)
    new_x = y
    new_y = x - (a//b) * y

    return (gcd, new_x, new_y)

def mod_inverse(e, phi):
    (g, d, y) = extended_gcd(e, phi)
    if g != 1:
        raise InvalidKeyError("Modular inverse doesn't exist for these keys as they are not coprime")
    
    return d % phi

def generate_keypair(p, q, e=None):
    if (is_prime(p) and is_prime(q)) and p !=  q:
        n = p * q
        phi_n = (p - 1) * (q - 1)
        if e is None:
            if phi_n > 65537:
                e = 65537
            else:
                for i in range(3, phi_n, 2):
                    if extended_gcd(i, phi_n)[0] == 1:
                        e = i
                        break

        d = mod_inverse(e, phi_n)
        public_key = (e, n)
        private_key = (d, n)
        return (public_key, private_key)
    raise InvalidKeyError("p and q must be distinct prime numbers.")

def encrypt(message: str, public_key: tuple) -> list:
    ciphertext = []
    (e, n) = public_key

    for ch in message:
        m = ord(ch)
        if m >= n:
            raise InvalidKeyError(f"Modulus n is too small for the character, {ch}")
        c = pow(m, e, n)
        ciphertext.append(c)

    
    return ciphertext

def decrypt(ciphertext: list, private_key: tuple) -> str:
    (d, n) = private_key
    decrypt_msg = []

    for c in ciphertext:
        m = pow(c, d, n)
        decrypt_msg.append(chr(m))

    return "".join(decrypt_msg)
