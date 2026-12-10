using System;
using System.Linq;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Threading;
using GeringDigital.Chiquita;
using ICSharpCode.AvalonEdit;

static class Program
{
    static int fehler;
    static void Pumpen()
    {
        var f = new DispatcherFrame();
        Dispatcher.CurrentDispatcher.BeginInvoke(DispatcherPriority.ApplicationIdle, () => f.Continue = false);
        Dispatcher.PushFrame(f);
    }

    // Wie eine echte Taste: erst PreviewKeyDown, und nur wenn niemand sie verbraucht, kommt das Zeichen an.
    static void Tippen(Window w, string text)
    {
        foreach (var c in text)
        {
            var ziel = Keyboard.FocusedElement;
            var taste = c == ' ' ? Key.Space : (Key)Enum.Parse(typeof(Key), char.ToUpperInvariant(c).ToString());
            var args = new KeyEventArgs(Keyboard.PrimaryDevice, PresentationSource.FromVisual(w), 0, taste) { RoutedEvent = Keyboard.PreviewKeyDownEvent };
            ziel.RaiseEvent(args);
            if (!args.Handled) TextCompositionManager.StartComposition(new TextComposition(InputManager.Current, ziel, c.ToString()));
            Pumpen();
        }
    }

    static void Pruefe(string name, bool ok, string info = "")
    {
        Console.WriteLine($"{(ok ? "OK " : "FEHLER")} {name} {info}");
        if (!ok) fehler++;
    }

    [STAThread]
    static int Main()
    {
        new Application { ShutdownMode = ShutdownMode.OnExplicitShutdown };
        foreach (var fall in new[] { "Code-Editor", "Eingabefeld", "Ausgabefeld", "Konsole ohne Fokus", "falsches Wort" })
        {
            var editor = new TextEditor { Height = 100, Text = "x = 1\n" };
            var eingabe = new TextBox { Text = "abc " };
            var ausgabe = new TextBox { IsReadOnly = true, Text = "fertig" };
            var konsole = new Border { Background = Brushes.Black, Child = ausgabe, Height = 80, Focusable = true };
            var raster = new StackPanel(); raster.Children.Add(editor); raster.Children.Add(eingabe); raster.Children.Add(konsole);
            var fenster = new Window { Content = raster, Width = 500, Height = 350 };
            ChiquitaChat.Anbinden(konsole, () => new ChiquitaKontext("PythonLab", "", "", ""));
            fenster.Show(); fenster.Activate(); Pumpen();

            if (fall is "Code-Editor" or "falsches Wort") { editor.TextArea.Focus(); editor.CaretOffset = editor.Document.TextLength; }
            else if (fall == "Eingabefeld") { eingabe.Focus(); eingabe.CaretIndex = eingabe.Text.Length; }
            else if (fall == "Ausgabefeld") ausgabe.Focus();
            else Keyboard.Focus(konsole);
            Pumpen();
            Tippen(fenster, fall == "falsches Wort" ? "chiquito" : "chiquita");

            bool offen = fenster.OwnedWindows.OfType<ChiquitaChat>().Any();
            Pruefe(fall + ": Chat", offen == (fall != "falsches Wort"), offen ? "offen" : "zu");
            string erwartet = fall == "falsches Wort" ? "x = 1\nchiquito" : "x = 1\n";
            Pruefe(fall + ": Editorinhalt", editor.Text == erwartet, "'" + editor.Text.Replace("\n", "\\n") + "'");
            Pruefe(fall + ": Eingabefeld", eingabe.Text == "abc ", "'" + eingabe.Text + "'");
            fenster.Close(); Pumpen();
        }
        return fehler;
    }
}
