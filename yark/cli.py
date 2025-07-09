from yark.scanner import scan_existing_structure
from yark.renderer import print_tree
import argparse
import sys

def main():
    parser = argparse.ArgumentParser(
        prog='yark',
        description='Yark CLI: Manage and synchronize project structures',
        add_help=False  # disable default help so we can customize it
    )
    parser.add_argument('--verbose', '-v', action='store_true', help="Enable verbose output")
    parser.add_argument('--version', action='version', version='yark 1.0.0', help="Show version and exit")

    subparsers = parser.add_subparsers(dest='command', help='Subcommand to run')

    # --- Create command ---
    create_parser = subparsers.add_parser('create', help="Create the structure")
    create_parser.add_argument('--dry-run', action='store_true', help="Preview changes without applying them")
    create_parser.add_argument('--path', '-p', type=str, default='.', help="Root directory for creation")

    # --- Update command ---
    update_parser = subparsers.add_parser('update', help="Update the structure")
    update_parser.add_argument('--path', '-p', type=str, default='.', help="Root directory for update")

    # --- List command ---
    list_parser = subparsers.add_parser('list', help="Show current directory structure")
    list_parser.add_argument('--path', '-p', type=str, default='.', help="Directory to scan")

    # --- Help command ---
    help_parser = subparsers.add_parser('help', help="Show help for yark or a subcommand")
    help_parser.add_argument('topic', nargs='?', help="Subcommand to get help for")

    # Parse args
    args = parser.parse_args()

    # --- Custom help handling ---
    if args.command == 'help':
        if args.topic:
            if args.topic in ['create', 'update', 'list']:
                # Show help for subcommand
                parser.parse_args([args.topic, '--help'])
            else:
                print(f"Unknown help topic: {args.topic}")
        else:
            parser.print_help()
        sys.exit(0)

    # --- Dispatch subcommands ---
    if args.command == 'create':
        print(f"Creating structure at {args.path} (dry-run={args.dry_run})")
    elif args.command == 'update':
        print(f"Updating structure at {args.path}")
    elif args.command == 'list':
        print(f"Listing structure at {args.path}")
        structure = scan_existing_structure(args.path)
        print_tree(structure)
    else:
        parser.print_help()
if __name__ == "__main__":
    main()
