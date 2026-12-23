# Thermal imagery and depth boundaries

[Spatial perception research](https://newledge.github.io/#research) · [Stereo ranging](stereo-ranging.md) · [All projects](../README.md)

Nighttime imagery raises a practical question for depth estimation. When does a visible temperature boundary also indicate a change in distance?

A warm patch on a flat surface can produce a sharp thermal edge with little change in depth. Two objects at similar temperatures can also be at very different distances. These cases motivate checking depth estimates both near boundaries and within continuous surfaces.

## Evaluation approach

1. Check that the thermal image and depth reference are spatially aligned. Inspect narrow objects for small shifts between sensors.
2. Separate pixels near reference depth discontinuities from pixels on more uniform surfaces. Exclude invalid reference pixels from both comparisons.
3. Compare depth error and valid coverage in each region. Inspect cases with a strong thermal edge but no depth step, and the reverse.

The focus is perception under low illumination. A depth estimate alone does not demonstrate collision avoidance performance.
