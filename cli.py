import os, time
from primes import generate_primes
from modular_ring import ModularRing
from rsa import generate_keypair, encrypt, decrypt, InvalidKeyError
from audit_logger import log_event

OUTPUT_DIR = "encrypted_output"

def main():
    public_key = None
    private_key = None

    print("These are the options.")
    print("1 => Generate Keypair:")
    print("2 => Encrypt Message to File:")
    print("3 => Decrypt File:")
    print("4 => Explore Primes / Modular Ring (Optional)")
    print("5 => Exit")

    
    while True:
        try:
            inp = int(input("Choose one: "))
            if  inp == 1:
                p = int(input("Enter first prime: "))
                q = int(input("Enter second prime: "))
                start = time.perf_counter()
                (public_key, private_key) = generate_keypair(p, q)
                print("Public and private key have been created.")
                duration_ms = time.perf_counter() - start
                log_event("KEYGEN", "Generated two primes", duration_ms * 1000)

            if inp == 2:    
                if public_key == None:
                    raise ValueError("Please generate the keys first.")
                
                msg = input("Enter a plaintext message: ")
                cipher = encrypt(msg, public_key)
                filename = input("Enter a file name")
                os.makedirs(OUTPUT_DIR, exist_ok=True)

                with open(os.path.join(OUTPUT_DIR, filename), "w", encoding='utf-8') as f:
                    f.write(" ".join(map(str, cipher)))

                print("Message has been saved.")
                log_event("ENCRYPT", "Encrypting message to file")

            if inp == 3:
                if private_key == None:
                    raise ValueError("Please generate the keys first.")
                if not os.path.exists(OUTPUT_DIR) or not os.listdir(OUTPUT_DIR):
                    raise ValueError("Please have your OUTPUT DIRECTORY")

                print(os.listdir(OUTPUT_DIR))
                filename = input("Enter the file name: ")
                with open(os.path.join(OUTPUT_DIR, filename), 'r', encoding='utf-8') as f:
                    content = f.read()
                    cipher = [int(x) for x in content.split()]
                    print(decrypt(cipher, private_key))
                log_event("DECRYPT", "Decrypted message")

            if inp == 4:
                k = int(input("How many primes want to see: "))
                gen = generate_primes()
                for _ in range(k):
                    print(next(gen))

            if inp == 5:
                log_event("EXIT", "Exited the program")
                break

        except (InvalidKeyError, ValueError, FileNotFoundError) as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()