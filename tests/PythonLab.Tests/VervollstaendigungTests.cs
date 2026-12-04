using PythonLab.Engine;
using Xunit;

namespace PythonLab.Tests;

/// <summary>
/// Autovervollständigung mit Jedi – Verhalten wie IntelliSense in Visual Studio: alphabetische Liste, gefiltert,
/// bester Treffer vorausgewählt, eigene Variablen/Funktionen dabei, Codeausschnitte (pr, for, if, def, while).
/// Braucht ein Python mit Jedi (PYTHONLAB_PYTHON oder python-laufzeit).
/// </summary>
[Collection("Jedi")]
public class VervollstaendigungTests
{
    static async Task<VervollstaendigungsListe> An(string code, char? zeichen = null)
    {
        int pos = code.IndexOf('|');
        Assert.True(pos >= 0, "Testcode braucht | als Cursor");
        var l = await Vervollstaendigung.Standard.VorschlaegeAsync(code.Remove(pos, 1), pos, zeichen);
        Assert.NotNull(l);
        return l!;
    }

    static Task<VervollstaendigungsListe?> Roh(string code, char? zeichen = null)
    {
        int pos = code.IndexOf('|');
        return Vervollstaendigung.Standard.VorschlaegeAsync(code.Remove(pos, 1), pos, zeichen);
    }

    static Vorschlag? Finde(VervollstaendigungsListe? l, string anzeige) => l?.Vorschlaege.FirstOrDefault(v => v.Anzeige == anzeige);

    [Fact]
    public async Task Eigene_Variable_ist_dabei_und_vorausgewaehlt()
    {
        Vervollstaendigung.ZuletztVergessen();
        var l = await An("alter = 31\nname = \"Lena\"\nprint(a|)", 'a');
        var alter = Finde(l, "alter");
        Assert.NotNull(alter);
        Assert.True(alter!.Eigen);
        Assert.Equal(VorschlagArt.Variable, alter.Art);
        Assert.Equal("eigene Variable", alter.ArtText);
        Assert.Equal("alter", l.Filtern("al").Auswahl?.Anzeige);
        Assert.NotNull(Finde(l, "abs"));                    // Builtins sind auch da
        Assert.False(Finde(l, "abs")!.Eigen);
    }

    [Theory]
    [InlineData("stadt = \"Berlin\"\ns|", 's', "sta", "stadt")]
    [InlineData("summe = 0\nfor i in range(3):\n    su|", 's', "su", "summe")]
    [InlineData("def verdopple(wert):\n    return w|", 'w', "we", "wert")]
    [InlineData("def verdopple(wert):\n    return wert * 2\n\nprint(ver|)", 'v', "verd", "verdopple")]
    [InlineData("class Tier:\n    pass\n\nT|", 'T', "Ti", "Tier")]
    [InlineData("p|", 'p', "pri", "print")]
    [InlineData("name = \"x\"\nname.u|", 'u', "up", "upper")]
    [InlineData("zahlen = [3, 1]\nzahlen.|", '.', "app", "append")]
    public async Task Vorauswahl_wie_Visual_Studio(string code, char? zeichen, string getippt, string erwartet)
    {
        Vervollstaendigung.ZuletztVergessen();
        var l = await An(code, zeichen);
        var f = l.Filtern(getippt);
        Assert.Equal(erwartet, f.Auswahl?.Anzeige);
        Assert.Contains(f.Auswahl!, f.Sichtbar);
    }

    [Fact]
    public async Task Liste_ist_alphabetisch_und_gefiltert()
    {
        Vervollstaendigung.ZuletztVergessen();
        var l = await An("stadt = \"Berlin\"\ns|", 's');
        var sortiert = l.Vorschlaege.Select(v => v.SortText).OrderBy(x => x, StringComparer.OrdinalIgnoreCase).ThenBy(x => x, StringComparer.Ordinal);
        Assert.Equal(sortiert, l.Vorschlaege.Select(v => v.SortText));
        var f = l.Filtern("st");
        Assert.All(f.Sichtbar, v => Assert.NotNull(VervollstaendigungsListe.Trefferart(v.FilterText, "st")));
        Assert.Contains(f.Sichtbar, v => v.Anzeige == "staticmethod");
        Assert.Contains(f.Sichtbar, v => v.Anzeige == "str");
        Assert.Equal("stadt", l.Filtern("sta").Auswahl?.Anzeige);   // staticmethod steht alphabetisch davor – Vorauswahl ist trotzdem stadt
    }

