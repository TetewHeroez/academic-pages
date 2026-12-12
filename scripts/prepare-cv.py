"""Prepare the approved CV PDF for the public site."""

import argparse
from pathlib import Path

from pypdf import PdfWriter


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    author = "Teosofi Hidayah Agung"
    title = f"{author}'s CV"

    with PdfWriter(clone_from=args.source, keep_initial_header=True) as pdf:
        pdf.add_metadata({"/Title": title, "/Author": author})

        xmp = pdf.xmp_metadata
        if xmp is not None:
            xmp.dc_title = {"x-default": title}
            xmp.dc_creator = [author]
            pdf.xmp_metadata = xmp

        args.output.parent.mkdir(parents=True, exist_ok=True)
        pdf.write(args.output)


if __name__ == "__main__":
    main()
