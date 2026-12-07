using System.Diagnostics;
using PythonLab.Engine;
using Xunit;

namespace PythonLab.Tests;

public class NativePythonTests
{
    [Fact]
    public async Task Fuehrt_Editorcode_als_echte_Python_Datei_aus()
    {
        var ordner = Directory.CreateTempSubdirectory("PythonLab native ");
        try
        {
            string skript = Path.Combine(ordner.FullName, "editor code.py");
            await File.WriteAllTextAsync(Path.Combine(ordner.FullName, "hilfsmodul.py"), "wert = 42\n");
            await File.WriteAllTextAsync(skript, "from hilfsmodul import wert\nprint(wert)\n");
            var si = PythonUmgebung.NativesTerminalStartInfo(PythonUmgebung.PythonPfad()!, skript);
            si.RedirectStandardOutput = true;
            si.RedirectStandardError = true;
            using var prozess = Process.Start(si)!;
            using var zeitlimit = new CancellationTokenSource(TimeSpan.FromSeconds(15));
            try
            {
                var ausgabe = prozess.StandardOutput.ReadToEndAsync(zeitlimit.Token);
                var fehler = prozess.StandardError.ReadToEndAsync(zeitlimit.Token);
                await prozess.WaitForExitAsync(zeitlimit.Token);
                Assert.True(prozess.ExitCode == 0, await fehler);
                Assert.Equal("42", (await ausgabe).Trim());
            }
            finally
            {
                if (!prozess.HasExited)
                {
                    prozess.Kill(entireProcessTree: true);
                    await prozess.WaitForExitAsync();
                }
            }
        }
        finally
        {
            ordner.Delete(recursive: true);
        }
    }

    [Fact]
    public void Fehlende_Laufzeit_wird_gemeldet()
    {
        string fehlt = Path.Combine(Path.GetTempPath(), Guid.NewGuid().ToString("N"), "python.exe");
        Assert.Throws<FileNotFoundException>(() => PythonUmgebung.NativesTerminalStartInfo(fehlt, "editor.py"));
    }
}
