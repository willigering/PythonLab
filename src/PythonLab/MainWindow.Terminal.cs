using System.Diagnostics;
using System.IO;
using System.Text;
using System.Windows;
using Microsoft.Win32;
using PythonLab.Engine;

namespace PythonLab;

public partial class MainWindow
{
    void TerminalAuswahl_Click(object sender, RoutedEventArgs e)
    {
        fortschritt.ExternesTerminal = TerminalAuswahl.IsChecked == true;
        fortschritt.Speichern();
    }

    async void NativePythonAuswahl_Click(object sender, RoutedEventArgs e)
    {
        if (laeuft || DialogService.IstOffen) return;
        var antwort = await DialogService.ShowAsync("Python für die Spielwiese",
            "Wähle python.exe aus einer vollständigen Python-Installation oder aus dem Scripts-Ordner einer virtuellen Umgebung. Aktiviere in der Spielwiese „Externes Terminal“ und drücke F5. Führe dort nur vertrauenswürdigen Code aus. Er hat Zugriff auf die Dateien und das Netzwerk deines Benutzerkontos.",
            DialogKind.Info, "Python auswählen", "Mitgeliefertes Python nutzen",
            hint: fortschritt.NativePythonPfad, cancelText: "Abbrechen");
        if (antwort == DialogAntwort.Primaer)
        {
            var dialog = new OpenFileDialog
            {
                Title = "Python-Laufzeit wählen",
                Filter = "Python-Laufzeit (python.exe)|python.exe",
                CheckFileExists = true,
                FileName = fortschritt.NativePythonPfad ?? "python.exe",
            };
            if (dialog.ShowDialog(this) != true) return;
            fortschritt.NativePythonPfad = dialog.FileName;
        }
        else if (antwort == DialogAntwort.Sekundaer) fortschritt.NativePythonPfad = null;
        else return;

        fortschritt.Speichern();
        AktualisiereNativePythonAnzeige();
    }

    void AktualisiereNativePythonAnzeige()
    {
        NativePythonKnopf.Content = string.IsNullOrEmpty(fortschritt.NativePythonPfad)
            ? "Python für Spielwiese …" : "Natives Python gewählt …";
    }

    /// <summary>Startet den Editorcode in einem eigenen Konsolenfenster.</summary>
    async Task ImTerminalAusfuehren(string code)
    {
        int nr = LaufStart();
        TabAusgabe.IsChecked = true;
        aufteilung?.ZeigeAusgabe();
        Status("Starte Python im externen Terminal …", "TextMittel");
        var token = laufCts.Token;
        string ordner = null;
        try
        {
            ordner = Directory.CreateTempSubdirectory(Produkt.Name + "-Terminal-").FullName;
            string datei = Path.Combine(ordner, CodeAusfuehrer.Dateiname);
            await File.WriteAllTextAsync(datei, code, new UTF8Encoding(false), token);

            string nativePython = editorSchluessel == "spielwiese" ? fortschritt.NativePythonPfad : null;
            var startInfo = string.IsNullOrEmpty(nativePython)
                ? PythonUmgebung.TerminalStartInfo(datei)
                : PythonUmgebung.NativesTerminalStartInfo(nativePython, datei);
            using var prozess = Process.Start(startInfo) ?? throw new InvalidOperationException("Das Terminal konnte nicht gestartet werden.");
            Status("Externes Terminal geöffnet. Ausgabe und Eingabe erfolgen dort.", "Akzent");
            using var abbruch = token.Register(() =>
            {
                try { prozess.Kill(entireProcessTree: true); }
                catch (InvalidOperationException) { }
                catch (System.ComponentModel.Win32Exception ex) { Fortschritt.Protokoll(ex, "Externes Terminal stoppen"); }
            });
            await prozess.WaitForExitAsync();
            token.ThrowIfCancellationRequested();
            if (nr != laufNr) return;

            fortschritt.Ausfuehrungen++;
            if (editorSchluessel == "spielwiese") fortschritt.SpielwieseLaeufe++;
            if (prozess.ExitCode == 0) fortschritt.ErfolgreicheLaeufe++;
            fortschritt.Speichern();
            PruefeErfolge();
            Status($"Externes Terminal geschlossen · Exitcode {prozess.ExitCode}", prozess.ExitCode == 0 ? "Gruen" : "Gelb");
        }
        catch (OperationCanceledException)
        {
            if (nr == laufNr) Status("Externes Terminal gestoppt.", "TextGedimmt");
        }
        catch (Exception ex)
        {
            Fortschritt.Protokoll(ex, "Externes Terminal");
            if (nr == laufNr) Status("Externes Terminal: " + ex.Message, "Rot");
        }
        finally
        {
            TemporaerenOrdnerLoeschen(ordner);
            LaufEnde();
        }
    }

    static void TemporaerenOrdnerLoeschen(string ordner)
    {
        if (ordner == null) return;
        try { Directory.Delete(ordner, recursive: true); }
        catch (IOException) { }
        catch (UnauthorizedAccessException) { }
    }
}
