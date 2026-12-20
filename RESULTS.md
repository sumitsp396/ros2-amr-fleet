# Experimental evaluation

The team used a 42 × 32 m Gazebo warehouse with 24 racks. Four simulated robots each had a 0.4 × 0.3 m footprint and a Nav2 stack with AMCL localization, NavFn planning and Regulated Pure Pursuit control. The speed limit was 0.5 m/s.

For each seed, all three methods received the same five pickup and delivery requests at ten-second intervals. The clock starts at the first task creation and stops at the last delivery. Throughput is 18,000 divided by that duration in seconds, averaged across runs.

![Makespan of each allocator for seeds 1 to 3](makespan.svg)

| Method | Makespan (s) | Tasks/h | Mean queue wait (s) | Mean traffic hold (s) | Minimum edge gap (m) |
|---|---:|---:|---:|---:|---:|
| Nearest | 245.7 ± 40.0 | 74.5 ± 11.3 | 21.4 | 42.0 | 1.867 |
| Hungarian | 249.9 ± 38.0 | 73.1 ± 10.4 | 21.6 | 46.7 | 2.738 |
| Auction | 231.3 ± 20.1 | 78.2 ± 6.5 | 21.0 | 53.0 | 1.942 |

The first two metrics show means and sample standard deviations across three seeds. Auction finished 36.5 seconds ahead of nearest on seed 2 but 5 seconds behind it on seed 1. More workloads are needed to estimate how often this advantage holds.

All 45 tasks completed without reported retries, failures or contacts. Two seed 3 launches (nearest and auction) stopped before dispatch because Nav2 did not activate. Their replacements are included. A separate four-task pilot is excluded.

## Why the offline ranking differs

The offline benchmark measures the cost of matching robots to tasks at a single decision point. Hungarian scored 7.30, auction 7.99 and nearest 9.70. A full run also includes driving, waiting at shared nodes and the effect of each delivery on the next assignment.

The [CSV](makespan.csv) transcribes the rounded timings from Table 7.2 of the team report. Run `python3 analyze.py` to reproduce the first two columns of metrics. Other metrics come from the report. Original run logs are unavailable here, so the contact and clearance summaries cannot be independently reconstructed from the CSV.
