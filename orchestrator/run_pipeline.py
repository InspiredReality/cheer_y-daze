#!/usr/bin/env python3
"""
End-to-end pipeline orchestrator.

Chains: Blender export -> validate -> copy into Unity -> Unity build.
Run: python3 orchestrator/run_pipeline.py --config blender/configs/example_character.json
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

BLENDER_BIN = "blender"
UNITY_BIN = "unity"  # replace with full path to Unity executable
UNITY_PROJECT = "unity"
IMPORTED_ASSETS_DIR = Path("unity/Assets/ImportedAssets")


def run_blender_export(config_path: str):
    cmd = [
        BLENDER_BIN, "--background", "--python",
        "blender/scripts/export_asset.py", "--",
        "--config", config_path,
    ]
    print(f"[orchestrator] Running Blender export: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print(result.stderr, file=sys.stderr)
        raise RuntimeError("Blender export failed")


def validate_export(glb_path: Path):
    if not glb_path.exists():
        raise FileNotFoundError(f"Expected export not found: {glb_path}")
    if glb_path.stat().st_size == 0:
        raise ValueError(f"Export is empty: {glb_path}")
    print(f"[orchestrator] Validated: {glb_path}")


def copy_into_unity(glb_path: Path):
    IMPORTED_ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    dest = IMPORTED_ASSETS_DIR / glb_path.name
    shutil.copy2(glb_path, dest)
    print(f"[orchestrator] Copied into Unity: {dest}")
    return dest


def run_unity_build():
    cmd = [
        UNITY_BIN, "-batchmode", "-quit",
        "-projectPath", UNITY_PROJECT,
        "-executeMethod", "BuildPipelineCLI.BuildWebGL",
    ]
    print(f"[orchestrator] Running Unity build: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print(result.stderr, file=sys.stderr)
        raise RuntimeError("Unity build failed")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True, help="Path to Blender JSON config")
    parser.add_argument("--skip-unity", action="store_true", help="Only run Blender stage")
    args = parser.parse_args()

    run_blender_export(args.config)

    import json
    config = json.load(open(args.config))
    export_dir = Path(config.get("export_output_dir", "blender/exports"))
    export_name = config.get("export_name", "character")
    glb_path = export_dir / f"{export_name}.glb"

    validate_export(glb_path)
    copy_into_unity(glb_path)

    if not args.skip_unity:
        run_unity_build()

    print("[orchestrator] Pipeline complete.")


if __name__ == "__main__":
    main()
