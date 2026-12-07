using System.Diagnostics;
using System.Security.Cryptography;
using System.Text;

namespace PythonLab.Engine;

/// <summary>
/// Wo das mitgelieferte Python liegt und wie es gestartet wird. Die App bringt das offizielle „Windows embeddable
/// package“ von python.org im Unterordner „python“ mit (inkl. Jedi). Die eigenen Hilfsskripte (ausfuehren.py,
/// jedi_dienst.py) stecken in der exe und werden beim ersten Gebrauch in einen Cache-Ordner geschrieben –
/// so bringt ein Update der exe auch neue Skripte mit.
/// </summary>
public static class PythonUmgebung
{
    /// <summary>Umgebungsvariable, um ein anderes Python zu benutzen (Tests unter Linux: python3).</summary>
    public const string PfadVariable = "PYTHONLAB_PYTHON";
    public const string Unterordner = "python";

    static string? festerPfad;

    /// <summary>Nur für Tests: Python-Pfad direkt setzen.</summary>
    public static void PfadSetzen(string? pfad) => festerPfad = pfad;

    /// <summary>Pfad zu python.exe (oder null, wenn keins gefunden wurde).</summary>
    public static string? PythonPfad()
    {
        if (!string.IsNullOrEmpty(festerPfad)) return festerPfad;
        string? env = Environment.GetEnvironmentVariable(PfadVariable);
        if (!string.IsNullOrWhiteSpace(env)) return env;
        string basis = AppContext.BaseDirectory;
        foreach (string name in new[] { "python.exe", "python3", "python" })
        {
            string p = Path.Combine(basis, Unterordner, name);
            if (File.Exists(p)) return p;
        }
        return null;
    }

    public static bool Vorhanden => PythonPfad() is { } p && (File.Exists(p) || !p.Contains(Path.DirectorySeparatorChar));

    public const string FehltText = "Das mitgelieferte Python wurde nicht gefunden (Ordner „python“ neben der App). Bitte lade die App neu herunter und entpacke die ZIP-Datei vollständig.";

    static readonly object sperre = new();
    static string? skriptOrdner;

