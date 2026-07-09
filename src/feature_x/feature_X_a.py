import os
import multithreading


class FileFinder:
    def __init__(self, folder_root):
        self.folder_root = folder_root

    def find_file(self, file_name, file_size):
        print(f"Finding {file_name} with size {file_size}")
        file_path = "/random/path"
        if not os.exists(os.path.join(self.folder_root, file_name)):
            return None
        else:
            return file_path

