# LimX TRON 2B DACH

DACH is the fixed-stand TRON 2B configuration with two seven-joint arms and a
two-joint head. The head camera and fixed base support manipulation experiments.

| Scene | Model | Use |
| --- | --- | --- |
| [scene.xml](scene.xml) | [tron2_dach.xml](tron2_dach.xml) | 16 torque actuators and 51 sensors. |
| [scene_grasper.xml](scene_grasper.xml) | [tron2_dach_grasper.xml](tron2_dach_grasper.xml) | Two articulated graspers, 18 actuators, 61 sensors and 12 equality constraints. |

Open a scene in MuJoCo Studio, or load it from the repository root with
`mujoco.MjModel.from_xml_path("limx_tron2_dach/scene.xml")`.

The models and meshes come from
[LimX Dynamics' TRON 2 description at a99cc68](https://github.com/limxdynamics/tron2-robot-description/tree/a99cc68640173393c071702f221cda12d7227d94/tron2b/DACH_TRON2B).
LimX documents the MJCF and TRON 2B STL provenance in its
[asset manifest](https://github.com/limxdynamics/tron2-robot-description/blob/a99cc68640173393c071702f221cda12d7227d94/ASSETS.md#33-mujoco-xml-tron2abxmlrobotxml).
See the [Apache 2.0 license](LICENSE), [NOTICE](NOTICE) and
[third-party notices](THIRD_PARTY_NOTICES.md). This adaptation moves the
original lighting and floor into the scene wrappers and places the referenced
meshes in `assets/`. Robot dynamics and mesh bytes are unchanged.
