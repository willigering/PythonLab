using System.Runtime.CompilerServices;
using PythonLab.Engine;

namespace PythonLab.Tests;

/// <summary>
/// Welches Python die Tests benutzen: PYTHONLAB_PYTHON (z. B. ein venv mit Jedi), sonst das mitgelieferte
/// python-laufzeit\python.exe (Windows), sonst python3/python aus dem PATH.
/// </summary>
static class TestPython
{
    [ModuleInitializer]
    internal static void Einrichten()
    {
        if (!string.IsNullOrEmpty(Environment.GetEnvironmentVariable("PYTHONLAB_PYTHON"))) return;
        string? dir = AppContext.BaseDirectory;
        while (dir != null && !File.Exists(Path.Combine(dir, "PythonLab.sln"))) dir = Path.GetDirectoryName(dir);
        if (dir != null && OperatingSystem.IsWindows())
        {
            string eingebettet = Path.Combine(dir, "python-laufzeit", "python.exe");
            if (File.Exists(eingebettet)) { PythonUmgebung.PfadSetzen(eingebettet); return; }
        }
        foreach (var name in new[] { "python3", "python" })
            foreach (var ordner in (Environment.GetEnvironmentVariable("PATH") ?? "").Split(Path.PathSeparator))
            {
                string p = Path.Combine(ordner, OperatingSystem.IsWindows() ? name + ".exe" : name);
                if (File.Exists(p)) { PythonUmgebung.PfadSetzen(p); return; }
            }
    }
}
