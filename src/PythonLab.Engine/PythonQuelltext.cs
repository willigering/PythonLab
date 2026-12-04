using System.Text;

namespace PythonLab.Engine;

/// <summary>Art eines Abschnitts im Python-Quelltext.</summary>
public enum AbschnittArt { Code, Kommentar, Text }

/// <summary>
/// Kleiner, robuster Scanner für Python-Quelltext (ohne Python-Prozess): erkennt Kommentare (#) und Strings
/// ('…', "…", '''…''', """…""", mit Präfixen r/b/f/u/rb/fr …). Reicht für Autovervollständigung, Klammerfarben,
/// Codeausschnitte und die Code-Anforderungen der Prüfung. Unvollständiger Code (offener String) wird toleriert.
/// </summary>
public static class PythonQuelltext
{
    public readonly record struct Abschnitt(AbschnittArt Art, int Start, int Ende)
    {
        public int Laenge => Ende - Start;
    }

    static bool IstPraefix(string p)
    {
        p = p.ToLowerInvariant();
        return p is "r" or "u" or "b" or "f" or "br" or "rb" or "fr" or "rf" or "t" or "tr" or "rt";
    }

    /// <summary>Zerlegt den Code in Code-, Kommentar- und Text(String)-Abschnitte (lückenlos, in Reihenfolge).</summary>
    public static List<Abschnitt> Zerlegen(string code)
    {
        code ??= "";
        var liste = new List<Abschnitt>();
        int n = code.Length, i = 0, codeStart = 0;
        void CodeBis(int ende) { if (ende > codeStart) liste.Add(new(AbschnittArt.Code, codeStart, ende)); }
        while (i < n)
        {
            char c = code[i];
            if (c == '#')
            {
                CodeBis(i);
                int ende = code.IndexOf('\n', i);
                if (ende < 0) ende = n;
                liste.Add(new(AbschnittArt.Kommentar, i, ende));
                i = codeStart = ende;
                continue;
            }
            if (c == '\'' || c == '"')
            {
                // Präfix (r, b, f, rb …) direkt davor gehört zum String
                int start = i;
                int p = i;
                while (p > codeStart && p > i - 2 && char.IsLetter(code[p - 1])) p--;
                if (p < i && IstPraefix(code[p..i]) && (p == 0 || !(char.IsLetterOrDigit(code[p - 1]) || code[p - 1] == '_'))) start = p;
                bool roh = code[start..i].Contains('r', StringComparison.OrdinalIgnoreCase);
                bool dreifach = i + 2 < n && code[i + 1] == c && code[i + 2] == c;
                int j = i + (dreifach ? 3 : 1);
                int ende = n;
                while (j < n)
                {
                    char d = code[j];
                    if (d == '\\' && !roh) { j += 2; continue; }
                    if (d == '\\' && roh) { j += 2; continue; }   // auch in r-Strings „entwertet“ \ das Anführungszeichen
                    if (!dreifach && d == '\n') { ende = j; break; }
                    if (d == c && (!dreifach || (j + 2 < n && code[j + 1] == c && code[j + 2] == c)))
                    {
                        ende = j + (dreifach ? 3 : 1);
                        break;
                    }
                    j++;
                }
                if (j >= n) ende = n;
                CodeBis(start);
                liste.Add(new(AbschnittArt.Text, start, Math.Min(ende, n)));
                i = codeStart = Math.Min(ende, n);
                continue;
            }
            i++;
        }
        CodeBis(n);
        return liste;
    }

    /// <summary>Steht die Position in einem String oder Kommentar? (Direkt hinter dem schließenden Zeichen: nein.)</summary>
    public static bool InStringOderKommentar(string code, int position)
    {
        foreach (var a in Zerlegen(code))
        {
            if (a.Art == AbschnittArt.Code) continue;
            if (position > a.Start && position < a.Ende) return true;
            // offener String/Kommentar am Zeilenende bzw. Dateiende
            if (position == a.Ende && position > a.Start)
            {
                if (a.Art == AbschnittArt.Kommentar) return true;
                string s = code[a.Start..a.Ende];
                if (!StringGeschlossen(s)) return true;
            }
        }
        return false;
    }

    static bool StringGeschlossen(string s)
    {
        int q = 0;
        while (q < s.Length && char.IsLetter(s[q])) q++;
        if (q >= s.Length) return false;
        char c = s[q];
        bool dreifach = s.Length >= q + 3 && s[q + 1] == c && s[q + 2] == c;
        int min = q + (dreifach ? 6 : 2);
        if (s.Length < min) return false;
        return dreifach ? s.EndsWith(new string(c, 3)) : s[^1] == c;
    }

    /// <summary>Code ohne Kommentare (Strings bleiben erhalten). Zeilen bleiben gleich lang nummeriert.</summary>
    public static string OhneKommentare(string code)
    {
        var sb = new StringBuilder();
        foreach (var a in Zerlegen(code))
            if (a.Art != AbschnittArt.Kommentar) sb.Append(code, a.Start, a.Laenge);
        return sb.ToString();
    }

    /// <summary>Verschachtelungstiefe jeder Klammer ( [ { außerhalb von Strings und Kommentaren: Position → Ebene.</summary>
    public static Dictionary<int, int> Klammerebenen(string code, CancellationToken ct = default)
    {
        var ebenen = new Dictionary<int, int>();
        var offen = new Stack<char>();
        foreach (var a in Zerlegen(code))
        {
            if (a.Art != AbschnittArt.Code) continue;
            for (int i = a.Start; i < a.Ende; i++)
            {
                if ((i & 1023) == 0) ct.ThrowIfCancellationRequested();
                char c = code[i];
                char schluss = c switch { '(' => ')', '[' => ']', '{' => '}', _ => '\0' };
                if (schluss != '\0')
                {
                    ebenen[i] = offen.Count;
                    offen.Push(schluss);
                }
                else if (c is ')' or ']' or '}' && offen.TryPeek(out var erwartet) && erwartet == c)
                {
                    offen.Pop();
                    ebenen[i] = offen.Count;
                }
            }
        }
        return ebenen;
    }

    /// <summary>Logische Zeilen des Codes (ohne Kommentare, ohne Leerzeilen), z. B. für die Erkennung „nur feste Ausgaben“.</summary>
    public static List<string> Anweisungen(string code)
    {
        // Zeilen mit offenen Klammern oder Fortsetzung (\) zusammenfassen
        string ohne = OhneKommentare(code ?? "");
        var abschnitte = Zerlegen(ohne);
        var ergebnis = new List<string>();
        var aktuell = new StringBuilder();
        int tiefe = 0;
        foreach (var a in abschnitte)
        {
            if (a.Art == AbschnittArt.Text) { aktuell.Append(ohne, a.Start, a.Laenge); continue; }
            for (int i = a.Start; i < a.Ende; i++)
            {
                char c = ohne[i];
                if (c is '(' or '[' or '{') tiefe++;
                else if (c is ')' or ']' or '}') tiefe = Math.Max(0, tiefe - 1);
                if (c == '\n' && tiefe == 0 && !(aktuell.Length > 0 && aktuell[^1] == '\\'))
                {
                    if (aktuell.ToString().Trim().Length > 0) ergebnis.Add(aktuell.ToString().TrimEnd());
                    aktuell.Clear();
                    continue;
                }
                if (c == '\r') continue;
                aktuell.Append(c);
            }
        }
        if (aktuell.ToString().Trim().Length > 0) ergebnis.Add(aktuell.ToString().TrimEnd());
        return ergebnis;
    }
}
