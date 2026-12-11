"""
Atlas - lightweight project map and memory tool.

Stage 1: verify that the script can start under Python 3.
Later stages will add scanning, mapping, change detection, and memory.
"""

import sys


def main():
    """Run the Stage 1 initialization check."""
    if sys.version_info.major != 3:
        print("Atlas requires Python 3. Please install Python 3 and try again.")
        return 1

    command = sys.argv[1:] or ["init"]
    if command != ["init"]:
        print("This Atlas command is planned for a later build stage.")
        return 2

    print("init ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
