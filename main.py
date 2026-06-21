import argparse
from organizer.mover import move_files


def main() -> None:
    """Entry point for the file organizer CLI tool."""
    parser = argparse.ArgumentParser(
        description="Organize files in a folder into subfolders by type."
    )
    parser.add_argument(
        "source",
        help="Path to the folder you want to organize.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        default=False,
        help="Preview what would happen without moving any files.",
    )

    args = parser.parse_args()

    print(f"\nOrganizing: {args.source}")
    if args.dry_run:
        print("Mode: DRY RUN (no files will be moved)\n")
    else:
        print("Mode: LIVE (files will be moved)\n")

    summary = move_files(args.source, dry_run=args.dry_run)

    if summary:
        print("\n--- Summary ---")
        for category, count in sorted(summary.items()):
            print(f"  {category}: {count} file(s)")
        print(f"  Total: {sum(summary.values())} file(s)")
    else:
        print("No files were processed.")


if __name__ == "__main__":
    main()
