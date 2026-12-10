using System;
using System.Linq;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Threading;
using GeringDigital.Chiquita;

static class Program
{
    static void Pumpen()
    {
        var f = new DispatcherFrame();
        Dispatcher.CurrentDispatcher.BeginInvoke(DispatcherPriority.ApplicationIdle, () => f.Continue = false);
        Dispatcher.PushFrame(f);
    }

    [STAThread]
    static int Main()
    {
        new Application { ShutdownMode = ShutdownMode.OnExplicitShutdown };
        int fehler = 0;
        foreach (var fall in new[] { "Beschriftung", "freie Fläche", "Ausgabefeld", "ohne Klick im Editor", "direkter Fokus" })
        {
            var editor = new TextBox();
            var text = new TextBlock { Text = "Bereit." };
            var feld = new TextBox { IsReadOnly = true };
            var inhalt = new StackPanel(); inhalt.Children.Add(text); inhalt.Children.Add(feld);
            var konsole = new Border { Background = Brushes.Black, Child = inhalt, Height = 150 };
            var raster = new StackPanel(); raster.Children.Add(editor); raster.Children.Add(konsole);
            var fenster = new Window { Content = raster, Width = 500, Height = 300 };
            ChiquitaChat.Anbinden(konsole, () => new ChiquitaKontext("PythonLab", "", "", ""));
            fenster.Show(); fenster.Activate(); Pumpen();
            Keyboard.Focus(editor); Pumpen();

            UIElement ziel = fall switch { "Beschriftung" => text, "freie Fläche" => konsole, "Ausgabefeld" => feld, _ => null };
            if (ziel != null)
            {
                ziel.RaiseEvent(new MouseButtonEventArgs(Mouse.PrimaryDevice, 0, MouseButton.Left) { RoutedEvent = UIElement.PreviewMouseDownEvent });
                Pumpen();
            }
            if (fall == "direkter Fokus") { Keyboard.Focus(feld); Pumpen(); }
            Console.WriteLine($"   {fall}: aktiv={fenster.IsActive} Fokus vor Tippen={(Keyboard.FocusedElement == editor ? "Editor" : Keyboard.FocusedElement?.GetType().Name)}");
            int gesehen = 0; fenster.PreviewKeyDown += (_, e) => { gesehen++; };
            foreach (var c in "chiquita")
            {
                var taste = (Key)Enum.Parse(typeof(Key), char.ToUpperInvariant(c).ToString());
                InputManager.Current.ProcessInput(new KeyEventArgs(Keyboard.PrimaryDevice, PresentationSource.FromVisual(fenster), 0, taste) { RoutedEvent = Keyboard.PreviewKeyDownEvent });
                Pumpen();
            }
            bool offen = fenster.OwnedWindows.OfType<ChiquitaChat>().Any();
            bool soll = ziel != null || fall == "direkter Fokus";
            Console.WriteLine($"   Tasten gesehen: {gesehen}");
            Console.WriteLine($"{(offen == soll ? "OK " : "FEHLER")} {fall}: Chat {(offen ? "offen" : "zu")} (Fokus: {Keyboard.FocusedElement?.GetType().Name})");
            if (offen != soll) fehler++;
            fenster.Close(); Pumpen();
        }
        return fehler;
    }
}
