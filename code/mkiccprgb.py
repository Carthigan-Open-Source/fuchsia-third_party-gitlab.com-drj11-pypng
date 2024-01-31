#!/usr/bin/env python
# Make RGB ICC Profile

# References
#
# [ICC 2001] ICC Specification ICC.1:2001-04 (Profile version 2.4.0)
# [ICC 2004] ICC Specification ICC.1:2004-10 (Profile version 4.2.0.0)

"""
Make an ICC Profile for RGB space.
"""

import argparse

# Local module.
import iccp
import png


# For RGB input the required tags are (See [ICC 2001] 6.3.1.2):
# profileDescription [ICC 2001] 6.4.32
# TRC for red,green,blue
# XYZ (Colorant) for red,green,blue
# mediaWhitePoint [ICC 2001] 6.4.25
# copyright [ICC 2001] 6.4.13
def rgb_profile(out, **kwargs):
    prof = iccp.Profile().rgb()
    prof.addTags(rTRC=2.2, gTRC=2.2, bTRC=2.2)
    prof.addTags(**kwargs)
    prof.write(out)


def triple(v):
    """Convert to 3-tuple."""
    return tuple([float(x) for x in v.split(",")])


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser = argparse.ArgumentParser(description=__doc__)
    # Defaults for colour primaries come from the
    # `sRGB Profile.icc` i found as a system colour profile on my mac.
    parser.add_argument(
        "-r",
        "--red",
        default=(0.436, 0.222, 0.014),
        type=triple,
        metavar="rXYZ",
        help="XYZ coordinate for red",
    )
    parser.add_argument(
        "-g",
        "--green",
        default=(0.385, 0.717, 0.097),
        type=triple,
        metavar="rXYZ",
        help="XYZ coordinate for green",
    )
    parser.add_argument(
        "-b",
        "--blue",
        default=(0.143, 0.061, 0.714),
        type=triple,
        metavar="rXYZ",
        help="XYZ coordinate for blue",
    )
    parser.add_argument(
        "input", nargs="?", default="-", type=png.cli_open, metavar="PNG"
    )
    args = parser.parse_args()

    rgb_profile(png.binary_stdout(), rXYZ=args.red, gXYZ=args.green, bXYZ=args.blue)


if __name__ == "__main__":
    main()
