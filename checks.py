class Check:

    def __init__(self, name):
        self.name = name

    def run(self):
        return {
            "name": self.name,
            "status": "OK",
            "detail": "Check completed successfully"
        }

import shutil


class DiskSpaceCheck(Check):

    def __init__(self, path, min_free_percent):
        super().__init__("Disk Space")
        self.path = path
        self.min_free_percent = min_free_percent

    def run(self):
        total, used, free = shutil.disk_usage(self.path)

        free_percent = (free / total) * 100

        if free_percent < self.min_free_percent:
            status = "FAIL"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Free disk space: {free_percent:.2f}%"
        }

import os


class FolderSizeCheck(Check):

    def __init__(self, folder_path, max_size_mb):
        super().__init__("Folder Size")
        self.folder_path = folder_path
        self.max_size_mb = max_size_mb

    def run(self):
        total_size = 0

        for root, folders, files in os.walk(self.folder_path):
            for file in files:
                file_path = os.path.join(root, file)

                try:
                    total_size += os.path.getsize(file_path)
                except OSError:
                    continue

        size_mb = total_size / (1024 * 1024)

        if size_mb > self.max_size_mb:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Folder size: {size_mb:.2f} MB"
        }

class LargeFileCheck(Check):

    def __init__(self, folder_path, max_file_size_mb):
        super().__init__("Large Files")
        self.folder_path = folder_path
        self.max_file_size_mb = max_file_size_mb

    def run(self):
        large_files = []

        for root, folders, files in os.walk(self.folder_path):
            for file in files:
                file_path = os.path.join(root, file)

                try:
                    size = os.path.getsize(file_path)
                    size_mb = size / (1024 * 1024)

                    if size_mb > self.max_file_size_mb:
                        large_files.append(file)

                except OSError:
                    continue

        if large_files:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Large files found: {len(large_files)}"
        }

import time


class FileAgeCheck(Check):

    def __init__(self, folder_path, max_age_days):
        super().__init__("File Age")
        self.folder_path = folder_path
        self.max_age_days = max_age_days

    def run(self):
        old_files = []
        current_time = time.time()
        max_age = self.max_age_days * 86400

        for root, folders, files in os.walk(self.folder_path):
            for file in files:
                file_path = os.path.join(root, file)

                try:
                    age = current_time - os.path.getmtime(file_path)

                    if age > max_age:
                        old_files.append(file)

                except OSError:
                    continue

        status = "WARN" if old_files else "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Old files found: {len(old_files)}"
        }