    /// <summary>Ordner mit den Hilfsskripten (wird bei Bedarf angelegt; Name hängt vom Inhalt ab).</summary>
    public static string SkriptOrdner()
    {
        lock (sperre)
        {
            if (skriptOrdner != null && Directory.Exists(skriptOrdner)) return skriptOrdner;
            var dateien = new[] { "ausfuehren.py", "jedi_dienst.py" }.ToDictionary(n => n, Skript);
            string hash = Convert.ToHexString(SHA256.HashData(Encoding.UTF8.GetBytes(string.Concat(dateien.Values))))[..12].ToLowerInvariant();
            string basis = Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData);
            if (string.IsNullOrEmpty(basis)) basis = Path.GetTempPath();
            string ordner = Path.Combine(basis, Produkt.DatenOrdner, "laufzeit", hash);
            Directory.CreateDirectory(ordner);
            foreach (var (name, inhalt) in dateien)
            {
                string ziel = Path.Combine(ordner, name);
                if (File.Exists(ziel) && File.ReadAllText(ziel) == inhalt) continue;
                string tmp = ziel + "." + Guid.NewGuid().ToString("N") + ".tmp";
                File.WriteAllText(tmp, inhalt, new UTF8Encoding(false));
                File.Move(tmp, ziel, overwrite: true);
            }
            return skriptOrdner = ordner;
        }
    }

    /// <summary>Arbeitsordner für Programme des Nutzers (z. B. wenn sie Dateien schreiben).</summary>
    public static string ArbeitsOrdner()
    {
        string basis = Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData);
        if (string.IsNullOrEmpty(basis)) basis = Path.GetTempPath();
        string ordner = Path.Combine(basis, Produkt.DatenOrdner, "programme");
        Directory.CreateDirectory(ordner);
        return ordner;
    }

    internal static string Skript(string name)
    {
        using var s = typeof(PythonUmgebung).Assembly.GetManifestResourceStream("PythonLab.Python." + name)
            ?? throw new InvalidOperationException("Eingebettetes Skript fehlt: " + name);
        using var r = new StreamReader(s, Encoding.UTF8);
        return r.ReadToEnd();
    }

    /// <summary>Startinfo für Python mit umgeleiteten Strömen (UTF-8, ungepuffert, ohne Fenster).</summary>
    public static ProcessStartInfo StartInfo(string arbeitsordner, params string[] argumente)
    {
        string python = PythonPfad() ?? throw new FileNotFoundException(FehltText);
        var si = new ProcessStartInfo(python)
        {
            UseShellExecute = false,
            CreateNoWindow = true,
            RedirectStandardInput = true,
            RedirectStandardOutput = true,
            RedirectStandardError = true,
            StandardOutputEncoding = new UTF8Encoding(false),
            StandardErrorEncoding = new UTF8Encoding(false),
            StandardInputEncoding = new UTF8Encoding(false),
            WorkingDirectory = arbeitsordner,
        };
        foreach (string a in new[] { "-u", "-X", "utf8", "-B", "-s", "-E" }) si.ArgumentList.Add(a);
        foreach (string a in argumente) si.ArgumentList.Add(a);
        UmgebungSetzen(si);
        return si;
    }

    static void UmgebungSetzen(ProcessStartInfo si)
    {
        si.Environment["PYTHONIOENCODING"] = "utf-8";
        si.Environment["PYTHONUTF8"] = "1";
        si.Environment["PYTHONDONTWRITEBYTECODE"] = "1";
        si.Environment.Remove("PYTHONPATH");
        si.Environment.Remove("PYTHONHOME");
        si.Environment.Remove("PYTHONSTARTUP");
    }

    /// <summary>Startinfo für das externe Terminal: eigenes Konsolenfenster, keine Umleitung.</summary>
    public static ProcessStartInfo TerminalStartInfo(string codeDatei)
    {
        string python = PythonPfad() ?? throw new FileNotFoundException(FehltText);
        var si = new ProcessStartInfo(python)
        {
            UseShellExecute = false,
            CreateNoWindow = false,
            WorkingDirectory = ArbeitsOrdner(),
        };
        foreach (string a in new[] { "-u", "-X", "utf8", "-B", "-s", "-E", Path.Combine(SkriptOrdner(), "ausfuehren.py"), "--terminal", codeDatei })
            si.ArgumentList.Add(a);
        UmgebungSetzen(si);
        return si;
    }

    public static ProcessStartInfo NativesTerminalStartInfo(string python, string codeDatei)
    {
        if (!Path.IsPathFullyQualified(python) || !File.Exists(python))
            throw new FileNotFoundException("Das ausgewählte Python wurde nicht gefunden. Wähle die Laufzeit erneut aus.", python);

        var si = new ProcessStartInfo(python)
        {
            UseShellExecute = false,
            WorkingDirectory = ArbeitsOrdner(),
        };
        UmgebungSetzen(si);
        foreach (string argument in new[] { "-u", "-X", "utf8", codeDatei })
            si.ArgumentList.Add(argument);
        return si;
    }

    static string? version;

    /// <summary>Version des mitgelieferten Pythons, z. B. „3.13.17“ (für Log und Info-Seite).</summary>
    public static string Version()
    {
        if (version != null) return version;
        try
        {
            var si = StartInfo(Path.GetTempPath(), "-c", "import sys;print('%d.%d.%d' % sys.version_info[:3])");
            using var p = Process.Start(si)!;
            p.StandardInput.Close();
            string v = p.StandardOutput.ReadToEnd().Trim();
            p.WaitForExit(5000);
            return version = v.Length > 0 ? v : "?";
        }
        catch { return "?"; }
    }
}
