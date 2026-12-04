using System.Text;
using System.Text.RegularExpressions;
using PythonLab.Engine;
using Xunit;

namespace PythonLab.Tests;

/// <summary>
/// Aufgabentexte nennen nur das Ziel, nicht den Lösungsweg (Wunsch von Willi, Nov 2026):
/// keine Syntax, Operatoren, Methoden, Format-Angaben oder Schleifenarten, die die Lösung verraten.
/// Ausnahmen stehen mit Begründung in <see cref="Erlaubt"/>. Geprüft wird der Aufgabentext ohne die Codeblöcke mit der
/// erwarteten Ausgabe (die darf natürlich Zeichen wie * enthalten).
/// </summary>
public class AufgabentextTests
{
    static readonly Kurs Kurs = Lade();

    static Kurs Lade()
    {
        using var s = typeof(KursLader).Assembly.GetManifestResourceStream(KursLader.RessourcenName)!;
        using var r = new StreamReader(s, Encoding.UTF8);
        return KursLader.AusJson(r.ReadToEnd());
    }

    /// <summary>Lektionsaufgaben und freie Aufgaben – für beide gelten dieselben Regeln.</summary>
    static IEnumerable<Aufgabe> Alle => Kurs.Lektionen.SelectMany(l => l.Aufgaben).Concat(FreieAufgabenLader.Laden().Alle);

    /// <summary>Verräterische Bausteine (Name → Muster).</summary>
    static readonly (string Name, string Muster)[] Verraeter =
    {
        ("print", @"\bprint\b"), ("input", @"\binput\b"), ("range", @"\brange\b"), ("len", @"\blen\s*\("),
        ("f-String", @"\bf-?String|\bf"""), ("+=", @"\+="), ("**", @"\*\*"), ("//", @"(?<!:)//"), (@"\n", @"\\n"),
        ("sep=/end=", @"\b(sep|end)\s*="), ("int()/str()/float()", @"\b(int|str|float)\s*\("), ("Modulo", @"`%`|%\s*\d"),
        ("for-Schleife", @"\bfor\b[`-]*\s*-?Schleife|`for`|\bfor\s+\w+\s+in\b"), ("while-Schleife", @"\bwhile\b[`-]*\s*-?Schleife|`while`"),
        ("if/elif/else", @"`(if|elif|else)`|\b(elif)\b"), ("def/return", @"\b(def|return|lambda)\b"),
        ("Methoden", @"\.(upper|lower|split|join|strip|replace|append|format)\b"), ("Operator *", @"`\*`|\d\s*\*\s*\d"),
        ("Komma-Trick", @"Komma(s)?\s+trenn|mehrere Werte"),
    };

    /// <summary>Ausnahmen mit Begründung (aktuell keine: alle Aufgabentexte kommen ohne verratene Bausteine aus).</summary>
    static readonly Dictionary<string, (string[] Namen, string Grund)> Erlaubt = new()
    {
    };

    [Fact]
    public void Aufgabentexte_verraten_keine_Loesung()
    {
        var fehler = new List<string>();
        foreach (var a in Alle)
            foreach (var (name, muster) in Verraeter)
            {
                if (!Regex.IsMatch(OhneAusgabeBloecke(a.Aufgabentext), muster)) continue;
                if (Erlaubt.TryGetValue(a.Id, out var e) && e.Namen.Contains(name)) continue;
                fehler.Add($"{a.Id}: „{name}“ im Aufgabentext");
            }
        Assert.True(fehler.Count == 0, string.Join(Environment.NewLine, fehler));
    }

    static string OhneAusgabeBloecke(string text) => Regex.Replace(text ?? "", "```[\\s\\S]*?```", "");

    [Fact]
    public void Ausnahmen_sind_noch_noetig()
    {
        foreach (var (id, (namen, grund)) in Erlaubt)
        {
            Assert.False(string.IsNullOrWhiteSpace(grund));
            var a = Alle.Single(x => x.Id == id);
            foreach (var n in namen)
                Assert.Matches(Verraeter.Single(v => v.Name == n).Muster, a.Aufgabentext);
        }
    }

    /// <summary>Tipps zeigen die Richtung, verraten aber nicht die Lösung; Meldungen sind Stupser ohne fertigen Code.</summary>
    [Fact]
    public void Tipps_und_Meldungen_ohne_fertige_Syntax()
    {
        // Tipps dürfen die Richtung zeigen (z. B. „print“), aber keinen fertigen Code wie print("…") oder 365 * 24.
        string[] tippMuster = { @"print\s*\(\s*[""']", @"\d+\s*\*\s*\d+", @"\+=", @"\\n", @"\bsep\s*=", @"\bend\s*=", @"\bfor\s+\w+\s+in\b", @"\.append\s*\(" };
        string[] meldungMuster = tippMuster.Concat(new[] { @"\w\s*=\s*\d+\s*$", @"\[\s*i\s*\]", @"\bBenutze\b" }).ToArray();
        var fehler = new List<string>();
        foreach (var a in Alle)
        {
            foreach (var m in tippMuster)
                if (Regex.IsMatch(a.Tipp, m)) fehler.Add($"{a.Id}: Tipp enthält {m}");
            foreach (var r in a.Anforderungen)
                foreach (var m in meldungMuster)
                    if (Regex.IsMatch(r.Meldung, m)) fehler.Add($"{a.Id}: Meldung „{r.Meldung}“ enthält {m}");
        }
        Assert.True(fehler.Count == 0, string.Join(Environment.NewLine, fehler));
    }
}
