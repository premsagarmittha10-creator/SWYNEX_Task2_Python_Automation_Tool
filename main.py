from pathlib import Path
import csv
from file_organizer import organize_files


def save_report(results, report_path):
    report_file = Path(report_path).expanduser().resolve()
    report_file.parent.mkdir(parents=True, exist_ok=True)

    fields = ["file_name", "category", "source", "destination", "status"]

    with report_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)

    return report_file


def display_results(results):
    if not results:
        print("\nNo files found in the selected folder.")
        return

    print("\n" + "-" * 88)
    print(f"{'FILE':<28}{'CATEGORY':<18}{'STATUS':<16}DESTINATION")
    print("-" * 88)

    for item in results:
        file_name = item["file_name"][:26]
        destination = Path(item["destination"]).parent.name
        print(
            f"{file_name:<28}"
            f"{item['category']:<18}"
            f"{item['status']:<16}"
            f"{destination}"
        )

    print("-" * 88)


def main():
    print("\nPYTHON FILE ORGANIZER")
    print("Organize files into folders based on their file types.\n")

    folder_input = input("Enter the folder path to organize: ").strip().strip('"')

    if not folder_input:
        print("Folder path cannot be empty.")
        return

    try:
        source = Path(folder_input).expanduser().resolve()
        preview = organize_files(source, dry_run=True)

        print("\nPreview")
        display_results(preview)

        if not preview:
            return

        confirmation = input(
            "\nMove these files into category folders? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("No files were moved.")
            return

        results = organize_files(source, dry_run=False)

        print("\nOrganization result")
        display_results(results)

        report_path = Path(__file__).resolve().parent / "organization_report.csv"
        saved_report = save_report(results, report_path)

        moved_count = sum(1 for item in results if item["status"] == "Moved")
        failed_count = len(results) - moved_count

        print(f"\nFiles moved: {moved_count}")
        print(f"Files not moved: {failed_count}")
        print(f"Report saved to: {saved_report}")

    except (FileNotFoundError, NotADirectoryError, PermissionError, OSError) as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
