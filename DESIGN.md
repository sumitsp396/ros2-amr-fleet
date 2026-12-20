# Mechanical and electrical design

[STEP assembly and alternative concepts](mechanical-design.zip) · [Component estimate](components.csv)

We made a 3D model of the 650 × 500 mm chassis with two driven wheels and four swivel casters. A removable payload deck covers the electronics. The rear tray allows battery access without removing that deck.

![Exploded assembly with battery and electronics decks](exploded-view.webp)

## Drive sizing

The loaded mass of 25 kg includes the payload. At a 5° incline with assumed rolling resistance coefficient 0.02, the steady force is 25 × 9.81 × (sin 5° + 0.02 cos 5°) = 26.26 N. With equal load sharing and no drivetrain losses, each motor must deliver (26.26 + 25a) × r / 2 at its wheel. Speed at 94 wheel rpm is πD × 94 / 60.

| Case | Diameter | Acceleration | Steady torque | Accelerating torque | Speed |
|---|---:|---:|---:|---:|---:|
| Earlier sizing | 150 mm | 0.5 m/s² | 0.985 N·m | 1.454 N·m | 0.738 m/s |
| STEP wheel | 160 mm | 0.4 m/s² | 1.050 N·m | 1.450 N·m | 0.787 m/s |

![Drive arrangement viewed from below](drivetrain.webp)

The RMCS-2016 design estimate uses 25 N·m per motor, about 17.2 times the accelerating torque for the STEP wheel. Wheel slip, caster loading, turning and losses can limit usable torque. The purchasing estimate lists a different nominal wheel size and speed. Confirm the actual parts before comparing measurements with this model.

## Energy and integration

The two 18 V motor ratings sum to 500 W of output and 37.4 A at the motors. Battery current depends on the drive electronics. A nominal 22.2 V × 45 Ah pack stores 999 Wh. A constant 500 W battery draw would give about two hours under ideal conditions. No measured runtime is available.

The [wiring concept](wiring-concept.webp) and [system diagram](architecture.drawio) illustrate proposed integration of the Jetson Orin Nano, ESP32, LiDAR, IMU and ultrasonic sensing. Component symbols and proposed features can differ from the simulated system. Electrical compatibility, structural strength, traction and loaded runtime remain open validation items.
