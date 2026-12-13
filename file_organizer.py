import os, shutil
from pathlib import Path

destiny_path = "C:/"
origin_path = f"{Path.home()}/Downloads/"

file_name = os.listdir(origin_path)

folder_names = [
    'files_txt',
    'files_csv',
    'files_image',
    'files_video',
    'files_audio',
    'files_exe',
    'files_docx',
    'files_pdf'
]

types = {
    '.txt': 'files_txt',
    '.csv': 'files_csv',
    '.png': 'files_image',
    '.mp4': 'files_video',
    '.mp3': 'files_audio',
    '.exe': 'files_exe',
    '.docx': 'files_docx',
    '.pdf': 'files_pdf'
}


no_destination = []
count_moved = 0

for i in range(0,len(types)):
    if not os.path.exists(f'{destiny_path}{folder_names[i]}'):
        print(f'{destiny_path}{folder_names[i]}')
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
