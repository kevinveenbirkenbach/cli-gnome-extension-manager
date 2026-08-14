import argparse
import sys
from pathlib import Path

from gnome_extension_manager.core import (
    EXIT_MISSING_BINARY,
    MissingBinaryError,
    build_extension,
    default_extensions_dir,
    gnome_extensions,
    sync_repository,
)

ACTIONS = ("enable", "disable")


def build_parser():
    """Return the argument parser for the cli-gnome-extension-manager command."""
    parser = argparse.ArgumentParser(
        description="Install, enable and disable GNOME shell extensions."
    )
    parser.add_argument(
        "action",
        choices=ACTIONS,
        help="Whether to enable or disable the extension.",
    )
    parser.add_argument(
        "extension_name",
        help="UUID of the GNOME extension.",
    )
    parser.add_argument(
        "repository_path",
        nargs="?",
        default="",
        help="Git repository the extension is installed from (optional).",
    )
    parser.add_argument(
        "--extensions-dir",
        default=str(default_extensions_dir()),
        help="Directory holding the installed extensions.",
    )
    return parser


def main(argv=None):
    """Install and toggle a GNOME shell extension.

    Args:
        argv: Argument list, defaults to sys.argv[1:].

    Returns:
        Process exit code.
    """
    try:
        return _run(build_parser().parse_args(argv))
    except MissingBinaryError as error:
        print(f"Error: {error}", file=sys.stderr)
        return EXIT_MISSING_BINARY


def _run(args):
    """Perform the requested action and return the exit code.

    Args:
        args: Parsed command line arguments.
    """
    folder = Path(args.extensions_dir) / args.extension_name

    print("=== GNOME Extension Installer ===")

    if args.action == "disable":
        print(f'Disabling GNOME extension "{args.extension_name}"...')
        returncode = gnome_extensions("disable", args.extension_name)
        if returncode != 0:
            return returncode
        print("Installation complete.")
        return 0

    print(f'Installing GNOME extension "{args.extension_name}"...')

    if args.repository_path:
        print(f"Generating extension based on {args.repository_path}")

        returncode = sync_repository(folder, args.repository_path)
        if returncode != 0:
            return returncode

        returncode = build_extension(folder)
        if returncode != 0:
            return returncode

    print(f'Enabling GNOME extension "{args.extension_name}"...')
    returncode = gnome_extensions("enable", args.extension_name)
    if returncode != 0:
        return returncode

    print("Installation complete.")
    return 0
