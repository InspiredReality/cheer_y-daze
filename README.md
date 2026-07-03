# Cartoon Pipeline Monorepo

## Structure
```
blender/
  scripts/          Headless Blender Python scripts (bpy)
  assets/
    characters/      Source .blend character files
    scenes/          Source .blend scene files
  configs/           JSON configs consumed by export_asset.py
  exports/           Generated .glb/.fbx + rendered stills (gitignored except via LFS)

unity/
  Assets/
    Scripts/
      Editor/        AssetPostprocessor + BuildPipelineCLI (headless build entry)
      Runtime/        Gameplay/interaction scripts
    ImportedAssets/   Drop target for Blender exports, auto-configured on import

orchestrator/
  run_pipeline.py    Chains Blender export -> validate -> Unity import -> Unity build

comfyui/
  workflows/          Exported ComfyUI workflow JSON (sketch->image graphs) - tracked normally
  models-manifest.json  List of required model downloads (URLs) - actual weights NOT in git
  setup.sh            Pulls models per manifest into a target ComfyUI install
  inputs/             Hand-drawn sketches (LFS tracked)
  outputs/            Generated images (LFS tracked)
```

## Setup
1. Install Git LFS: `git lfs install`
2. Clone repo, run `git lfs pull`
3. Ensure `blender` CLI is on PATH (or edit `BLENDER_BIN` in `orchestrator/run_pipeline.py`)
4. Set `UNITY_BIN` in `orchestrator/run_pipeline.py` to your Unity executable path
5. Unity project must have a scene at `Assets/Scenes/Main.unity` for `BuildPipelineCLI.BuildWebGL`

## Run the pipeline
```bash
python3 orchestrator/run_pipeline.py --config blender/configs/example_character.json
```

Add `--skip-unity` to only run the Blender export/validate stage.

## Notes
- All binary assets (.blend, .fbx, .glb, textures, renders, video) are tracked via Git LFS — see `.gitattributes`.
- `unity/Library/`, `Temp/`, `Builds/` etc. are gitignored; they regenerate on import/build.
- `export_asset.py`'s `build_scene()` is a stub — fill in actual character loading/posing/animation logic per your rig setup.
