using System.Text;
using System.Text.RegularExpressions;
using PythonLab.Engine;
using Xunit;
using Xunit.Abstractions;

namespace PythonLab.Tests;

/// <summary>
/// Der Python-Kurs (Prototyp: Lektion 1). Regeln von Willi: 8 Übungen je Lektion, Startcode ohne Lösungszeile
/// (nur „# Schreib hier deinen Code“), Musterlösung besteht die eigene Prüfung, Startcode nicht.
/// </summary>
public class LektionenTests
{
    readonly ITestOutputHelper log;
    public LektionenTests(ITestOutputHelper log) => this.log = log;

    static readonly Kurs Kurs = KursLader.Laden();

    public static IEnumerable<object[]> AlleAufgaben() =>
        Kurs.Lektionen.SelectMany(l => l.Aufgaben.Select(a => new object[] { a.Id }));

    static Aufgabe Finde(string id) => Kurs.Lektionen.SelectMany(l => l.Aufgaben).Single(a => a.Id == id);

    [Fact]
    public void Kurs_ist_vollstaendig()
    {
        Assert.NotEmpty(Kurs.Lektionen);
        Assert.NotEmpty(Kurs.Stufen);
        Assert.True(Kurs.Begriffe.Count >= 5);
        foreach (var l in Kurs.Lektionen)
        {
            Assert.False(string.IsNullOrWhiteSpace(l.Erklaerung), l.Id);
            Assert.False(string.IsNullOrWhiteSpace(l.Beispiel), l.Id);
            Assert.Equal(8, l.Aufgaben.Count);
            Assert.True(l.Quiz.Count >= 2, l.Id + " Quiz");
            Assert.Contains(Kurs.Stufen, s => s.Nummer == l.Stufe);
            foreach (var q in l.Quiz) Assert.InRange(q.Richtig, 0, q.Antworten.Count - 1);
            foreach (var a in l.Aufgaben)
            {
                Assert.NotEmpty(a.Tests);
                Assert.False(string.IsNullOrWhiteSpace(a.Tipp), a.Id + " Tipp");
            }
        }
        Assert.Equal(Kurs.Lektionen.Count, Kurs.Lektionen.Select(l => l.Id).Distinct().Count());
        Assert.Equal(Kurs.Lektionen.Sum(l => l.Aufgaben.Count), Kurs.Lektionen.SelectMany(l => l.Aufgaben).Select(a => a.Id).Distinct().Count());
    }

    [Fact]
    public void Lektion_1_ist_der_Python_Einstieg()
    {
        var l = Kurs.Lektionen[0];
        Assert.Equal("l01", l.Id);
        Assert.Contains("print", l.Beispiel);
        Assert.DoesNotContain("Console", l.Erklaerung + l.Beispiel);
        Assert.DoesNotContain(";", l.Beispiel.Split('\n').Where(z => !z.TrimStart().StartsWith('#')).Select(z => Regex.Replace(z, "\"[^\"]*\"", "")).Aggregate("", (x, y) => x + y));
    }

    [Theory]
    [MemberData(nameof(AlleAufgaben))]
    public void Startcode_ist_nur_der_Kommentar(string id)
    {
        var a = Finde(id);
        Assert.Equal("# Schreib hier deinen Code", a.Startcode.Trim());
    }

    [Theory]
    [MemberData(nameof(AlleAufgaben))]
    public void Startcode_enthaelt_keine_Zeile_der_Loesung(string id)
    {
        var a = Finde(id);
        var loesung = a.Loesung.Split('\n').Select(z => z.Trim()).Where(z => z.Length > 0 && !z.StartsWith('#')).ToHashSet();
        foreach (var z in a.Startcode.Split('\n').Select(z => z.Trim()).Where(z => z.Length > 0))
            Assert.DoesNotContain(z, loesung);
    }

    [Theory]
    [MemberData(nameof(AlleAufgaben))]
    public async Task Musterloesung_besteht_eigene_Pruefung(string id)
    {
        var a = Finde(id);
        var r = await AufgabenPruefer.PruefenAsync(a, a.Loesung);
        if (!r.Bestanden)
        {
            log.WriteLine(r.Titel + "\n" + r.Details);
            foreach (var m in r.Lauf?.Meldungen ?? Array.Empty<CompilerMeldung>()) log.WriteLine(m.Anzeige);
            log.WriteLine("Ausgabe:\n" + r.TatsaechlicheAusgabe);
        }
        Assert.True(r.Bestanden, $"{id}: {r.Titel} – {r.Details}");
        Assert.DoesNotContain("Hinweis zum Code", r.Details);
        Assert.NotNull(r.Lauf);
        var letzter = a.Tests[^1];
        Assert.True(
            AufgabenPruefer.Vergleichen(letzter.Erwartet, r.Lauf!.Ausgabe, a.Vergleich == "lenient").Gleich,
            $"{id}: die zurückgegebene Ausgabe passt nicht zum letzten Test.\n{r.Lauf.Ausgabe}");
    }

    [Theory]
    [MemberData(nameof(AlleAufgaben))]
    public async Task Startcode_besteht_nicht(string id)
    {
        var a = Finde(id);
        var r = await AufgabenPruefer.PruefenAsync(a, a.Startcode);
        Assert.False(r.Bestanden, id + ": der Startcode darf die Aufgabe noch nicht lösen");
        Assert.NotEqual(Ausgang.Kompilierfehler, r.Lauf?.Ausgang);   // der Startcode selbst ist gültiges Python
    }

    /// <summary>Wer die erwartete Ausgabe nur abtippt, obwohl gerechnet werden soll, besteht nicht.</summary>
    [Theory]
    [MemberData(nameof(AlleAufgaben))]
    public async Task Abgetippte_Ausgabe_besteht_nur_ohne_Rechen_Anforderung(string id)
    {
        var a = Finde(id);
        var zeilen = AufgabenPruefer.Zeilen(a.Tests[^1].Erwartet);
        string abgetippt = string.Join("\n", zeilen.Select(z => "print(" + System.Text.Json.JsonSerializer.Serialize(z) + ")")) + "\n";
        var r = await AufgabenPruefer.PruefenAsync(a, abgetippt);
        if (a.Anforderungen.Count > 0) Assert.False(r.Bestanden, id + ": reines Abtippen darf nicht reichen");
        else Assert.True(r.Bestanden, id + ": " + r.Details);
    }

    [Fact]
    public async Task Alle_Beispiele_laufen_fehlerfrei()
    {
        foreach (var l in Kurs.Lektionen)
        {
            var r = await CodeAusfuehrer.AusfuehrenAsync(l.Beispiel, new Laufoptionen { Eingabe = l.BeispielEingabe, Zeitlimit = TimeSpan.FromSeconds(5) });
            Assert.True(r.Erfolgreich, $"{l.Id}: {r.Ausgang} {r.FehlerText} {string.Join("; ", r.Meldungen.Select(m => m.Anzeige))}");
        }
    }

    [Fact]
    public void Json_ist_valide_und_mit_echten_Umlauten()
    {
        using var s = typeof(KursLader).Assembly.GetManifestResourceStream(KursLader.RessourcenName)!;
        using var r = new StreamReader(s, Encoding.UTF8);
        string json = r.ReadToEnd();
        using var _ = System.Text.Json.JsonDocument.Parse(json);
        Assert.DoesNotContain("Uebung", json);
        Assert.DoesNotContain("fuer ", json);
    }
}
