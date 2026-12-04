# LimX TRON 2B DASF

DASF combines the TRON 2B dual-arm upper body with a sole-foot biped base. The
model has 26 torque actuators and 84 sensors.

Open [scene.xml](scene.xml) in MuJoCo Studio or load it from the repository
root with `mujoco.MjModel.from_xml_path("limx_tron2_dasf/scene.xml")`.
The free-standing model needs a controller for upright balance. Use
[tron2_dasf.xml](tron2_dasf.xml) when composing a scene.

The model and meshes come from
[LimX Dynamics' TRON 2 description at a99cc68](https://github.com/limxdynamics/tron2-robot-description/tree/a99cc68640173393c071702f221cda12d7227d94/tron2b/DASF_TRON2B).
LimX documents the MJCF and TRON 2B STL provenance in its
[asset manifest](https://github.com/limxdynamics/tron2-robot-description/blob/a99cc68640173393c071702f221cda12d7227d94/ASSETS.md#33-mujoco-xml-tron2abxmlrobotxml).
See the [Apache 2.0 license](LICENSE), [NOTICE](NOTICE) and
[third-party notices](THIRD_PARTY_NOTICES.md). This adaptation moves the
original lighting and floor into the scene wrapper and places the referenced
meshes in `assets/`. Robot dynamics and mesh bytes are unchanged.
