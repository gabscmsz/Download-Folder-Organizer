import os, shutil

path = "C:/"

file_name = os.listdir(path)

folder_names = [
    'files_txt',
    'files_csv',
    'files_image',
    'files_video',
    'files_audio',
    'files_exe'
]

for i in range(0,6):
    if not os.path.exists(f'{path}{folder_names[i]}'):
        print(f'{path}{folder_names[i]}')
        os.makedirs(f'{path}{folder_names[i]}')

for file in file_name:
    if file.endswith('.txt') and not os.path.exists(f'{path}files_txt/{file}'):
        shutil.move(f'{path}{file}', f'{path}files_txt/{file}')