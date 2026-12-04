# LimX Oli (MJCF)

Oli HU_D04_01 is a 31-actuator humanoid. The full model has 65 sensors and
six equality constraints for the physical ankle and waist linkages. The
serial model exposes the joint coordinates directly for kinematics and
retargeting exercises.

| Configuration | Scene | Model |
| --- | --- | --- |
| Closed-chain dynamics | [scene.xml](scene.xml) | [oli.xml](oli.xml) |
| Serial visualization | [scene_serial.xml](scene_serial.xml) | [oli_serial.xml](oli_serial.xml) |

Use MuJoCo 4.0.1 or open the complete folder in [ASimpleMagic Studio](https://asimplemagic.com/).
Select a scene under **Entry model** and click **Apply**. The dynamic scene
exposes torque inputs for a controller. LimX documents how to map pitch and
roll coordinates to the A/B motor coordinates. [Parallel joint mapping](https://github.com/limxdynamics/humanoid-rl-deploy-python/blob/main/doc/parallel_joint_mapping_en.md)

## Source and license

The two MJCF models and their STL files come from the
[LimX robot description at `cfbacf6`](https://github.com/limxdynamics/humanoid-description/tree/cfbacf6a8bf0e52f7fac98dcd34eedac0b9e9d30/HU_D04_description).
The Studio adaptation changes mesh paths and separates the floor and light
into the scene wrappers. Mesh bytes and robot parameters remain as supplied
by LimX Dynamics. The model and assets are distributed under
[Apache 2.0](LICENSE).
