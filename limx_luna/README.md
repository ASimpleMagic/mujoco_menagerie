# LimX Luna

Luna is a 27-actuator humanoid developed by LimX Dynamics. Both MJCF variants
share the original STL geometry.

| Scene | Model | Use |
| --- | --- | --- |
| [scene.xml](scene.xml) | [luna.xml](luna.xml) | Full dynamics with ankle and waist linkages, 27 torque actuators, 57 sensors and six equality constraints. |
| [scene_serial.xml](scene_serial.xml) | [luna_serial.xml](luna_serial.xml) | Serial kinematic model for pose inspection and motion retargeting. |

Open a scene in MuJoCo Studio, or load it from the repository root with
`mujoco.MjModel.from_xml_path("limx_luna/scene.xml")`. The free-standing
dynamics model needs a controller for upright balance.

The models and meshes come from
[LimX Dynamics' Luna description at e49a9a8](https://github.com/limxdynamics/luna-description/tree/e49a9a800409411a956cee4afbed82346061e7cf/HU_L04_description),
under [Apache 2.0](LICENSE) with the upstream [NOTICE](NOTICE). This adaptation
moves the original lighting and floor into the scene wrappers and places the
referenced meshes in `assets/`. Robot dynamics and mesh bytes are unchanged.
