using UnityEditor;
using UnityEngine;

/// <summary>
/// Auto-configures import settings for models dropped into
/// Assets/ImportedAssets by the Blender export pipeline.
/// No manual per-asset setup required.
/// </summary>
public class PipelineAssetPostprocessor : AssetPostprocessor
{
    private const string WatchedFolder = "Assets/ImportedAssets";

    void OnPreprocessModel()
    {
        if (!assetPath.StartsWith(WatchedFolder)) return;

        ModelImporter importer = (ModelImporter)assetImporter;

        importer.importAnimation = true;
        importer.animationType = ModelImporterAnimationType.Generic;
        importer.importMaterials = true;
        importer.materialImportMode = ModelImporterMaterialImportMode.ImportViaMaterialDescription;
        importer.globalScale = 1.0f;
        importer.importNormals = ModelImporterNormals.Import;
        importer.optimizeMeshPolygons = true;
    }

    void OnPostprocessModel(GameObject g)
    {
        if (!assetPath.StartsWith(WatchedFolder)) return;
        Debug.Log($"[Pipeline] Imported and configured: {assetPath}");
    }
}
