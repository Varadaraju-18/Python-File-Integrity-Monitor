import os
import hashlib
import json
from datetime import datetime
from colorama import Fore, init

# Initialize Colorama
init(autoreset=True)


# Calculate SHA-256 hash
def calculate_hash(filepath):
    sha256 = hashlib.sha256()

    try:
        with open(filepath, "rb") as file:

            while True:
                data = file.read(4096)

                if not data:
                    break

                sha256.update(data)

        return sha256.hexdigest()

    except Exception as e:
        print(Fore.RED + f"Error reading {filepath}: {e}")
        return None


# Recursive folder scan
def scan_folder(folder_path):

    hashes = {}

    try:

        for root, dirs, files in os.walk(folder_path):

            for filename in files:

                filepath = os.path.join(root, filename)

                relative_path = os.path.relpath(
                    filepath,
                    folder_path
                )

                hashes[relative_path] = calculate_hash(
                    filepath
                )

    except Exception as e:
        print(Fore.RED + f"Error: {e}")

    return hashes


# Save baseline
def save_hashes(hashes):

    with open("hashes.json", "w") as file:
        json.dump(
            hashes,
            file,
            indent=4
        )


# Load baseline
def load_hashes():

    try:

        with open("hashes.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return {}


# Write log
def write_log(message):

    current_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open("fim_log.txt", "a") as log_file:
        log_file.write(
            f"{current_time} {message}\n"
        )


# Compare hashes
def compare_hashes(
    old_hashes,
    new_hashes
):

    # Deleted files
    for file in old_hashes:

        if file not in new_hashes:

            print(
                Fore.RED +
                f"[DELETED]   {file}"
            )

            write_log(
                f"[DELETED]   {file}"
            )

    # Added / Modified / OK
    for file in new_hashes:

        if file not in old_hashes:

            print(
                Fore.BLUE +
                f"[ADDED]     {file}"
            )

            write_log(
                f"[ADDED]     {file}"
            )

        elif (
            old_hashes[file]
            !=
            new_hashes[file]
        ):

            print(
                Fore.YELLOW +
                f"[MODIFIED] {file}"
            )

            write_log(
                f"[MODIFIED] {file}"
            )

        else:

            print(
                Fore.GREEN +
                f"[OK]        {file}"
            )


# ---------------- MAIN ---------------- #

print(
    Fore.CYAN +
    "\n===================================="
)

print(
    Fore.CYAN +
    "      FILE INTEGRITY MONITOR"
)

print(
    Fore.CYAN +
    "====================================\n"
)

print(
    Fore.GREEN +
    "1. Create Baseline"
)

print(
    Fore.YELLOW +
    "2. Check File Integrity"
)

print(
    Fore.BLUE +
    "3. Update Baseline"
)

print(
    Fore.RED +
    "4. Exit"
)

choice = input(
    "\nEnter your choice: "
)

# Create Baseline
if choice == "1":

    folder = input(
        "Enter folder path: "
    )

    hashes = scan_folder(folder)

    save_hashes(hashes)

    print(
        Fore.GREEN +
        "\nBaseline created successfully!"
    )

    print(
        Fore.GREEN +
        "Baseline saved to hashes.json"
    )

    write_log(
        "[INFO] Baseline created"
    )

# Check Integrity
elif choice == "2":

    folder = input(
        "Enter folder path: "
    )

    old_hashes = load_hashes()

    if not old_hashes:

        print(
            Fore.RED +
            "\nNo baseline found!"
        )

        print(
            Fore.RED +
            "Please create a baseline first."
        )

    else:

        new_hashes = scan_folder(
            folder
        )

        print(
            Fore.CYAN +
            "\nChecking File Integrity...\n"
        )

        compare_hashes(
            old_hashes,
            new_hashes
        )

# Update Baseline
elif choice == "3":

    folder = input(
        "Enter folder path: "
    )

    hashes = scan_folder(folder)

    save_hashes(hashes)

    print(
        Fore.BLUE +
        "\nBaseline updated successfully!"
    )

    write_log(
        "[INFO] Baseline updated"
    )

# Exit
elif choice == "4":

    print(
        Fore.MAGENTA +
        "\nExiting Program..."
    )

    print(
        Fore.MAGENTA +
        "Goodbye!"
    )

# Invalid
else:

    print(
        Fore.RED +
        "\nInvalid Choice!"
    )

