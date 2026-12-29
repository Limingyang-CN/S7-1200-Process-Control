# S7-1200 Water Tank Process Control

[中文](README.md) · [Trace data](data/) · [MIT License](LICENSE)

Three independent Siemens S7-1200 projects control water level on the same test rig. The first changes pump speed, the second adjusts a control valve, and the third uses a pressure loop inside the level loop.

![Level and pressure setpoints and measurements](docs/images/cascade.png)

The level setpoint changes from 0 to 10 at 12 s. The pressure loop follows the new demand before the tank reaches its first level peak of 12.51 at 186 s. The second peak is 10.89 at 434 s. Relative to the setpoint, the two peak deviations have a ratio of about 2.84 to 1. The chart uses raw engineering values from [311 samples](data/03_Cascade_Control/02_液位压力串级控制.csv) over 620 seconds.

## Open a project

| Project | Entry point |
| --- | --- |
| [Variable-speed pump](01_VFD_PID/) | `watertank_PID/test.ap16` |
| [Control valve](02_Valve_PID/) | `watertank_Value/test.ap16` |
| [Level–pressure cascade](03_Cascade_Control/) | `watertank_Cascade/test.ap16` |
| [Delta DOP-B10E615](04_Delta_HMI/) | DOPSoft 2.00.07 · `WaterTank_HMI_v05_DynamicFix.dps` |
| [InPlant SCADA](05_InPlant_SCADA/) | V7.8 · `PROJECT01/Project.scp` |

Keep each project directory intact. All three PLC files declare version 16.0.0.0. If TIA Portal V17 prompts for an upgrade, use a copy. The HMI command interface matches the variable-speed pump project. Check the actual wiring, scaling, limits and interlocks before connecting to hardware.

## Reproduce the figure

From the repository root, run `python -m pip install matplotlib` and then `python docs/plot_cascade.py`. The script uses elapsed time from the second CSV column and writes `docs/images/cascade.png`. The [report](reports/) includes simulation examples. Use the CSV traces for measured performance.

## HMI preview

![DOPSoft editor preview with placeholder values](docs/images/hmi-1.png)

Numbers and communication status shown in the editor are placeholders. See the [second screen](docs/images/hmi-2.png) for diagnostics and trends.

Original code and documentation are released under the [MIT License](LICENSE). Third-party software and components retain their own terms.