    [Fact]
    public async Task Nach_dem_Punkt_kommen_Methoden_des_Typs()
    {
        var l = await An("name = \"Lena\"\nname.|", '.');
        var upper = Finde(l, "upper");
        Assert.NotNull(upper);
        Assert.Equal(VorschlagArt.Methode, upper!.Art);
        Assert.Null(Finde(l, "print"));                     // keine Builtins hinter dem Punkt
        Assert.Null(Finde(l, "if"));
        Assert.Contains("upper", await upper.BeschreibungAsync());
        // Unterstrich-Namen erst, wenn man _ tippt
        Assert.DoesNotContain(l.Filtern("").Sichtbar, v => v.Anzeige.StartsWith('_'));
        Assert.Contains(l.Filtern("__").Sichtbar, v => v.Anzeige == "__len__");
    }

    [Fact]
    public async Task Module_aus_der_Standardbibliothek()
    {
        var l = await An("import math\nmath.|", '.');
        Assert.NotNull(Finde(l, "sqrt"));
        Assert.NotNull(Finde(l, "pi"));
    }

    [Fact]
    public async Task Keine_Vorschlaege_in_Strings_Kommentaren_und_Zahlen()
    {
        Assert.Null(await Roh("print(\"Hallo a|\")", 'a'));
        Assert.Null(await Roh("# ein Kommentar a|", 'a'));
        Assert.Null(await Roh("x = 3.|", '.'));
        Assert.Null(await Roh("def ne|", 'e'));             // neuer Name: nichts aufdrängen
    }

    [Fact]
    public async Task Neuer_Name_nach_for_ist_nur_Vorschlagsmodus()
    {
        var l = await Roh("for z|", 'z');
        Assert.True(l == null || l.Vorschlagsmodus);
    }

    [Fact]
    public async Task Zuletzt_benutzter_Eintrag_gewinnt_bei_Gleichstand()
    {
        Vervollstaendigung.ZuletztVergessen();
        var l = await An("zahl1 = 1\nzahl2 = 2\nprint(z|)", 'z');
        Assert.Equal("zahl1", l.Filtern("zah").Auswahl?.Anzeige);
        Vervollstaendigung.Benutzt(l.Vorschlaege.First(v => v.Anzeige == "zahl2"));
        Assert.Equal("zahl2", l.Filtern("zah").Auswahl?.Anzeige);
        Assert.Equal("zahl1", l.Filtern("zahl1").Auswahl?.Anzeige);   // exakter Treffer schlägt „zuletzt benutzt“
        Vervollstaendigung.ZuletztVergessen();
    }

    [Fact]
    public async Task Genau_getipptes_Kuerzel_waehlt_den_Ausschnitt()
    {
        Vervollstaendigung.ZuletztVergessen();
        var l = await An("p|", 'p');
        var pr = l.Filtern("pr").Auswahl;
        Assert.Equal(VorschlagArt.Codeausschnitt, pr?.Art);          // pr → Tab Tab → print()
        Assert.Equal("print", l.Filtern("pri").Auswahl?.Anzeige);
    }

    [Fact]
    public async Task Codeausschnitte_stehen_in_der_Liste_nur_am_Anweisungsanfang()
    {
        var l = await An("p|", 'p');
        var ausschnitt = l.Vorschlaege.FirstOrDefault(v => v.Art == VorschlagArt.Codeausschnitt && v.Anzeige == "pr");
        Assert.NotNull(ausschnitt);
        Assert.Contains("print", await ausschnitt!.BeschreibungAsync());
        // „for“ ist auch ein Schlüsselwort: in der Liste steht es einmal, Tab Tab erweitert trotzdem
        var f = await An("f|", 'f');
        Assert.Single(f.Vorschlaege, v => v.Anzeige == "for");
        Assert.True(Codeausschnitte.KannErweitern("for", 3, out _, out _));
        var mitten = await An("x = p|", 'p');
        Assert.DoesNotContain(mitten.Vorschlaege, v => v.Art == VorschlagArt.Codeausschnitt);
    }

