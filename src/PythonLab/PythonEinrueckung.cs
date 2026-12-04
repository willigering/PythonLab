using ICSharpCode.AvalonEdit;
using ICSharpCode.AvalonEdit.Document;
using ICSharpCode.AvalonEdit.Indentation;

namespace PythonLab;

/// <summary>
/// Einrückung für Python wie in VS Code/PyCharm: Enter übernimmt die Einrückung der Zeile davor;
/// endet die Zeile mit „:“ (if, for, def …), kommt eine Ebene (4 Leerzeichen) dazu; nach return, pass, break,
/// continue und raise geht es eine Ebene zurück.
/// </summary>
sealed class PythonEinrueckung : DefaultIndentationStrategy
{
    readonly TextEditorOptions optionen;
    public PythonEinrueckung(TextEditorOptions optionen) => this.optionen = optionen;

    static readonly string[] Ende = { "return", "pass", "break", "continue", "raise" };

    public override void IndentLine(TextDocument document, DocumentLine line)
    {
        var vorher = line.PreviousLine;
        if (vorher == null) return;
        string text = document.GetText(vorher);
        string einrueckung = new(text.TakeWhile(c => c is ' ' or '\t').ToArray());
        string inhalt = OhneKommentar(text).TrimEnd();
        string ebene = optionen.IndentationString;
        if (inhalt.EndsWith(':')) einrueckung += ebene;
        else
        {
            string erstes = inhalt.TrimStart().Split(' ', '(')[0];
            if (Ende.Contains(erstes) && einrueckung.Length >= ebene.Length)
                einrueckung = einrueckung[..^ebene.Length];
        }
        var bisher = TextUtilities.GetWhitespaceAfter(document, line.Offset);
        document.Replace(bisher.Offset, bisher.Length, einrueckung, OffsetChangeMappingType.RemoveAndInsert);
    }

    static string OhneKommentar(string zeile)
    {
        char? inString = null;
        for (int i = 0; i < zeile.Length; i++)
        {
            char c = zeile[i];
            if (inString != null)
            {
                if (c == '\\') { i++; continue; }
                if (c == inString) inString = null;
            }
            else if (c is '"' or '\'') inString = c;
            else if (c == '#') return zeile[..i];
        }
        return zeile;
    }
}
