import argparse
import sys

from checks import Check, DiskSpaceCheck, FolderSizeCheck, LargeFileCheck, FileAgeCheck
from config import load_config
from history import save_history, show_summary

GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()

    if args.summary:
        show_summary()
        return

    config = load_config()

    checks = [
        DiskSpaceCheck(
            config["disk_path"],
            config["min_free_percent"]
        ),
        FolderSizeCheck(
            config["folder_path"],
            config["max_folder_size_mb"]
        ),
        LargeFileCheck(
            config["folder_path"],       
            config["max_file_size_mb"]
        ),
        FileAgeCheck(
            config["folder_path"],
            config["max_file_age_days"]
        )
    ]

    results = []

    for check in checks:
        result = check.run()
        results.append(result)

        status = result["status"]

        if status == "OK":
            color = GREEN
        elif status == "WARN":
            color = YELLOW
        else:
            color = RED

        print(f'{color}{result["name"]}: {status}{RESET}')
        print(result["detail"])
        print("-" * 40)

    save_history(results)
    print("\nHistory saved successfully!")


if __name__ == "__main__":
    if "--summary" in sys.argv:
        show_summary()
    else:
        main()