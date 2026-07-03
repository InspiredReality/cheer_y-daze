"""
Headless Blender export script.

Usage:
    blender --background --python blender/scripts/export_asset.py -- \
        --config blender/configs/example_character.json

Reads a JSON config, builds/poses the scene, renders stills if requested,
and exports a glTF (.glb) for Unity ingestion.
"""
import bpy
import json
import sys
import os


def parse_args():
    argv = sys.argv
    if "--" not in argv:
        raise ValueError("Expected '--' separator before script args")
    argv = argv[argv.index("--") + 1:]
    config_path = None
    for i, arg in enumerate(argv):
        if arg == "--config":
            config_path = argv[i + 1]
    if not config_path:
        raise ValueError("Missing --config <path>")
    return config_path


def load_config(path):
    with open(path, "r") as f:
        return json.load(f)


def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def build_scene(config):
    # TODO: load character .blend (config["character_blend"]),
    # apply pose/animation (config["animation"]), set up lighting/camera
    # from config["scene"]. Placeholder below just loads a blend file
    # if provided.
    char_path = config.get("character_blend")
    if char_path and os.path.exists(char_path):
        bpy.ops.wm.append(
            filepath=char_path,
            directory=char_path + "/Object/",
        )


def render_stills(config):
    out_dir = config.get("render_output_dir", "blender/exports/renders")
    os.makedirs(out_dir, exist_ok=True)
    scene = bpy.context.scene
    scene.render.filepath = os.path.join(out_dir, config.get("render_name", "still"))
    scene.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(write_still=True)


def export_glb(config):
    out_dir = config.get("export_output_dir", "blender/exports")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, config.get("export_name", "character") + ".glb")
    bpy.ops.export_scene.gltf(
        filepath=out_path,
        export_format="GLB",
        export_animations=True,
    )
    print(f"Exported: {out_path}")


def main():
    config_path = parse_args()
    config = load_config(config_path)

    reset_scene()
    build_scene(config)

    if config.get("render_stills", False):
        render_stills(config)

    if config.get("export_glb", True):
        export_glb(config)


if __name__ == "__main__":
    main()
