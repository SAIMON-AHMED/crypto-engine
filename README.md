# Cryptographic Prime Sieve & Modular Arithmetic CLI
*Pure-Python Number Theory, RSA Cryptosystem, Lazy Iterators, and Audited File I/O from Scratch*

A lightweight, dependency-free cryptographic engine and interactive command-line utility built entirely in pure Python. Implemented without external math or cryptography libraries, this project showcases number-theoretic algorithms, lazy prime generators, custom iterator protocols, RSA modular exponentiation, custom exception handling, and timestamped audit logging.

---

## 🌟 Key Highlights

- **Zero External Dependencies:** Built strictly using Python standard library modules (`math`, `os`, `time`, `datetime`).
- **Lazy Prime Generation (`yield`):** Infinite prime stream (`generate_primes()`) yielding primes on demand in $O(1)$ stream memory without preallocating large arrays.
- **Custom Iterator Protocol:** `ModularRing(n)` implements `__iter__()` and `__next__()` with `StopIteration` termination to traverse integer residue classes $\mathbb{Z}/n\mathbb{Z}$.
- **RSA Cryptosystem from Scratch:** Full implementation of the Extended Euclidean Algorithm (`extended_gcd`), modular multiplicative inverse (`mod_inverse`), keypair generation (`generate_keypair`), and fast modular exponentiation (`pow(m, e, n)`).
- **Unicode & ASCII Encoding:** Transforms arbitrary plaintext strings into numeric blocks via `ord()` and reconstructs them via `chr()`, enforcing modulus bounds ($m < n$) with custom `InvalidKeyError` exceptions.
- **Audited File I/O & CLI:** Organizes ciphertext files automatically under `encrypted_output/` using `os` and logs key-generation durations and session events to `logs/audit.log` using `datetime`.

---

## 📐 Mathematical Capabilities

### 1. Prime Sieve & Modular Rings (`primes.py`, `modular_ring.py`)
- **Primality Testing (`is_prime`):** Evaluates candidate integers via trial division up to $\lfloor\sqrt{n}\rfloor$.
- **Infinite Prime Generator (`generate_primes`):** Lazily yields the infinite sequence $2, 3, 5, 7, 11, \dots$ on demand.
- **Modular Ring (`ModularRing`):** Represents the finite ring $\mathbb{Z}/n\mathbb{Z} = \{0, 1, 2, \dots, n-1\}$ with positive modulus validation.

### 2. Number Theory & RSA Engine (`rsa.py`)
- **Extended Euclidean Algorithm (`extended_gcd`):** Solves Bézout's Identity recursively:
  $$a \cdot x + b \cdot y = \gcd(a, b)$$
- **Modular Inverse (`mod_inverse`):** Computes the private decryption exponent $d$ satisfying:
  $$e \cdot d \equiv 1 \pmod{\phi(n)}$$
  Raises `InvalidKeyError` if $\gcd(e, \phi(n)) \ne 1$.
- **Key Generation (`generate_keypair`):** Given distinct primes $p \ne q$:
  $$n = p \times q, \quad \phi(n) = (p - 1)(q - 1)$$
  Automatically selects $e = 65537$ (when $\phi(n) > 65537$) or the smallest odd coprime if $e$ is omitted.
- **Encryption & Decryption:**
  $$c \equiv m^e \pmod n, \qquad m \equiv c^d \pmod n$$

---

## 🚀 Quick Start & Usage Examples

### 1. Interactive CLI
Run the interactive terminal utility to generate keys, encrypt/decrypt files, and stream primes:
```bash
python cli.py
```

Menu options:
1. **Generate Keypair:** Enter two primes $p$ and $q$ (e.g. `61` and `53`), timed in milliseconds and logged to `logs/audit.log`.
2. **Encrypt Message to File:** Encrypts plaintext to `encrypted_output/<filename>` as space-separated ciphertext blocks.
3. **Decrypt File:** Lists files in `encrypted_output/`, decrypts the chosen file using the active private key, and prints the plaintext.
4. **Explore Primes:** Streams the first $k$ primes lazily from `generate_primes()`.
5. **Exit:** Logs session exit and terminates cleanly.

### 2. Programmatic API Usage
```python
from primes import generate_primes
from modular_ring import ModularRing
from rsa import generate_keypair, encrypt, decrypt, InvalidKeyError

# Stream the first 5 primes lazily
gen = generate_primes()
first_five = [next(gen) for _ in range(5)]  # [2, 3, 5, 7, 11]

# Iterate over Z/5Z
ring = list(ModularRing(5))                 # [0, 1, 2, 3, 4]

# Generate RSA keys and encrypt/decrypt text
public_key, private_key = generate_keypair(61, 53)
cipher = encrypt("Hello, Crypto Engine!", public_key)
plaintext = decrypt(cipher, private_key)
assert plaintext == "Hello, Crypto Engine!"
```

---

## 🏛️ Architecture & File Structure

```text
Crypto Engine/
│
├── primes.py             # is_prime() and infinite generate_primes() generator
├── modular_ring.py       # ModularRing custom iterator (__iter__, __next__)
├── rsa.py                # InvalidKeyError, extended_gcd, mod_inverse, keygen, encrypt/decrypt
├── audit_logger.py       # Timestamped audit logging to logs/audit.log
├── cli.py                # Interactive CLI orchestrating all modules
├── .gitignore            # Bytecode, logs, encrypted output, and IDE exclusions
└── README.md             # Project documentation and mathematical reference
```

---

## 🧪 Running Verification Tests

To verify all modules and end-to-end RSA round-trip behavior:

```bash
python -c "from primes import is_prime, generate_primes; from modular_ring import ModularRing; from rsa import generate_keypair, encrypt, decrypt, mod_inverse, InvalidKeyError; gen = generate_primes(); assert [next(gen) for _ in range(5)] == [2, 3, 5, 7, 11]; assert list(ModularRing(5)) == [0, 1, 2, 3, 4]; assert mod_inverse(7, 20) == 3; pub, priv = generate_keypair(61, 53); msg = 'Pure Python RSA!'; assert decrypt(encrypt(msg, pub), priv) == msg; print('All systems nominal!')"
```

---

## 📄 License
MIT License. Open for educational and portfolio demonstration.
