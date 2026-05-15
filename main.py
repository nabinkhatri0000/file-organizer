
import os
import shutil

# User enters folder path
folder_path = input("Enter folder path: ")

# Check if folder exists
if not os.path.exists(folder_path):
    print("Folder does not exist.")

else:
    # Counters
    image_count = 0
    video_count = 0
    pdf_count = 0
    word_count = 0
    text_count = 0
    audio_count = 0
    folder_count = 0
    other_files = 0

    # File extensions
    image_ext = [".jpg", ".jpeg", ".png", ".gif", ".webp"]
    video_ext = [".mp4", ".mkv", ".avi", ".mov"]
    pdf_ext = [".pdf"]
    word_ext = [".doc", ".docx"]
    text_ext = [".txt"]
    audio_ext = [".mp3", ".wav", ".aac"]

    # Loop through folder contents
    for item in os.listdir(folder_path):

        full_path = os.path.join(folder_path, item)

        # Check folders
        if os.path.isdir(full_path):
            folder_count += 1

        # Check files
        elif os.path.isfile(full_path):

            file_ext = os.path.splitext(item)[1].lower()

            if file_ext in image_ext:
                image_count += 1

            elif file_ext in video_ext:
                video_count += 1

            elif file_ext in pdf_ext:
                pdf_count += 1

            elif file_ext in word_ext:
                word_count += 1

            elif file_ext in text_ext:
                text_count += 1

            elif file_ext in audio_ext:
                audio_count += 1

            else:
                other_files += 1

    # Total files
    total_files = (
        image_count +
        video_count +
        pdf_count +
        word_count +
        text_count +
        audio_count +
        other_files
    )

    # Output
    print("\n===== FILE REPORT =====\n")

    print("Images :", image_count)
    print("Videos :", video_count)
    print("PDFs   :", pdf_count)
    print("Word   :", word_count)
    print("Text   :", text_count)
    print("Audio  :", audio_count)
    print("Others :", other_files)

    print("\nTotal Files  :", total_files)
    print("Total Folders:", folder_count)
    
    files = os.listdir(folder_path)
    print(files)
    
    
# ==============================
# CREATE CATEGORY FOLDERS
# ==============================

folder_names = [
    "Images",
    "Videos",
    "PDFs",
    "Word",
    "Text",
    "Audio",
    "Others"
]

for folder in folder_names:

    # Create full folder path
    new_folder_path = os.path.join(folder_path, folder)

    # Create folder
    os.makedirs(new_folder_path, exist_ok=True)

    print(f"\n{folder} folder created.")
    

# ==============================
# MOVE FILES INTO FOLDERS
# ==============================

# Scan all items inside the folder
for item in os.listdir(folder_path):

    # Create complete file path
    item_path = os.path.join(folder_path, item)

    # Skip folders
    if os.path.isdir(item_path):
        continue

    # Get file extension
    file_ext = os.path.splitext(item)[1].lower()

    # IMAGE FILES
    if file_ext in image_ext:

        destination = os.path.join(
            folder_path,
            "Images",
            item
        )

        shutil.move(item_path, destination)

        print(f"{item} moved to Images")

    # VIDEO FILES
    elif file_ext in video_ext:

        destination = os.path.join(
            folder_path,
            "Videos",
            item
        )

        shutil.move(item_path, destination)

        print(f"{item} moved to Videos")

    # PDF FILES
    elif file_ext in pdf_ext:

        destination = os.path.join(
            folder_path,
            "PDFs",
            item
        )

        shutil.move(item_path, destination)

        print(f"{item} moved to PDFs")

    # WORD FILES
    elif file_ext in word_ext:

        destination = os.path.join(
            folder_path,
            "Word",
            item
        )

        shutil.move(item_path, destination)

        print(f"{item} moved to Word")

    # TEXT FILES
    elif file_ext in text_ext:

        destination = os.path.join(
            folder_path,
            "Text",
            item
        )

        shutil.move(item_path, destination)

        print(f"{item} moved to Text")

    # AUDIO FILES
    elif file_ext in audio_ext:

        destination = os.path.join(
            folder_path,
            "Audio",
            item
        )

        shutil.move(item_path, destination)

        print(f"{item} moved to Audio")

    # OTHER FILES
    else:

        destination = os.path.join(
            folder_path,
            "Others",
            item
        )

        shutil.move(item_path, destination)

        print(f"{item} moved to Others")