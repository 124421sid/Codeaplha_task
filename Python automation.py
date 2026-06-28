import shutil
from pathlib import Path

SOURCE_FOLDER = Path("source_images")
DESTINATION_FOLDER = Path("jpg_files")

DESTINATION_FOLDER.mkdir(exist_ok=True)

moved = 0
skipped = 0

if not SOURCE_FOLDER.exists():
    print(f"Error: '{SOURCE_FOLDER}' folder does not exist.")
    exit()

for file in SOURCE_FOLDER.iterdir():

    if not file.is_file():
        continue

    if file.suffix.lower() not in [".jpg", ".jpeg"]:
        skipped += 1
        continue

    destination = DESTINATION_FOLDER / file.name

    if destination.exists():
        base = file.stem
        extension = file.suffix
        counter = 1

        while True:
            new_name = f"{base}_{counter}{extension}"
            destination = DESTINATION_FOLDER / new_name
            if not destination.exists():
                break
            counter += 1

    try:
        shutil.move(str(file), str(destination))
        moved += 1
        print(f"Moved: {file.name} --> {destination.name}")

    except Exception as e:
        print(f"Failed to move {file.name}: {e}")

print("\n========== SUMMARY ==========")
print(f"Files moved   : {moved}")
print(f"Files skipped : {skipped}")
print("Task completed successfully!")
