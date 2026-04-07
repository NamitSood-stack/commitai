import subprocess
import sys
import os
import argparse
import re
from .gemini import generate_commit_message

def get_staged_diff():
    """Get the staged git diff."""
    result = subprocess.run(
        ["git", "diff", "--staged"],
        capture_output=True,
        text=True
    )
    if result.returncode != 0:
        print("Error: Not a git repository or git is not installed.")
        sys.exit(1)
    return result.stdout

def get_staged_files():
    """Get list of staged files."""
    result = subprocess.run(
        ["git", "diff", "--staged", "--name-only"],
        capture_output=True,
        text=True
    )
    return result.stdout.strip().split("\n") if result.stdout.strip() else []

def do_commit(message):
    """Run git commit with the given message."""
    result = subprocess.run(
        ["git", "commit", "-m", message],
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        print(f"\nCommitted successfully!")
        print(result.stdout)
    else:
        print(f"\nCommit failed:\n{result.stderr}")

def main():
    parser = argparse.ArgumentParser(
        prog="commitai",
        description="AI-powered git commit message generator using Gemini"
    )
    parser.add_argument(
        "--yes", "-y",
        action="store_true",
        help="Auto-confirm and commit without prompting"
    )
    parser.add_argument(
        "--type", "-t",
        choices=["conventional", "simple", "emoji"],
        default="conventional",
        help="Commit message style (default: conventional)"
    )
    parser.add_argument(
        "--copy", "-c",
        action="store_true",
        help="Copy commit message to clipboard instead of committing"
    )
    args = parser.parse_args()

    # Check for staged changes
    diff = get_staged_diff()
    if not diff:
        print("No staged changes found. Stage your changes with `git add` first.")
        sys.exit(0)

    files = get_staged_files()
    print(f"Staged files: {', '.join(files)}")
    print("Analyzing changes...\n")

    # Generate commit message
    message = generate_commit_message(diff, style=args.type)
    if not message:
        sys.exit(1)

    print(f"Suggested commit message:\n")
    print(f"   \033[1;32m{message}\033[0m\n")

    # Copy to clipboard mode
    if args.copy:
        try:
            subprocess.run(["xclip", "-selection", "clipboard"], input=message, text=True)
            print("Copied to clipboard!")
        except FileNotFoundError:
            try:
                subprocess.run(["pbcopy"], input=message, text=True)
                print("Copied to clipboard!")
            except FileNotFoundError:
                print("Could not copy to clipboard. Here's the message:\n")
                print(message)
        sys.exit(0)

    # Auto-commit or prompt
    if args.yes:
        do_commit(message)
    else:
        choice = input("What do you want to do? [Y]es / [e]dit / [r]egenerate / [n]o: ").strip().lower()

        if choice in ("y", "yes", ""):
            do_commit(message)

        elif choice in ("e", "edit"):
            edited = input(f"Edit message: ").strip()
            if edited:
                do_commit(edited)
            else:
                print("Empty message. Aborting.")

        elif choice in ("r", "regenerate"):
            print("Regenerating...\n")
            message = generate_commit_message(diff, style=args.type)
            if message:
                print(f"New suggestion:\n\n   \033[1;32m{message}\033[0m\n")
                confirm = input("Commit this? [Y]es / [n]o: ").strip().lower()
                if confirm in ("y", "yes", ""):
                    do_commit(message)

        else:
            print("Aborted. No commit made.")

if __name__ == "__main__":
    main()