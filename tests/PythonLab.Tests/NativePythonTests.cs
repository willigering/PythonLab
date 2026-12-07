using System.Diagnostics;
using PythonLab.Engine;
using Xunit;

namespace PythonLab.Tests;

public class NativePythonTests
{
    [Fact]
    public async Task Fuehrt_Editorcode_als_echte_Python_Datei_aus()
    {
        await PruefeSkriptAsync(
            "from hilfsmodul import wert\nprint(wert)\n",
            "42",
            "wert = 42\n");
    }

    [Fact]
    public async Task Windows_CPython_oeffnet_Tkinter_Fenster()
    {
        if (Environment.GetEnvironmentVariable("PYTHONLAB_GRAFIKTEST") != "1") return;
        if (Environment.GetEnvironmentVariable("PYTHONLAB_EINGEBETTET_TESTEN") == "1") return;
        Assert.True(OperatingSystem.IsWindows());

        await PruefeSkriptAsync("""
            import tkinter as tk

            fenster = tk.Tk()
            fenster.title("PythonLab Tkinter")
            try:
                tk.Label(fenster, text="PythonLab").pack()
                fenster.update()
                assert fenster.winfo_viewable()
            finally:
                fenster.destroy()

            print("Tkinter läuft")
            """, "Tkinter läuft");
    }

    [Fact]
    public async Task Windows_CPython_oeffnet_Pygame_Fenster()
    {
        if (Environment.GetEnvironmentVariable("PYTHONLAB_GRAFIKTEST") != "1") return;
        Assert.True(OperatingSystem.IsWindows());

        await PruefeSkriptAsync("""
            import os
            os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
            import pygame

            pygame.display.init()
            try:
                flaeche = pygame.display.set_mode((160, 120))
                assert pygame.display.get_driver() == "windows"
                pygame.display.set_caption("PythonLab Pygame")
                schlange = pygame.Rect(10, 10, 10, 10)
                pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RIGHT))
                for ereignis in pygame.event.get():
                    if ereignis.type == pygame.KEYDOWN and ereignis.key == pygame.K_RIGHT:
                        schlange.move_ip(10, 0)
                pygame.draw.rect(flaeche, (10, 220, 100), schlange)
                pygame.display.flip()
                assert flaeche.get_at((22, 12))[:3] == (10, 220, 100)
            finally:
                pygame.display.quit()

            print("Pygame läuft")
            """, "Pygame läuft");
    }

    static async Task PruefeSkriptAsync(string code, string erwartet, string? hilfsmodul = null)
    {
        var ordner = Directory.CreateTempSubdirectory("PythonLab native ");
        try
        {
            string skript = Path.Combine(ordner.FullName, "editor code.py");
            if (hilfsmodul != null)
                await File.WriteAllTextAsync(Path.Combine(ordner.FullName, "hilfsmodul.py"), hilfsmodul);
            await File.WriteAllTextAsync(skript, code);
            bool eingebettet = Environment.GetEnvironmentVariable("PYTHONLAB_EINGEBETTET_TESTEN") == "1";
            var si = eingebettet
                ? PythonUmgebung.TerminalStartInfo(skript)
                : PythonUmgebung.NativesTerminalStartInfo(PythonUmgebung.PythonPfad()!, skript);
            si.RedirectStandardInput = true;
            si.RedirectStandardOutput = true;
            si.RedirectStandardError = true;
            si.StandardOutputEncoding = System.Text.Encoding.UTF8;
            si.StandardErrorEncoding = System.Text.Encoding.UTF8;
            using var prozess = Process.Start(si)!;
            prozess.StandardInput.Close();
            using var zeitlimit = new CancellationTokenSource(TimeSpan.FromSeconds(15));
            try
            {
                var ausgabe = prozess.StandardOutput.ReadToEndAsync(zeitlimit.Token);
                var fehler = prozess.StandardError.ReadToEndAsync(zeitlimit.Token);
                await prozess.WaitForExitAsync(zeitlimit.Token);
                Assert.True(prozess.ExitCode == 0, await fehler);
                string text = (await ausgabe).Trim();
                if (eingebettet) Assert.Contains(erwartet, text);
                else Assert.Equal(erwartet, text);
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
