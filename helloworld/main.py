"""Top-level implementation of the helloworld program.

This module contains the core CLI implementation for the package. It is used in
two common ways:

1) As a console script entry point (configured in pyproject.toml):
      helloworld_in_python -> helloworld.main:main

2) As a library import, where callers can invoke `helloworld.main.main(...)`
   directly.

The program's behavior is intentionally minimal:
- Validate CLI arguments (supports --help and --version).
- Print a friendly greeting.
"""

import argparse
import sys

import helloworld

# --------------------------------------------------------------------------------------
# CLI argument parser
# --------------------------------------------------------------------------------------
# We define the ArgumentParser at module import time so it can be shared by any caller
# (console entry point, tests, or users importing the module). This keeps `main()` focused
# on control flow rather than configuration.
#
# Note: This program intentionally accepts no positional/optional arguments beyond the
# standard --help and the explicit --version flag.
parser = argparse.ArgumentParser(
        description='A simple example program to print a friendly greeting.')
parser.add_argument('--version', action='version',
        version='helloworld ' + helloworld.__version__)


# PUBLIC_INTERFACE
def main(argv=None):
    """Run the helloworld CLI.

    Control flow:
    1) Determine the argv list to parse (defaults to sys.argv).
    2) Parse arguments to handle --help/--version and to reject unexpected args.
    3) Print the greeting.
    4) Return an integer exit code (0 for success).

    Args:
        argv: Optional list of command-line arguments. If None, defaults to sys.argv.
              The first element is expected to be the program name, consistent with
              sys.argv conventions.

    Returns:
        Process exit code (int). Returns 0 on success.
    """
    # Allow dependency injection of argv for testing or programmatic invocation.
    # If not provided, behave like a normal CLI and read from sys.argv.
    if argv is None:
        argv = sys.argv

    # The helloworld program doesn't expect any arguments.
    #
    # This parse step serves two purposes:
    # - It handles argparse's standard built-ins (--help) and our --version flag.
    # - It ensures the user hasn't passed any other unrecognized arguments.
    #
    # We pass argv[1:] (skipping the program name) because argparse expects only the
    # argument tokens, not the executable name.
    parser.parse_args(argv[1:])

    # Main "business logic" of this tiny app: print the greeting to stdout.
    print("Hello, world")

    # Returning 0 signals success. The top-level wrapper (helloworld.py) and the
    # console script entry point will use this as the process exit status.
    return 0
