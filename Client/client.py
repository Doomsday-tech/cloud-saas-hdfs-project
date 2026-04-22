import os
from cryptography.fernet import Fernet

# Same nodes
NODES = [
    "../Storage/node1",
    "../Storage/node2",
    "../Storage/node3"
]

def load_key():
    return open("../Server/key.key", "rb").read()

def merge_and_download(file_name):
    key = load_key()
    cipher = Fernet(key)

    chunks = []
    chunk_index = 0

    while True:
        found = False

        for node in NODES:
            chunk_file = os.path.join(node, f"{file_name}_chunk{chunk_index}")

            if os.path.exists(chunk_file):
                with open(chunk_file, "rb") as cf:
                    encrypted_data = cf.read()
                    decrypted_data = cipher.decrypt(encrypted_data)
                    chunks.append(decrypted_data)

                found = True
                break

        if not found:
            break

        chunk_index += 1

    # Merge all chunks
    output_file = f"downloaded_{file_name}"

    with open(output_file, "wb") as f:
        for chunk in chunks:
            f.write(chunk)

    print(f"File reconstructed as {output_file}")


# Run
if __name__ == "__main__":
    file_name = input("Enter original file name: ")
    merge_and_download(file_name)