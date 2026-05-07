import os
import shutil
import pandas as pd

# Folder to organize
FOLDER_PATH = "./test_folder"

# File type mapping
FILE_TYPES = {
    "Images": [".png", ".jpg", ".jpeg"],
    "PDFs": [".pdf"],
    "Python": [".py"],
    "Text": [".txt"],
    "Others": []
}

def create_folders():
    for folder in FILE_TYPES:
        path = os.path.join(FOLDER_PATH, folder)
        os.makedirs(path, exist_ok=True)


def get_category(file):
    ext = os.path.splitext(file)[1].lower()
    for category, extensions in FILE_TYPES.items():
        if ext in extensions:
            return category
    return "Others"


def organize_files():
    report = []

    for file in os.listdir(FOLDER_PATH):
        file_path = os.path.join(FOLDER_PATH, file)

        if os.path.isfile(file_path):
            category = get_category(file)

            dest_folder = os.path.join(FOLDER_PATH, category)
            dest_path = os.path.join(dest_folder, file)

            shutil.move(file_path, dest_path)

            report.append({
                "File Name": file,
                "Category": category
            })

    return report


def generate_report(data):
    df = pd.DataFrame(data)
    df.to_csv(os.path.join(FOLDER_PATH, "report.csv"), index=False)
    print("✅ Report generated: report.csv")


def main():
    print("🚀 Organizing files...")
    create_folders()
    data = organize_files()
    generate_report(data)
    print("✅ Done!")


if __name__ == "__main__":
    main()