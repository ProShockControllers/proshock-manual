"""@file build.py
@brief Build both language editions into one deployable static site.
"""

import argparse
from pathlib import Path
import subprocess
import sys


def main():
    """@brief Build Chinese at the site root and English under /en/."""
    parser = argparse.ArgumentParser(description="Build the bilingual product manual")
    parser.add_argument("--output", default="_build/html", help="HTML output directory")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    output = Path(args.output).resolve()
    # Separate builds provide native navigation labels and search per language.
    for source, destination in [(root / "docs", output), (root / "docs/en", output / "en")]:
        subprocess.run(
            [sys.executable, "-m", "sphinx", "-a", "-n", "-W", "--keep-going",
             "-b", "html", str(source), str(destination)],
            check=True,
        )


if __name__ == "__main__":
    main()
