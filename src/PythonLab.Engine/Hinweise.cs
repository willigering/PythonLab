using System.Text.RegularExpressions;

namespace PythonLab.Engine;

/// <summary>Kurze Anfänger-Tipps zu häufigen Python-Fehlern (Syntax- und Laufzeitfehler), auf Deutsch.</summary>
public static class Hinweise
{
    static string Name(string text, string muster)
    {
        var m = Regex.Match(text ?? "", muster);
        return m.Success ? m.Groups[1].Value : "";
    }

    /// <summary>Die Meldung von Python, wo möglich auf Deutsch (Original in Klammern).</summary>
    public static string SyntaxText(string typ, string text)
    {
        string t = text ?? "";
        string deutsch = typ switch
        {
            "IndentationError" when t.StartsWith("expected an indented block") => "Hier fehlt eine Einrückung: Nach einer Zeile mit : muss der Block eingerückt sein.",
            "IndentationError" when t.StartsWith("unexpected indent") => "Diese Zeile ist eingerückt, obwohl hier kein neuer Block beginnt.",
            "IndentationError" when t.StartsWith("unindent does not match") => "Die Einrückung passt zu keiner Ebene darüber.",
            "TabError" => "Tabs und Leerzeichen sind beim Einrücken gemischt.",
            _ when t.StartsWith("expected ':'") => "Hier fehlt ein Doppelpunkt :.",
            _ when t.StartsWith("unterminated string literal") => "Ein Text (String) wird nicht geschlossen – es fehlt ein Anführungszeichen.",
            _ when t.StartsWith("unterminated triple-quoted string") => "Ein Text mit drei Anführungszeichen wird nicht geschlossen.",
            _ when t.StartsWith("'(' was never closed") || t.StartsWith("'[' was never closed") || t.StartsWith("'{' was never closed") => "Eine Klammer wird geöffnet, aber nie geschlossen.",
            _ when t.StartsWith("unmatched ')'") || t.StartsWith("unmatched ']'") || t.StartsWith("unmatched '}'") => "Hier steht eine schließende Klammer zu viel.",
            _ when t.StartsWith("invalid syntax. Perhaps you forgot a comma") => "Ungültige Syntax – fehlt vielleicht ein Komma?",
            _ when t.StartsWith("invalid syntax. Maybe you meant '==' or ':=' instead of '='") => "Hier steht = (Zuweisung), gemeint ist wohl == (Vergleich).",
            _ when t.StartsWith("Missing parentheses in call to 'print'") => "Bei print fehlen die Klammern.",
            _ when t.StartsWith("cannot assign to") => "Hier kann nichts zugewiesen werden.",
            _ when t.StartsWith("invalid character") => "Hier steht ein Zeichen, das Python nicht kennt (z. B. typografische Anführungszeichen „ “).",
            _ when t.StartsWith("invalid decimal literal") => "Ungültige Zahl – Namen dürfen nicht mit einer Ziffer beginnen, Kommazahlen schreibt man mit Punkt.",
            _ when t.StartsWith("invalid syntax") => "Ungültige Syntax – so versteht Python diese Zeile nicht.",
            _ => "",
        };
        return deutsch.Length > 0 ? $"{deutsch} ({typ}: {t})" : $"{typ}: {t}";
    }

    /// <summary>Tipp zu einem Syntaxfehler (oder null).</summary>
    public static string? FuerSyntaxFehler(string typ, string text)
    {
        string t = text ?? "";
        if (typ is "IndentationError" or "TabError")
            return "Rücke Blöcke (nach if, for, while, def …) immer gleich weit ein, am besten mit 4 Leerzeichen (Tab-Taste).";
        if (t.StartsWith("expected ':'"))
            return "Zeilen mit if, elif, else, for, while und def enden mit einem Doppelpunkt, z. B. if x > 3:";
        if (t.StartsWith("unterminated string"))
            return "Jeder Text braucht ein Anführungszeichen am Anfang und am Ende: \"Hallo\".";
        if (t.Contains("was never closed") || t.StartsWith("unmatched"))
            return "Zähle die Klammern: Zu jedem ( gehört ein ), zu jedem [ ein ].";
        if (t.StartsWith("Missing parentheses in call to 'print'"))
            return "In Python 3 ist print eine Funktion: print(\"Hallo\").";
        if (t.Contains("'==' or ':='"))
            return "= speichert einen Wert, == vergleicht zwei Werte.";
        if (t.StartsWith("invalid character"))
            return "Schreib Anführungszeichen direkt im Editor neu: \" statt „ oder “.";
        if (t.StartsWith("invalid decimal literal"))
            return "Kommazahlen schreibt man in Python mit Punkt: 3.5 statt 3,5.";
        if (t.StartsWith("invalid syntax"))
            return "Prüfe die Zeile (und die Zeile davor) auf fehlende Klammern, Anführungszeichen, Doppelpunkte oder Kommas.";
        return null;
    }

    /// <summary>Tipp zu einer Warnung von Python (SyntaxWarning), z. B. „is“ mit einer Zahl.</summary>
    public static string? FuerWarnung(string text)
    {
        if (text.Contains("\"is\" with") || text.Contains("'is' with"))
            return "Vergleiche Werte mit == statt mit is.";
        if (text.Contains("invalid escape sequence"))
            return "Ein \\ im Text leitet ein Sonderzeichen ein. Für einen echten Backslash schreib \\\\.";
        return null;
    }

