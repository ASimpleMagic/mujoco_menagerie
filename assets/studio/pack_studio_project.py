"""Make a Studio ZIP from a pinned ASimpleMagic Menagerie model closure."""

import argparse
from io import BytesIO
import json
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


GEOMETRY = (b"v", b"vt", b"vn")
METADATA = {b"mtllib", b"usemtl", b"o", b"g", b"s"}
FORK_SOURCE = "https://github.com/ASimpleMagic/mujoco_menagerie/tree/"


def compact_obj(contents):
    """Reuse identical vertex, texture, and normal records without changing faces."""
    tables = {kind: {} for kind in GEOMETRY}
    remaps = {kind: [0] for kind in GEOMETRY}
    result = bytearray()
    for raw_line in BytesIO(contents):
        line = raw_line.rstrip(b"\r\n")
        parts = line.split()
        if not parts:
            continue
        kind, *values = parts
        if kind in tables:
            record = b" ".join(values)
            table = tables[kind]
            if record not in table:
                table[record] = len(table) + 1
                result.extend(kind + b" " + record + b"\n")
            remaps[kind].append(table[record])
        elif kind == b"f":
            corners = []
            for corner in values:
                fields = corner.split(b"/")
                if len(fields) > len(GEOMETRY):
                    raise ValueError(f"Invalid OBJ corner {corner!r}")
                mapped = []
                for axis, field in zip(GEOMETRY, fields):
                    if not field:
                        mapped.append(b"")
                        continue
                    index = int(field)
                    remap = remaps[axis]
                    if index < 0:
                        index += len(remap)
                    if not 0 < index < len(remap):
                        raise ValueError(f"Unsupported OBJ index {field!r}")
                    mapped.append(str(remap[index]).encode())
                corners.append(b"/".join(mapped))
            result.extend(b"f " + b" ".join(corners) + b"\n")
        elif kind in METADATA or kind.startswith(b"#"):
            result.extend(line + b"\n")
        else:
            raise ValueError(f"Unsupported OBJ directive {kind!r}")
    return bytes(result)


def write_project(row, sample_id, source, output):
    if not (
        re.fullmatch(r"[0-9a-f]{40}", row["forkRevision"])
        and re.fullmatch(r"[a-zA-Z0-9_-]+", row["forkDirectory"])
        and row["source"] == FORK_SOURCE + row["forkRevision"] + "/" + row["forkDirectory"]
    ):
        raise ValueError("Use a pinned source record from the ASimpleMagic fork.")
    source = source.resolve()
    entries = {}
    for item in row["files"]:
        path = Path(item["path"])
        file = (source / path).resolve()
        if path.is_absolute() or ".." in path.parts or not file.is_relative_to(source):
            raise ValueError(f"Source file lies outside the model folder: {path}.")
        contents = file.read_bytes()
        if len(contents) != item["size"]:
            raise ValueError(f"Source size does not match the pinned catalog for {file}.")
        if file.suffix.lower() == ".obj":
            contents = compact_obj(contents)
        entries[item["path"]] = contents

    notes = [
        f'{row["system"]} from {row["source"]}',
        "",
        "Studio copy: OBJ topology and per-corner positions, UVs, and normals are retained. "
        "Identical OBJ records share indices. Original license and notices are included.",
    ]
    if row["forkDirectory"] == "flybody":
        scene = row["entry"]
        # Bound render targets in the browser without changing dynamics or camera poses.
        original = entries[scene]
        compact = original.replace(b'offwidth="3840" offheight="2160"', b'offwidth="1280" offheight="720"')
        compact = compact.replace(b'offsamples="24"', b'offsamples="4"')
        compact = compact.replace(b'shadowsize="8192"', b'shadowsize="2048"')
        if compact == original:
            raise ValueError("FlyBody render settings need to be checked against the pinned source.")
        entries[scene] = compact
        notes.append("The FlyBody scene uses smaller offscreen, multisample, and shadow buffers in Studio.")
    entries["SOURCE.txt"] = ("\n".join(notes) + "\n").encode()
    entries["project.json"] = (json.dumps({
        "format": "ASMagicProject", "version": 1, "name": row["system"],
        "entry": row["entry"], "projectId": sample_id,
    }, indent=2) + "\n").encode()
    total = sum(map(len, entries.values()))
    if total > 128 * 1024**2 or len(entries) > 2500:
        raise ValueError("The Studio package exceeds the project import limits.")
    with ZipFile(output, "w") as archive:
        for path, data in sorted(entries.items()):
            member = ZipInfo(path)
            member.external_attr = 0o100644 << 16
            archive.writestr(member, data, compress_type=ZIP_DEFLATED, compresslevel=6)
    print(f"{sample_id}: {total / 1024**2:.2f} MiB unpacked, {output.stat().st_size / 1024**2:.2f} MiB ZIP")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("catalog", type=Path, help="Studio's generated menagerie-catalog.json")
    cli.add_argument("sample_id")
    cli.add_argument("source", type=Path, help="Local copy of the pinned model directory")
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    row = json.loads(args.catalog.read_text())[args.sample_id]
    write_project(row, args.sample_id, args.source, args.output)


if __name__ == "__main__":
    main()
