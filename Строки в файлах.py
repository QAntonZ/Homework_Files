import os
files_names = ['1.txt', '2.txt', '3.txt']
files = {}
for file_name in files_names:
    file_text = []
    with open(file_name, 'r', encoding='utf-8') as f:
        for line in f:
            file_text.append(line.strip())
    files[file_name] = file_text
sorted_files = dict(sorted(files.items(), key=lambda x: len(x[1])))
with open('Итог.txt', 'w', encoding='utf-8') as f:
    for file in sorted_files:
        f.write(f'{file} {len(sorted_files[file])}\n')
        for line in sorted_files[file]:
            f.write(f'{line}\n')
