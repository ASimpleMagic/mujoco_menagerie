# LimX TRON 1A (MJCF)

TRON 1A is a biped with interchangeable foot configurations. The point-foot
model has six actuators. The articulated sole and driven-wheel models each
have eight. All three provide joint sensing and an IMU.

| Configuration | Scene | Model |
| --- | --- | --- |
| Point foot | [scene.xml](scene.xml) | [tron1_point.xml](tron1_point.xml) |
| Articulated sole | [scene_sole.xml](scene_sole.xml) | [tron1_sole.xml](tron1_sole.xml) |
| Driven wheel | [scene_wheel.xml](scene_wheel.xml) | [tron1_wheel.xml](tron1_wheel.xml) |

Use MuJoCo 4.0.1 or open the complete folder in [ASimpleMagic Studio](https://asimplemagic.com/).
Select a scene under **Entry model** and click **Apply**. The scenes expose
torque inputs. LimX provides trained policies and matching history encoders
for each configuration. [Policy repository](https://huggingface.co/limxdynamics/tron1-rl-locomotion-policies)

## Source and license

The MJCF models and STL files come from the
[LimX robot description at `8e44031`](https://github.com/limxdynamics/tron1-robot-description/tree/8e44031d1e7aebb54e493f100c9d10a6963d9855/pointfoot).
The Studio adaptation changes mesh paths and separates each floor and light
into its scene wrapper. Mesh bytes and robot parameters remain as supplied by
LimX Dynamics. The models and assets are distributed under [Apache 2.0](LICENSE).
