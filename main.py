import hashlib
import json
import os

BASELINE_FILE = "baseline.json"


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(8192):
            sha256.update(chunk)

    return sha256.hexdigest()


def create_baseline(file_path):
    file_hash = calculate_hash(file_path)

    baseline = {
        file_path: file_hash
    }

    with open(BASELINE_FILE, "w") as f:
        json.dump(baseline, f, indent=4)

    print("[+] Baseline created successfully.")
    print(f"[+] Stored hash: {file_hash}")


def check_integrity(file_path):
    if not os.path.exists(BASELINE_FILE):
        print("[-] baseline.json not found.")
        return

    with open(BASELINE_FILE, "r") as f:
        baseline = json.load(f)

    current_hash = calculate_hash(file_path)

    saved_hash = baseline.get(file_path)

    print(f"\nCurrent hash: {current_hash}")
    print(f"Saved hash:   {saved_hash}\n")

    if current_hash == saved_hash:
        print("[+] Integrity check PASSED.")
    else:
        print("[-] Integrity check FAILED.")
        print("[-] File has been modified.")


def main():
    file_path = "bank_statements.txt"

    print("1. Create baseline")
    print("2. Check integrity")

    choice = input("\nSelect option: ")

    if choice == "1":
        create_baseline(file_path)

    elif choice == "2":
        check_integrity(file_path)

    else:
        print("Invalid option.")


if __name__ == "__main__":
    main()