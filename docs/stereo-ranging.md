# Stereo vision and distance estimation

[Spatial perception research](https://newledge.github.io/#research) · [Monocular vision](../18_Monocular_Vision/README.md) · [All projects](../README.md)

How quickly does a small image-matching error become a large distance error? Stereo vision offers a way to study that question because the geometry links disparity directly to distance.

## From pixels to distance

For a rectified camera pair, depth along the optical axis is approximately **Z = fB / d**. Here *f* is focal length in pixels, *B* is camera separation in metres and *d* is horizontal disparity in pixels. With a fixed camera pair, doubling depth halves disparity. The same one-pixel mismatch then has a larger effect on estimated depth.

## What to check

Compare estimates with aligned reference measurements in separate distance ranges. Report valid measurement coverage alongside the median absolute error so that a method cannot appear more accurate simply by dropping distant objects. Inspect object edges and occluded regions separately because the two cameras may see different surfaces.

This note describes the geometry and evaluation approach. It contains no private imagery or benchmark results.
