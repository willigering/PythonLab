using System.Text;
using System.Text.Json;
using PythonLab.Engine;
using Xunit;

namespace PythonLab.Tests;

/// <summary>
/// Reiter „Freie Aufgaben“: Status-Logik (Start, Überspringen, Speichern) – unabhängig vom Inhalt des Katalogs.
/// </summary>
public class FreieAufgabenTests
{
    static readonly FreieAufgabenKatalog Katalog = FreieAufgabenLader.Laden();

    static string RohJson()
    {
        using var s = typeof(FreieAufgabenLader).Assembly.GetManifestResourceStream(FreieAufgabenLader.RessourcenName)!;
        using var r = new StreamReader(s, Encoding.UTF8);
        return r.ReadToEnd();
    }

    /// <summary>Im Prototyp ist der Katalog noch leer (die freien Python-Aufgaben kommen mit dem vollen Kurs).
    /// Laden darf trotzdem nicht scheitern.</summary>
    [Fact]
    public void Leerer_Katalog_laedt()
    {
        Assert.NotNull(Katalog);
        Assert.All(Katalog.Alle, a => Assert.False(string.IsNullOrWhiteSpace(a.Loesung)));
        using var _ = JsonDocument.Parse(RohJson());
    }


    static FreieStufe TestStufe(int n) => new() { Id = "t", Titel = "Test", Aufgaben = Enumerable.Range(1, n).Select(i => new Aufgabe { Id = "a" + i }).ToList() };

    [Fact]
    public void Start_ist_erste_offene_Aufgabe()
    {
        var s = TestStufe(4);
        Assert.Equal("a1", FreieAufgabenStatus.Start(s, new HashSet<string>())!.Id);
        Assert.Equal("a3", FreieAufgabenStatus.Start(s, new HashSet<string> { "a1", "a2" })!.Id);
        Assert.Equal("a1", FreieAufgabenStatus.Start(s, new HashSet<string> { "a1", "a2", "a3", "a4" })!.Id);
        Assert.Null(FreieAufgabenStatus.Start(TestStufe(0), new HashSet<string>()));
    }

    [Fact]
    public void Ueberspringen_fuehrt_zur_naechsten_offenen_Aufgabe()
    {
        var s = TestStufe(5);
        var erledigt = new HashSet<string> { "a2", "a3" };
        Assert.Equal("a4", FreieAufgabenStatus.Naechste(s, s.Aufgaben[0], erledigt)!.Id);   // erledigte werden übersprungen
        Assert.Equal("a1", FreieAufgabenStatus.Naechste(s, s.Aufgaben[4], erledigt)!.Id);   // am Ende geht es vorn weiter
        Assert.Equal("a5", FreieAufgabenStatus.Naechste(s, s.Aufgaben[3], erledigt)!.Id);
        // Alles erledigt: einfach der Reihe nach weiter
        var alle = s.Aufgaben.Select(a => a.Id).ToHashSet();
        Assert.Equal("a3", FreieAufgabenStatus.Naechste(s, s.Aufgaben[1], alle)!.Id);
        Assert.Equal("a1", FreieAufgabenStatus.Naechste(s, s.Aufgaben[4], alle)!.Id);
        Assert.Null(FreieAufgabenStatus.Naechste(TestStufe(1), TestStufe(1).Aufgaben[0], erledigt));
    }

    [Fact]
    public void Erledigt_zaehlt_nur_Aufgaben_der_Stufe()
    {
        var s = TestStufe(3);
        var erledigt = new HashSet<string> { "a1", "a3", "fremd" };
        Assert.Equal(2, FreieAufgabenStatus.Erledigt(s, erledigt));
        Assert.False(FreieAufgabenStatus.AlleErledigt(s, erledigt));
        erledigt.Add("a2");
        Assert.True(FreieAufgabenStatus.AlleErledigt(s, erledigt));
    }

    [Fact]
    public void Erledigte_freie_Aufgaben_werden_gespeichert_und_geladen()
    {
        var f = new Fortschritt();
        f.ErledigteFreieAufgaben.Add("fl01");
        f.ErledigteFreieAufgaben.Add("fs12");
        f.LetzteFreieAufgabe = "fs12";
        var geladen = Fortschritt.AusJson(f.LernstandJson());
        Assert.Equal(new[] { "fl01", "fs12" }, geladen.ErledigteFreieAufgaben.OrderBy(x => x));
        Assert.Equal("fs12", geladen.LetzteFreieAufgabe);
        // Freie Aufgaben zählen nicht als gelöste Lektionsaufgaben (Fortschritt und Erfolge der Lektionen bleiben unverändert).
        Assert.Empty(geladen.GeloesteAufgaben);
    }

    [Fact]
    public void Alter_Lernstand_ohne_freie_Aufgaben_laedt()
    {
        var f = Fortschritt.AusJson("{\"GeloesteAufgaben\":[\"l01a1\"]}");
        Assert.NotNull(f.ErledigteFreieAufgaben);
        Assert.Empty(f.ErledigteFreieAufgaben);
        var g = Fortschritt.AusJson("{\"ErledigteFreieAufgaben\":null,\"LetzteFreieAufgabe\":\"  \"}");
        Assert.NotNull(g.ErledigteFreieAufgaben);
        Assert.Null(g.LetzteFreieAufgabe);
    }
}
