# LimX TRON 2B Wheel Foot Description (MJCF)

LimX Dynamics’ `WF_TRON2B` is a floating biped base with a driven wheel at each
ankle. It has 10 torque actuators, including `wheel_L` and `wheel_R`, and 33
sensors.

Load [scene.xml](scene.xml) in MuJoCo to use LimX’s checkerboard ground, lighting
and tracking camera. From the repository root:

```python
import mujoco

model = mujoco.MjModel.from_xml_path("limx_tron2_wf/scene.xml")
data = mujoco.MjData(model)
```

Use [tron2_wf.xml](tron2_wf.xml) as the MJCF include when composing another scene.
The model needs a controller for upright balance and driven locomotion.

## Source and license

The MJCF and its 11 referenced STL meshes come from
[LimX Dynamics' TRON 2 description at a99cc68](https://github.com/limxdynamics/tron2-robot-description/tree/a99cc68640173393c071702f221cda12d7227d94/tron2b/WF_TRON2B).
The meshes are byte-identical to the source and are cleared for Apache-2.0
redistribution in [LimX's asset manifest](https://github.com/limxdynamics/tron2-robot-description/blob/a99cc68640173393c071702f221cda12d7227d94/ASSETS.md#L136-L139).
See the [license](LICENSE), [NOTICE](NOTICE), and
[third-party notices](THIRD_PARTY_NOTICES.md).

The adaptation sets the model name and local mesh path and moves the source
floor, lights and tracking camera to the scene wrapper. The robot dynamics,
including the wheel collision cylinders and motor limits, come from the source.

## Validation

In native MuJoCo 4.0.1, the model and the scene compiled with 17 position
coordinates, 16 velocity coordinates, 10 actuators and 33 sensors. The packaged
scene matched the upstream trajectory over 500 zero-control steps from reset.
All sampled states remained finite and MuJoCo reported zero warnings.
