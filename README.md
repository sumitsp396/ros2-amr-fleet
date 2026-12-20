# Development and Experimental Evaluation of a ROS 2-Based AMR Fleet for Cooperative Navigation and Task Allocation

**Sumit Patil · Team lead** and team members  
Automation and Robotics Engineering · KLE Technological University, Hubballi

When two warehouse robots need the same aisle, which one should move first? We built a ROS 2 fleet manager that assigns pickup and delivery tasks, reserves shared junctions and asks robots to yield when their routes conflict.

[Run the simulation](SETUP.md) · [Experimental results](RESULTS.md) · [Mechanical design](DESIGN.md) · [Download ROS 2 source](amr_fleet_sim.zip)

![Three robots on the operator dashboard with separate routes to their pickup stations](fleet-dashboard.webp)

## Two warehouse layouts

| Scenario | Environment | Purpose |
| --- | --- | --- |
| Development | 3 robots · 16 × 12 m · 6 shelves | Test manual control, docking, task dispatch and traffic conflicts |
| Evaluation | 4 robots · 42 × 32 m · 24 racks | Compare three allocation strategies on the same workloads |

![Three docking bays beside the pickup and delivery routes in the development warehouse](warehouse.webp)

## What happens after dispatch

1. The dashboard sends a pickup, drop-off and priority to the fleet manager.
2. The manager checks whether a robot can complete the trip and reach a dock with battery reserve remaining. It assigns eligible robots using nearest, Hungarian or auction allocation.
3. The traffic manager reserves the next roadmap node. If robots block one another, the manager can make a robot yield or look for another route.
4. Each robot runs its own Nav2 stack. The dashboard displays progress, battery state and traffic events.

![Dispatch log showing the second robot yielding to the third](dispatch-log.webp)

## What the experiments showed

The team recorded **45 completed tasks in nine Gazebo runs** with no failed tasks or recorded contacts. Auction finished fastest on average, but nearest won the first workload. The largest advantage for auction came on the second workload. Three workloads are too few to establish a consistent winner.

![Completion times by workload for nearest, Hungarian and auction assignment](makespan.svg)

[Inspect the nine times](makespan.csv) or run `python3 analyze.py` to recalculate timing, drivetrain and cost estimates. [Results and limitations](RESULTS.md) explains how these runs differ from the offline tests.

## From simulation to chassis design

![CAD view of the proposed robot with front LiDAR and removable top deck](chassis.webp)

The proposed 650 × 500 mm chassis places the battery low and provides rear access for servicing. The simulation uses smaller robot footprints. Real-world clearance, traction and runtime still need separate tests.

[CAD package](mechanical-design.zip) · [Parts estimate](components.csv) · [Editable system concept](architecture.drawio) · [Three-robot dashboard source](three-robot-dashboard.html)

## Sources and scope

This repository combines the team's engineering design, dashboard and experimental records with a packaged revision of the [team simulation repository](https://github.com/ganesh5-6/-amr_fleet_sim/tree/3997b161aba9cdbb652fe79432b857512998f5b7). The simulation package carries its upstream MIT terms and a record of changes. The engineering design and experimental summaries are separate project materials.

Background reading — [Optimization techniques for Multi-Robot Task Allocation problems](https://www.sciencedirect.com/science/article/pii/S0921889023001318).