    [Fact]
    public async Task Abbrechbar_und_parallel()
    {
        using var cts = new CancellationTokenSource();
        cts.Cancel();
        await Assert.ThrowsAnyAsync<OperationCanceledException>(() =>
            Vervollstaendigung.Standard.VorschlaegeAsync("import math\nmath.", 17, '.', cts.Token));
        var aufgaben = Enumerable.Range(0, 6).Select(_ => An("import math\nmath.|", '.')).ToArray();
        foreach (var r in await Task.WhenAll(aufgaben)) Assert.NotNull(Finde(r, "sqrt"));
    }

    // ---------------- ohne Jedi ----------------

    [Theory]
    [InlineData("print", "print", 0)]
    [InlineData("print", "Print", 1)]
    [InlineData("print", "pri", 2)]
    [InlineData("isinstance", "isin", 2)]
    [InlineData("vorname_kunde", "vk", 4)]
    [InlineData("vorname_kunde", "kunde", 5)]
    [InlineData("StringBuilder", "SB", 4)]
    [InlineData("print", "xyz", null)]
    public void Trefferarten(string kandidat, string muster, int? rang) =>
        Assert.Equal(rang, VervollstaendigungsListe.Trefferart(kandidat, muster));
}

public class CodeausschnittTests
{
    [Fact]
    public void Pr_wird_zu_print_mit_Cursor_in_den_Klammern()
    {
        string code = "    pr";
        Assert.True(Codeausschnitte.KannErweitern(code, code.Length, out var a, out int start));
        Assert.Equal(4, start);
        var (text, cursor, felder) = a!.Erweitere();
        Assert.Equal("print()", text);
        Assert.Equal("print(".Length, cursor);
        Assert.Empty(felder);
    }

    [Fact]
    public void For_hat_Felder_und_Einrueckung()
    {
        var (text, cursor, felder) = Codeausschnitte.Finde("for")!.Erweitere("    ", "    ");
        Assert.Equal("for i in range(10):\n        ", text);
        Assert.Equal(2, felder.Count);
        Assert.Equal("i", text.Substring(felder[0].Start, felder[0].Laenge));
        Assert.Equal("10", text.Substring(felder[1].Start, felder[1].Laenge));
        Assert.Equal(text.Length, cursor);
    }

    [Theory]
    [InlineData("pr"), InlineData("inp"), InlineData("for"), InlineData("fore"), InlineData("if"), InlineData("elif"), InlineData("else"),
     InlineData("ife"), InlineData("while"), InlineData("def"), InlineData("try"), InlineData("class"), InlineData("main")]
    public async Task Jeder_Ausschnitt_ergibt_gueltigen_Python_Code(string kuerzel)
    {
        var (text, _, _) = Codeausschnitte.Finde(kuerzel)!.Erweitere();
        // Leere Blöcke mit „pass“ füllen, Platzhalter-Namen definieren
        // Leere (nur eingerückte) Zeilen mit „pass“ füllen – mit derselben Einrückung
        var zeilen = text.Split('\n').Select(z => z.Length > 0 && z.Trim().Length == 0 ? z + "pass" : z).ToList();
        if (zeilen[^1].TrimEnd().EndsWith(':')) zeilen.Add(new string(' ', zeilen[^1].Length - zeilen[^1].TrimStart().Length + 4) + "pass");
        string code = string.Join("\n", zeilen) + "\n";
        code = kuerzel switch
        {
            "elif" or "else" => "if False:\n    pass\n" + code,
            _ => code,
        };
        var meldungen = await CodeAusfuehrer.SyntaxPruefenAsync(code);
        Assert.True(meldungen.Count == 0, kuerzel + ":\n" + code + "\n" + string.Join("; ", meldungen.Select(m => m.Anzeige)));
    }

    [Theory]
    [InlineData("x = pr", false)]       // nicht am Anweisungsanfang
    [InlineData("prx", false)]          // kein Kürzel
    [InlineData("# pr", false)]         // Kommentar
    [InlineData("s = \"\"\"\npr", false)] // in einem mehrzeiligen String
    [InlineData("  if", true)]
    [InlineData("def", true)]
    [InlineData("    while", true)]
    public void Erweitern_nur_wo_es_passt(string code, bool erwartet) =>
        Assert.Equal(erwartet, Codeausschnitte.KannErweitern(code, code.Length, out _, out _));

    [Fact]
    public void Tab_mitten_im_Wort_erweitert_nicht()
    {
        Assert.False(Codeausschnitte.KannErweitern("prx", 2, out _, out _));
        Assert.False(Codeausschnitte.KannErweitern("", 0, out _, out _));
    }
}
