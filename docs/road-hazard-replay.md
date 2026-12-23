# PPR — Predicting road hazards in an offline replay

[Watch the replay](https://newledge.github.io/ppr.mp4) · [Research homepage](https://newledge.github.io/) · [All projects](../README.md)

A vehicle can pass through the same point as another road user without a collision if they arrive at different times. This project studies how the timing of a predicted conflict affects the decision to take evasive action.

## Reading the replay

The road footage, vehicle positions and risk curve share a timeline. Follow the approach to the conflict, identify when the system requests a maneuver, and compare that instant with the start of the simulated response. The recorded scene and the simulated vehicle response have different roles in the visualization.

## Checks for interpreting a decision

- Verify that position samples and video frames refer to the same instant.
- Measure the time between a request and the predicted conflict. Inspect cases where the risk peaks too late to act.
- Include near passes where paths intersect at different times to check for unnecessary interventions.

This is an offline research demonstration. It does not establish on-road safety or vehicle readiness.
