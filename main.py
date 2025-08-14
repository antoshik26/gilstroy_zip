import os
import sys
import re
import zipfile36 as zipfile


def get_files_in_folder(folder):
    files = []
    for i in os.listdir(folder):
        item_path = os.path.join(folder, i)
        if os.path.isfile(item_path):
            files.append(item_path)
    return files


if __name__ == '__main__':
    path = sys.argv[0]
    first_path = sys.argv[1]
    second_path = sys.argv[2]
    files = get_files_in_folder(first_path)
    patern= r'[^ON].+\.xml$'
    for i in files:
        with zipfile.ZipFile(i, 'r') as zip_ref:
            for file_info in zip_ref.infolist():
                name = file_info.filename.encode('cp437').decode("utf-8", "ignore")
                if re.match(patern, name):
                    zip_ref.extract(file_info.filename, second_path)