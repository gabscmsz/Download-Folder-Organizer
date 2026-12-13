import os, shutil
from pathlib import Path

destiny_path = f"{Path.home()}/"
origin_path = f"{Path.home()}/Downloads/"

file_name = os.listdir(origin_path)

folder_names = [
    'Documents/Downloads/txt',
    'Documents/Downloads/csv',
    'Pictures/Downloads',
    'Videos/Downloads',
    'Music/Downloads',
    'Apps/Downloads',
    'Documents/Downloads/docx',
    'Documents/Downloads/pdf'
]

types = {
    '.txt': 'Documents/Downloads/txt',
    '.csv': 'Documents/Downloads/csv',
    '.png': 'Pictures/Downloads',
    '.mp4': 'Videos/Downloads',
    '.mp3': 'Music/Downloads',
    '.exe': 'Apps/Downloads',
    '.docx': 'Documents/Downloads/docx',
    '.pdf': 'Documents/Downloads/pdf'
}


no_destination = []
count_moved = 0

for i in range(0, len(types)):
    if not os.path.exists(f'{destiny_path}{folder_names[i]}'):
        os.makedirs(f'{destiny_path}{folder_names[i]}')

for file in file_name:

    for ext, folder in types.items():
        if file.lower().endswith(ext) and not os.path.exists(f'{destiny_path}{folder}/{file}'):
            shutil.move(f'{origin_path}{file}', f'{destiny_path}{folder}/{file}')
            count_moved += 1
            break
    else:
        no_destination.append(file)

print(f'{count_moved} files were moved\n')
print(f"Couldn't find the destination to files: ")
for file in no_destination:
    print(f'>> {file}')
