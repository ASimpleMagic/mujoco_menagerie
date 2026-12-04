# Studio project archives

These ZIPs open from the **MuJoCo Menagerie** button in ASimpleMagic Studio.
The model source lives in the ASimpleMagic fork. Each archive includes the
source revision, original license, and a note about its packaging changes.

| Model | Original scene and assets | Studio project, unpacked |
| --- | ---: | ---: |
| FlyBody | 133.8 MiB | 28.25 MiB |
| Franka FR3 Duo | 135.0 MiB | 53.19 MiB |
| PNDbotics Adam Lite | 163.7 MiB | 40.18 MiB |

The reduced projects share identical OBJ position, normal, and texture
coordinate records while preserving face corners and winding. The FlyBody
archive also uses smaller browser render buffers. Dynamics, collision
parameters, and controls are unchanged. Native MuJoCo 4.0.1 produced
identical physical states, contacts, and actuator forces in 1,000-step
comparisons for each archive.

## Rebuild an archive

Generate the pinned fork catalog with Studio's `editor/build_fork_catalog.py`.
Use the original model folder at that commit as the input to
`pack_studio_project.py`. For example, from the fork checkout run:

```sh
python3 assets/studio/pack_studio_project.py /path/to/menagerie-catalog.json \
  menagerie-franka-fr3-duo franka_fr3_duo assets/studio/menagerie-franka-fr3-duo.zip
```

Keep the filename equal to the Studio sample ID plus `.zip`. The Studio
build recognizes the archive under `assets/studio/` in the pinned fork
revision. Verify scene loading in the browser before publishing a replacement.
