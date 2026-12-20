import hashlib
from pathlib import Path


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def main():
    file_path = input("Enter the path of a file: ").strip().strip('"')

    try:
        path = Path(file_path)

        if not path.is_file():
            print("Error: File not found.")
            return

        file_hash = calculate_hash(path)

        print("\nFile:", path.name)
        print("SHA-256:", file_hash)

    except OSError as error:
        print("Unable to read file:", error)


if __name__ == "__main__":
    main()