    /// <summary>Laufzeitfehler in Anfängersprache: (Text mit Original-Meldung, Tipp).</summary>
    public static (string Text, string? Tipp) FuerLaufzeitFehler(string typ, string text, bool eingabeAufgebraucht)
    {
        string original = string.IsNullOrEmpty(text) ? typ : $"{typ}: {text}";
        switch (typ)
        {
            case "EOFError" when eingabeAufgebraucht:
                return ("Dein Programm wollte mehr Eingaben lesen, als vorhanden waren (input() bekam keine Zeile mehr).",
                    "Schreib die Eingaben vorab ins Feld „Eingabe“ – eine Zeile pro input().");
            case "NameError":
            {
                string n = Name(text, @"name '([^']+)' is not defined");
                return (n.Length > 0 ? $"Den Namen „{n}“ kennt Python (noch) nicht. ({original})" : $"Unbekannter Name. ({original})",
                    "Tippfehler? Groß- und Kleinschreibung zählt (print, nicht Print). Variablen müssen einen Wert bekommen, bevor du sie benutzt. Texte gehören in Anführungszeichen.");
            }
            case "UnboundLocalError":
                return ($"Eine Variable wird in der Funktion benutzt, bevor sie dort einen Wert hat. ({original})", "Gib der Variable zuerst einen Wert oder übergib sie als Parameter.");
            case "TypeError" when text.Contains("can only concatenate str") || text.Contains("unsupported operand type(s) for +") && text.Contains("str"):
                return ($"Text und Zahl lassen sich nicht einfach mit + verbinden. ({original})",
                    "Wandle die Zahl mit str(…) in Text um – oder nimm einen f-String: f\"Alter: {alter}\".");
            case "TypeError" when text.Contains("'<' not supported") || text.Contains("'>' not supported") || text.Contains("'<=' not supported") || text.Contains("'>=' not supported"):
                return ($"Diese Werte lassen sich nicht vergleichen (z. B. Text mit Zahl). ({original})", "input() liefert immer Text. Für Zahlen: int(input()) oder float(input()).");
            case "TypeError" when text.Contains("not callable"):
                return ($"Hier wird etwas wie eine Funktion aufgerufen, das keine ist. ({original})", "Hast du eine Variable so genannt wie eine Funktion (z. B. print = …)?");
            case "TypeError" when text.Contains("positional argument") || text.Contains("required positional"):
                return ($"Die Funktion bekommt zu viele oder zu wenige Werte. ({original})", "Vergleiche die Anzahl der Werte im Aufruf mit den Parametern hinter def.");
            case "TypeError":
                return ($"Falscher Datentyp für diese Operation. ({original})", "input() liefert Text. Rechnen geht erst nach int(…) oder float(…).");
            case "ValueError" when text.Contains("invalid literal for int()") || text.Contains("could not convert string to float"):
                return ($"Dieser Text lässt sich nicht in eine Zahl umwandeln. ({original})",
                    "int(…) braucht eine ganze Zahl wie 42, float(…) eine Kommazahl mit Punkt wie 3.5.");
            case "ValueError":
                return ($"Ungültiger Wert. ({original})", null);
            case "ZeroDivisionError":
                return ($"Division durch 0! ({original})", "Prüfe vorher mit if, ob der Teiler 0 ist.");
            case "IndexError":
                return ($"Index außerhalb des Bereichs: Diese Stelle gibt es in der Liste (oder im Text) nicht. ({original})",
                    "Indizes beginnen bei 0. Bei einer Liste mit 5 Elementen ist der letzte Index 4 – oder einfach -1.");
            case "KeyError":
                return ($"Diesen Schlüssel gibt es im Dictionary nicht. ({original})", "Prüfe vorher mit in, ob der Schlüssel existiert, oder nimm .get(…).");
            case "AttributeError":
                return ($"Diese Methode oder Eigenschaft gibt es für diesen Wert nicht. ({original})", "Tippfehler? Groß-/Kleinschreibung zählt (upper, nicht Upper).");
            case "RecursionError":
                return ($"Zu tiefe Rekursion: Eine Funktion ruft sich (fast) endlos selbst auf. ({original})", "Jede rekursive Funktion braucht eine Abbruchbedingung, z. B. if n <= 1: return 1");
            case "ModuleNotFoundError":
            case "ImportError":
                return ($"Dieses Modul gibt es hier nicht. ({original})", "In der Lern-App gibt es die Standardbibliothek von Python (math, random, datetime …), aber keine nachinstallierten Pakete.");
            case "OverflowError":
                return ($"Die Zahl ist zu groß für diese Berechnung. ({original})", null);
            case "MemoryError":
                return ($"Dem Programm ist der Speicher ausgegangen. ({original})", "Vielleicht wächst eine Liste in einer Endlosschleife?");
            case "KeyboardInterrupt":
                return ("Programm gestoppt.", null);
            case "FileNotFoundError":
                return ($"Diese Datei gibt es nicht. ({original})", null);
            default:
                return (original, null);
        }
    }
}
