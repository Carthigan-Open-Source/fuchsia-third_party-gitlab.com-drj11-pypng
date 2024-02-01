#!/usr/bin/env python
"""
Make ICC Profile
"""
# Suitable for grayscale images from the Messenger space probe
# An older version of this was used to prepare my ancient blog
# post https://drj11.wordpress.com/2009/05/06/what-good-is-pypng-and-some-mdis-pictures-of-earth/

# References
#
# [ICC 2001] ICC Specification ICC.1:2001-04 (Profile version 2.4.0)
# [ICC 2004] ICC Specification ICC.1:2004-10 (Profile version 4.2.0.0)

# https://docs.python.org/3.8/library/bisect.html
import bisect

# Local module.
import iccp
import png


def piecewise_trc(ps):
    """Make a piecewise linear TRC (Tone Reproduction Curve) and
    return a function that implements it.
    The TRC is assumed to start at [0 0] and finish at [1 1];
    the list `ps` is a list [x1 y1 x2 y2 ... ] of intermediate
    points that the curve goes through. Note that the list is
    "flat", it consists of x- and y-coordinates alternating.
    The xs in the list of points (elements at even index) should
    be sorted (in increasing order).
    """

    ps = [0, 0] + ps + [1, 1]
    xs = [float(x) for x in ps[::2]]
    assert sorted(xs) == xs
    ys = [float(y) for y in ps[1::2]]

    def f(x):
        i = bisect.bisect_left(xs, x)
        if i == 0:
            return ys[0]
        e = x-xs[i-1]
        # t is between 0 and 1, the fraction between adjacent nodes
        t = e/(xs[i]-xs[i-1])
        return ys[i]*t + ys[i-1]*(1-t)

    return f


# For monochrome input the required tags are (See [ICC 2001] 6.3.1.1):
# profileDescription [ICC 2001] 6.4.32
# grayTRC [ICC 2001] 6.4.19
# mediaWhitePoint [ICC 2001] 6.4.25
# copyright [ICC 2001] 6.4.13
def agreyprofile(out):
    it = iccp.Profile().greyInput()
    it.addTags(kTRC=piecewise_trc([0.07, 0]))
    it.write(out)


def main():
    import sys

    agreyprofile(png.binary_stdout())


if __name__ == "__main__":
    main()
