namespace PythonLab.Engine;

/// <summary>
/// Alles, was den Python-Ableger von SharpLab ausmacht, an einer Stelle: Name, Sprache, Repo, Server-Adressen.
/// Der Produktname ist noch ein Arbeitstitel – zum Umbenennen reicht <see cref="Name"/> (plus AssemblyName/Product
/// in PythonLab.csproj und der Titel in MainWindow.xaml, die aus technischen Gründen dort stehen).
/// </summary>
public static class Produkt
{
    /// <summary>Arbeitstitel der App (Fenstertitel, Feedback-Betreff, Update-Dateinamen).</summary>
    public const string Name = "PythonLab";
    public const string Untertitel = "Der interaktive Python-Trainer";
    public const string Sprache = "Python";
    /// <summary>Kennung der Sprache für den Server (KI-Hilfe: Prompt für Python statt C#).</summary>
    public const string SprachKennung = "python";
    /// <summary>Text in der Logo-Kachel.</summary>
    public const string Kuerzel = "PY";
    public const string Entwickler = "Willi Gering, Gering Digital";

    /// <summary>Lokaler Datenordner unter %AppData% – getrennt von SharpLab („CSharpLernen“), damit sich nichts vermischt.</summary>
    public const string DatenOrdner = "PythonLab";
    /// <summary>Unterordner im selbst gewählten Speicherort (z. B. OneDrive\PythonLab) – SharpLab benutzt „SharpLab“.</summary>
    public const string SyncUnterordner = "PythonLab";

    // ---- Auto-Update (öffentliches Repo willigering/PythonLab; /releases/latest ignoriert Vorabversionen) ----
    public const string GitHubRepo = "willigering/PythonLab";
    public const string UpdateZip = Name + "-Windows.zip";
    public const string ExeName = Name + ".exe";
    public const string UninstallSchluessel = @"Software\Microsoft\Windows\CurrentVersion\Uninstall\" + Name;

    // ---- Server (gemeinsam mit SharpLab; das Feld „app“ bzw. „language“ unterscheidet die Apps) ----
    public const string FeedbackEndpunkt = "https://geringdigital.de/sharplab/feedback.php";
    public const string KiEndpunkt = "https://geringdigital.de/sharplab/ki.php";
    /// <summary>Header, den die Server-Skripte als Client-Kennung erwarten (gleich wie bei SharpLab).</summary>
    public const string ClientHeader = "X-SharpLab-Client";
}
