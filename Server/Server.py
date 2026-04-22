import os
from cryptography.fernet import Fernet

# Path to storage nodes
NODES = [
    "../Storage/node1",
    "../Storage/node2",
    "../Storage/node3"
]

CHUNK_SIZE = 1024  # 1KB chunks

# 🔐 Generate key ONLY if not exists
def load_or_create_key():
    key_path = "key.key"

    if os.path.exists(key_path):
        with open(key_path, "rb") as k:
            return k.read()
    else:
        key = Fernet.generate_key()
        with open(key_path, "wb") as k:
            k.write(key)
        return key


def split_and_store(file_path):
    file_name = os.path.basename(file_path)

    # Load encryption key
    key = load_or_create_key()
    cipher = Fernet(key)

    with open(file_path, "rb") as f:
        chunk_index = 0

        while True:
            chunk = f.read(CHUNK_SIZE)
            if not chunk:
                break

            # Select node (round robin)
            node = NODES[chunk_index % len(NODES)]

            # Create chunk file name
            chunk_file = os.path.join(node, f"{file_name}_chunk{chunk_index}")

            # 🔐 Encrypt and store
            encrypted_chunk = cipher.encrypt(chunk)

            with open(chunk_file, "wb") as cf:
                cf.write(encrypted_chunk)

            print(f"Stored chunk {chunk_index} in {node}")

            chunk_index += 1


# Run program
if __name__ == "__main__":
    file_path = input("Enter file path: ")
    split_and_store(file_path)