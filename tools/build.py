"""Build a self-contained study guide with only the Python standard library."""
import argparse
import hashlib
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate_questions(questions):
    if not isinstance(questions, list) or not questions:
        raise ValueError("questions must be a non-empty list")
    seen = set()
    for q in questions:
        required = {"id", "topic", "prompt", "options", "answer", "explanation"}
        if not isinstance(q, dict) or not required <= q.keys():
            raise ValueError("question is missing a required field")
        if not isinstance(q["id"], str) or not q["id"].isascii() or not q["id"].isalnum() or q["id"] in seen:
            raise ValueError("question IDs must be unique ASCII alphanumeric strings")
        seen.add(q["id"])
        if type(q["topic"]) is not int or q["topic"] not in range(8):
            raise ValueError("topic must be an integer between 0 and 7")
        opts = q["options"]
        if not isinstance(opts, list) or len(opts) < 2 or any(not isinstance(o, str) or not o.strip() for o in opts):
            raise ValueError("a question needs at least two non-empty text options")
        if len(set(opts)) != len(opts):
            raise ValueError("duplicate options make a question ambiguous")
        if type(q["answer"]) is not int or not 0 <= q["answer"] < len(opts):
            raise ValueError("answer index is outside the options")
        if any(not isinstance(q[k], str) or not q[k].strip() for k in ("prompt", "explanation")):
            raise ValueError("prompt and explanation must contain text")


def render_quiz(questions):
    validate_questions(questions)
    count = len(questions)
    chunks = [f'''<section id="pratica" class="topic">
<header><span class="eyebrow">Fixação ativa</span><h2>Teste a análise, não a memória isolada</h2>
<p class="lead">{count} questões. Escolha uma resposta e confira a explicação. Você pode tentar novamente.</p></header>
<div class="quizbar needs-js" hidden><strong id="score" role="status">0 de {count} corretas</strong><button id="reset" type="button">Recomeçar</button></div>''']
    for i, q in enumerate(questions, 1):
        ident, answer = q["id"], q["answer"]
        options = "\n".join(
            f'<label><input type="radio" name="{ident}" value="{j}"> {escape(opt)}</label>'
            for j, opt in enumerate(q["options"])
        )
        chunks.append(f'''<fieldset class="question" data-answer="{answer}" id="{ident}">
<legend><span class="eyebrow">Tópico {q['topic']} · Questão {i}</span>{escape(q['prompt'])}</legend>
{options}
<button type="button" class="check needs-js" hidden>Conferir resposta</button>
<p class="feedback" role="status"></p>
<details><summary>Consultar resolução</summary><p><b>Resposta:</b> {escape(q['options'][answer])} {escape(q['explanation'])}</p></details>
<span class="explanation" hidden>{escape(q['explanation'])}</span>
</fieldset>''')
    return "\n".join(chunks) + "\n</section>"


def render_references(refs):
    items = []
    for ref in refs:
        if not ref["url"].startswith("https://"):
            raise ValueError("reference URLs must use HTTPS")
        items.append(f'<li><a href="{escape(ref["url"], quote=True)}" target="_blank" rel="noopener noreferrer">{escape(ref["title"])}</a><p>{escape(ref["description"])}</p></li>')
    return '''<section id="fontes" class="topic">
<header><span class="eyebrow">Referências e critérios</span><h2>O material e suas fontes</h2></header>
<p><b>Base do curso:</b> João Batista Toledo Prado, <i>Língua Latina I — Anotações de aula</i>, FCL/UNESP, Araraquara, 2007, versões 2.1/2.2, tópicos 0 a 7. A progressão temática vem desses materiais; os PDFs do curso não são distribuídos com este site.</p>
<p>Esta síntese de estudo foi desenvolvida com assistência de IA, a partir das solicitações de Alex Castro. Reúne exemplos didáticos, adaptações e explicações; não apresenta as frases de revisão como citações de autores antigos. O material não recebeu revisão acadêmica independente integral.</p>
<p>As tabelas privilegiam formas usuais do latim clássico. Os mácrons são seletivos; a ausência de uma marca não determina quantidade breve. A terminologia de temas foi associada às declinações para facilitar consultas. O guia não substitui uma gramática completa nem a mediação de um professor.</p>
<ul class="sources">''' + "\n".join(items) + '''</ul>
<p>Referências externas verificadas em 8 de dezembro de 2026. A edição digital de Allen &amp; Greenough é editada por Meagan Ayer. A autoria, as limitações e o histórico de IA estão documentados no repositório que acompanha esta página.</p>
</section>'''


def build(root=ROOT):
    nav = read_json(root / "content/navigation.json")
    questions = read_json(root / "content/questions.json")
    fragments = []
    for item in nav:
        if item["id"] not in ("pratica", "fontes"):
            # Navigation IDs are also filenames; forbid paths in editorial data.
            if not item["id"].isascii() or not item["id"].isalnum():
                raise ValueError("invalid navigation ID")
            fragments.append((root / "content/topics" / (item["id"] + ".html")).read_text(encoding="utf-8"))
    replacements = {
        "STYLES": (root / "src/styles.css").read_text(encoding="utf-8"),
        "SCRIPT": "\n".join((root / "src" / name).read_text(encoding="utf-8") for name in ("logic.js", "app.js")),
        "QUESTION_COUNT": str(len(questions)),
        "NAVIGATION": "\n".join(f'<a href="#{escape(i["id"], quote=True)}">{escape(i["label"])}</a>' for i in nav),
        "TOPICS": "\n".join(fragments),
        "QUIZ": render_quiz(questions),
        "REFERENCES": render_references(read_json(root / "content/references.json")),
    }
    result = (root / "src/template.html").read_text(encoding="utf-8")
    for key, value in replacements.items():
        result = result.replace("@@" + key + "@@", value)
    return result.encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "index.html")
    parser.add_argument("--check", action="store_true", help="fail if the committed HTML differs from the sources")
    args = parser.parse_args()
    data = build()
    if args.check:
        if not args.output.exists() or args.output.read_bytes() != data:
            parser.exit(1, "HTML differs from source. Run python3 tools/build.py\n")
        print("OK: HTML matches the source byte for byte.")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_bytes(data)
        print(f"Built {args.output.name}: {len(data)} bytes; SHA-256 {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
