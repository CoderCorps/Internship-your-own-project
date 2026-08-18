from pathlib import Path
import shutil


# File extensions and their categories
FILE_CATEGORIES = {
    "Images": [
        ".jpg", ".jpeg", ".png", ".gif",
        ".bmp", ".svg", ".webp"
    ],

    "Documents": [
        ".pdf", ".doc", ".docx", ".txt",
        ".xls", ".xlsx", ".ppt", ".pptx",
        ".csv"
    ],

    "Videos": [
        ".mp4", ".mkv", ".avi",
        ".mov", ".wmv", ".flv"
    ],

    "Music": [
        ".mp3", ".wav", ".flac",
        ".aac", ".ogg", ".m4a"
    ],

    "Archives": [
        ".zip", ".rar", ".7z",
        ".tar", ".gz"
    ],

    "Programs": [
        ".exe", ".msi", ".deb",
        ".apk"
    ]
}


def get_category(file_path):
    """
    Determine the category of a file
    based on its extension.
    """

    extension = file_path.suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def create_category_folder(folder, category):
    """
    Create a category folder if it doesn't exist.
    """

    category_folder = folder / category

    category_folder.mkdir(exist_ok=True)

    return category_folder


def get_unique_destination(destination):
    """
    Prevent overwriting files with the same name.

    Example:
    photo.jpg
    photo_1.jpg
    photo_2.jpg
    """

    if not destination.exists():
        return destination

    counter = 1

    while True:
        new_name = (
            f"{destination.stem}_{counter}"
            f"{destination.suffix}"
        )

        new_destination = destination.parent / new_name

        if not new_destination.exists():
            return new_destination

        counter += 1


def organize_files(folder):
    """
    Organize all files inside the selected folder.
    """

    file_counts = {}

    for file_path in folder.iterdir():

        # Ignore folders
        if not file_path.is_file():
            continue

        category = get_category(file_path)

        # Create category folder
        destination_folder = create_category_folder(
            folder,
            category
        )

        # Create destination path
        destination = destination_folder / file_path.name

        # Prevent overwriting existing files
        destination = get_unique_destination(destination)

        try:

            # Move the file
            shutil.move(
                str(file_path),
                str(destination)
            )

            # Count organized files
            file_counts[category] = (
                file_counts.get(category, 0) + 1
            )

            print(
                f"✓ {file_path.name} → {category}/"
            )

        except PermissionError:

            print(
                f"✗ Permission denied: "
                f"{file_path.name}"
            )

        except OSError as error:

            print(
                f"✗ Could not move "
                f"{file_path.name}: {error}"
            )

    return file_counts


def print_summary(file_counts):
    """
    Display a summary of organized files.
    """

    print("\n" + "=" * 45)
    print("           ORGANIZATION COMPLETE")
    print("=" * 45)

    if not file_counts:
        print("No files were found to organize.")
        return

    total_files = 0

    for category, count in file_counts.items():

        print(
            f"{category:<15} : {count} file(s)"
        )

        total_files += count

    print("-" * 45)

    print(
        f"{'Total Files':<15} : "
        f"{total_files}"
    )

    print("=" * 45)


def main():

    print("=" * 45)
    print("          SMART FILE ORGANIZER")
    print("=" * 45)

    print(
        "\nThis program organizes files "
        "into folders based on their type."
    )

    # Get folder path from user
    folder_input = input(
        "\nEnter the folder path: "
    ).strip()

    # Convert string to Path object
    folder = Path(folder_input)

    # Check if path exists
    if not folder.exists():

        print(
            "\n✗ Error: The folder does not exist."
        )

        return

    # Check if path is a directory
    if not folder.is_dir():

        print(
            "\n✗ Error: The provided path "
            "is not a folder."
        )

        return

    print("\nScanning folder...")
    print("-" * 45)

    # Organize files
    file_counts = organize_files(folder)

    # Display summary
    print_summary(file_counts)

    print(
        "\n✓ File organization finished successfully!"
    )


if __name__ == "__main__":
    main()