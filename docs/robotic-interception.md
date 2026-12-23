# OIPP — Robotic interception in simulation

[Watch the simulation](https://newledge.github.io/oipp.mp4) · [Research homepage](https://newledge.github.io/) · [All projects](../README.md)

A quadruped robot has to reach a moving object before it falls. A useful prediction must give the robot enough time to move, even when a new observation shifts the predicted point of contact.

## Reading the replay

The simulation compares two interception methods on five types of objects, including a pinwheel and a paper cup. Watch the predicted contact point as the object moves, then compare it with the robot’s position at the intended time of contact. A small final distance can hide a late correction that a physical robot might struggle to execute.

## How to evaluate a run

- Separate the error in the predicted contact point from the distance the robot still has to travel.
- Compare both methods on the same initial trajectory and report results by object type.
- Check how often a correction leaves the target out of reach, especially near the end of a flight.

The video shows closed-loop simulation. Testing on hardware would require measuring sensing delays and the robot’s actual motion limits.
