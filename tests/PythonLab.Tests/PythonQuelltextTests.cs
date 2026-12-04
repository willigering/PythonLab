using System.Text.RegularExpressions;
using System.Xml.Linq;
using PythonLab.Engine;
using Xunit;

namespace PythonLab.Tests;

/// <summary>Der kleine Python-Scanner (Strings, Kommentare, Klammern, logische Zeilen) und die Prüf-Helfer darauf.</summary>
public class PythonQuelltextTests
{
    [Theory]
    [InlineData("print(\"a # b\")  # Kommentar|", true)]
    [InlineData("print(\"a # b|\")", true)]
    [InlineData("print(\"a\")|", false)]
    [InlineData("x = 'it''s|'", true)]
    [InlineData("s = f\"{name|}\"", true)]
    [InlineData("s = \"\"\"\nmehrere|\nZeilen\"\"\"", true)]
    [InlineData("s = \"\"\"\nZeilen\"\"\"\nx|", false)]
    [InlineData("s = r\"C:\\pfad|\"", true)]
    [InlineData("# nur Kommentar|", true)]
    [InlineData("x = 1|", false)]
    [InlineData("print(\"offen|", true)]   // offener String: tolerant
    public void String_oder_Kommentar(string code, bool erwartet)
    {
        int pos = code.IndexOf('|');
        Assert.Equal(erwartet, PythonQuelltext.InStringOderKommentar(code.Remove(pos, 1), pos));
    }

    [Fact]
    public void Kommentare_entfernen_laesst_Strings_stehen()
    {
        string code = "print(\"# kein Kommentar\")  # weg\n# ganze Zeile weg\nx = 1\n";
        string ohne = PythonQuelltext.OhneKommentare(code);
        Assert.Contains("\"# kein Kommentar\"", ohne);
        Assert.DoesNotContain("weg", ohne);
        Assert.Contains("x = 1", ohne);
    }

    [Fact]
    public void Logische_Zeilen_verbinden_Klammern_und_Backslash()
    {
        string code = "print(1,\n      2)\nx = 1 + \\\n    2\n\n# Kommentar\ny = [\n  3,\n]\n";
        var a = PythonQuelltext.Anweisungen(code).Select(z => Regex.Replace(z, @"\s+", " ").Trim()).Where(z => z.Length > 0).ToList();
        Assert.Equal(new[] { "print(1, 2)", "x = 1 + \\ 2", "y = [ 3, ]" }, a.Where(z => !z.StartsWith('#')));
    }

    [Fact]
    public void Klammerebenen_ignorieren_Strings_und_Kommentare()
    {
        string code = "print(\"(\")  # )\nf(a[1])";
        var ebenen = PythonQuelltext.Klammerebenen(code);
        Assert.Equal(0, ebenen[code.IndexOf('(')]);
        Assert.False(ebenen.ContainsKey(code.IndexOf("\"(\"") + 1));     // Klammer im String zählt nicht
        Assert.Equal(1, ebenen[code.IndexOf('[')]);
    }

    [Theory]
    [InlineData("print(\"8760\")", true)]
    [InlineData("print('a', \"b\")", true)]
    [InlineData("print()", true)]
    [InlineData("print(8760)", true)]
    [InlineData("print(365 * 24)", false)]
    [InlineData("print(f\"{x}\")", false)]
    [InlineData("print(f\"fest\")", true)]
    [InlineData("print(name)", false)]
    [InlineData("x = 3", false)]
    public void Nur_feste_Ausgabe(string anweisung, bool erwartet) =>
        Assert.Equal(erwartet, AufgabenPruefer.NurFesteAusgabe(anweisung));
}

/// <summary>Syntaxhervorhebung (Ressourcen/PythonDunkel.xshd): gültiges XML, alle Regex kompilieren, Farben wie im Design.</summary>
public class SyntaxfarbenTests
{
    static string Xshd()
    {
        var d = new DirectoryInfo(AppContext.BaseDirectory);
        while (d != null && !File.Exists(Path.Combine(d.FullName, "PythonLab.sln"))) d = d.Parent;
        return File.ReadAllText(Path.Combine(d!.FullName, "src", "PythonLab", "Ressourcen", "PythonDunkel.xshd"));
    }

    [Fact]
    public void Alle_Regex_kompilieren()
    {
        var doc = XDocument.Parse(Xshd());
        XNamespace ns = "http://icsharpcode.net/sharpdevelop/syntaxdefinition/2008";
        Assert.StartsWith("Python", (string?)doc.Root!.Attribute("name"));
        int n = 0;
        foreach (var e in doc.Descendants())
            foreach (var attr in new[] { "begin", "end" })
                if (e.Attribute(attr) is { } a) { _ = new Regex(a.Value); n++; }
        foreach (var r in doc.Descendants(ns + "Rule")) { _ = new Regex(r.Value.Trim()); n++; }
        Assert.True(n > 5);
    }

    [Fact]
    public void Schluesselwoerter_und_Farben()
    {
        string x = Xshd();
        foreach (var w in new[] { "def", "class", "import", "lambda", "None", "True", "False", "if", "elif", "while", "for", "return", "print", "input" })
            Assert.Contains($"<Word>{w}</Word>", x);
        Assert.Contains("#FFD43B", x, StringComparison.OrdinalIgnoreCase);   // Python-Gelb
        Assert.DoesNotContain("<Word>foreach</Word>", x);
    }
}

/// <summary>KI-Hilfe und Feedback tragen Sprache und App mit – der gemeinsame Server kann so Python und C# unterscheiden.</summary>
public class SpracheImServerTests
{
    static KiAnfrage Anfrage() => new("Gib 8760 aus.", "print(8760)", "8760", "8760", "Hinweis", false, "0.1.0");

    [Fact]
    public void Ki_Json_sagt_Python()
    {
        var o = System.Text.Json.Nodes.JsonNode.Parse(KiHilfe.Json(Anfrage()))!.AsObject();
        Assert.Equal("python", (string?)o["language"]);
        Assert.Equal(Produkt.Name, (string?)o["app"]);
        Assert.StartsWith("Programmiersprache: Python", (string?)o["task"]);   // Rückfall für den alten Server
    }

    [Fact]
    public void Feedback_Json_nennt_die_App()
    {
        var d = new FeedbackDaten("Idee", "Text", "", "0.1.0", "Windows 11");
        using var doc = System.Text.Json.JsonDocument.Parse(Feedback.Json(d));
        Assert.Equal(Produkt.Name, doc.RootElement.GetProperty("app").GetString());
    }

    [Fact]
    public void Produkt_Konstanten()
    {
        Assert.Equal("PythonLab", Produkt.Name);
        Assert.Equal("PY", Produkt.Kuerzel);
        Assert.Equal("python", Produkt.SprachKennung);
        Assert.Equal("PythonLab", Produkt.DatenOrdner);
        Assert.Contains("Willi Gering", Produkt.Entwickler);
    }
}
