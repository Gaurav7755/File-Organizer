import os
import shutil

# Folder path
folder_path = input("Enter Folder Path: ")

# Check if folder exists
if os.path.exists(folder_path):

    # Get all files
    files = os.listdir(folder_path)

    # Loop through every file
    for file in files:

        file_path = os.path.join(folder_path, file)

        # Ignore folders
        if os.path.isfile(file_path):

            # Get file extension
            extension = os.path.splitext(file)[1].lower()

            # Decide folder name
            if extension == ".jpg" or extension == ".png" or extension == ".jpeg":
                folder_name = "Images"

            elif extension == ".pdf" or extension == ".docx" or extension == ".txt":
                folder_name = "Documents"

            elif extension == ".mp4" or extension == ".mkv":
                folder_name = "Videos"

            elif extension == ".mp3":
                folder_name = "Music"

            elif extension == ".py":
                folder_name = "Python Files"

            else:
                folder_name = "Others"

            # Create folder if not present
            destination_folder = os.path.join(folder_path, folder_name)

            if not os.path.exists(destination_folder):
                os.mkdir(destination_folder)

            # Move file
            shutil.move(file_path, os.path.join(destination_folder, file))

            print(file, "moved to", folder_name)

    print("\nAll files organized successfully!")

else:
    print("Folder does not exist!")