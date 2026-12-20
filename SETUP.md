# Run the fleet

Use Ubuntu 22.04 with ROS 2 Humble, Gazebo Classic, Nav2, rosbridge, colcon and initialized rosdep. From the root of this repository, extract the [source archive](amr_fleet_sim.zip) into a fresh workspace.

```bash
source /opt/ros/humble/setup.bash
mkdir -p ~/amr_ws/src
unzip amr_fleet_sim.zip -d ~/amr_ws/src
cd ~/amr_ws
rosdep install --from-paths src --ignore-src -y
colcon build --symlink-install
```

In **each** of three terminals run the following first.

```bash
source /opt/ros/humble/setup.bash
source ~/amr_ws/install/setup.bash
```

1. Launch the evaluation warehouse and wait for all four navigation stacks to activate.

```bash
ros2 launch amr_fleet_sim nav_fleet.launch.py world:=big_warehouse
```

2. Start the integrated dashboard and open [localhost on port 8080](http://localhost:8080).

```bash
ros2 launch amr_fleet_sim dashboard.launch.py world:=big_warehouse
```

3. Start a five-task workload.

```bash
ros2 launch amr_fleet_sim fleet_manager.launch.py world:=big_warehouse allocator:=hungarian generate_tasks:=true period:=10.0 max_tasks:=5 seed:=1
```

Restart the simulation between runs. Repeat with nearest, hungarian and auction for seeds 1, 2 and 3. For the smaller layout use `world:=warehouse` throughout.

The [standalone dashboard](three-robot-dashboard.html) is a separate three-robot interface. Download it and open the HTML in a browser with internet access for its dependencies. Choose **Sim Demo** to explore it. Use the packaged dashboard for the experiment.

## Offline checks

With Python 3 and PyYAML installed, run these from the extracted package.

```bash
cd ~/amr_ws/src/amr_fleet_sim
python3 test/test_manager_sim.py
python3 test/sim_traffic.py
python3 test/bench_allocators.py
```

These checks exercise manager logic, traffic scenarios and assignment costs independently of ROS. See the packaged README for package-specific dependencies and SOURCE.md for provenance.
