using UnityEditor;
using UnityEditor.Build.Reporting;

/// <summary>
/// Invoked headlessly via:
/// Unity -batchmode -quit -projectPath unity -executeMethod BuildPipelineCLI.BuildWebGL
/// </summary>
public static class BuildPipelineCLI
{
    private const string OutputPath = "Builds/WebGL";

    public static void BuildWebGL()
    {
        string[] scenes = { "Assets/Scenes/Main.unity" };

        BuildPlayerOptions options = new BuildPlayerOptions
        {
            scenes = scenes,
            locationPathName = OutputPath,
            target = BuildTarget.WebGL,
            options = BuildOptions.None
        };

        BuildReport report = BuildPipeline.BuildPlayer(options);

        if (report.summary.result != UnityEditor.Build.Reporting.BuildResult.Succeeded)
        {
            EditorApplication.Exit(1);
        }
    }
}
