import os
import multithreading


class FileFinder:
    def __init__(self, folder_root):
        self.folder_root = folder_root

    def find(self, file_name):
        print(f"Searching for file {file_name} in {folder_root}")


