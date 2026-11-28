import re
from pathlib import Path

README_PATH = Path("README.md")

SECTIONS = [
    ("Base", "### BASE"),
    ("Nível 1", "### NÍVEL 1"),
    ("Nível 2", "### NÍVEL 2"),
    ("Nível 3", "### NÍVEL 3"),
]

def get_color(pct: float) -> str:
    if pct == 0:
        return "lightgrey"
    if pct < 25:
        return "red"
    if pct < 50:
        return "orange"
    if pct < 75:
        return "yellow"
    if pct < 100:
        return "yellowgreen"
    return "brightgreen"

def make_bar(pct: float, length: int = 20) -> str:
    filled = round((pct / 100) * length)
    return "█" * filled + "░" * (length - filled)

def encode_label(text: str) -> str:
    return text.replace(" ", "_").replace("-", "--")

def main():
    content = README_PATH.read_text(encoding="utf-8")

    # Localiza o bloco de checklist
    checklist_start = content.find("## Checklist de Progresso")
    if checklist_start == -1:
        raise ValueError("Seção '## Checklist de Progresso' não encontrada no README.md")

    checklist_text = content[checklist_start:]
    stats = []
    total_done = 0
    total_items = 0

    for idx, (label, header) in enumerate(SECTIONS):
        start = checklist_text.find(header)
        if start == -1:
            continue
        end = len(checklist_text)
        if idx + 1 < len(SECTIONS):
            next_header = SECTIONS[idx + 1][1]
            next_pos = checklist_text.find(next_header, start)
            if next_pos != -1:
                end = next_pos

        block = checklist_text[start:end]
        done = len(re.findall(r"^- \[x\]", block, flags=re.MULTILINE | re.IGNORECASE))
        pending = len(re.findall(r"^- \[ \]", block, flags=re.MULTILINE))
        items = done + pending
        pct = (done / items * 100) if items > 0 else 0.0

        stats.append((label, done, items, pct))
        total_done += done
        total_items += items

    total_pct = (total_done / total_items * 100) if total_items > 0 else 0.0

    # Monta badges dinâmicas do Shields.io
    badges = [
        f"![Progresso Geral](https://shields.io{total_pct:.1f}%25_({total_done}%2F{total_items})-{get_color(total_pct)}?style=flat-square)"
    ]
    for label, done, items, pct in stats:
        enc_label = encode_label(label)
        badges.append(
            f"![{label}](https://shields.io{enc_label}-{pct:.0f}%25_({done}%2F{items})-{get_color(pct)}?style=flat-square)"
        )

    # Monta tabela detalhada
    table_lines = [
        "| Fase | Progresso | Concluídas | % |",
        "| :--- | :--- | :---: | :---: |",
        f"| **Geral** | `{make_bar(total_pct)}` | **{total_done}/{total_items}** | **{total_pct:.1f}%** |",
    ]
    for label, done, items, pct in stats:
        table_lines.append(
            f"| {label} | `{make_bar(pct)}` | {done}/{items} | {pct:.1f}% |"
        )

    progress_block = (
        "<!-- PROGRESS_START -->\n"
        "### Acompanhamento de Progresso\n\n"
        + " ".join(badges)
        + "\n\n"
        + "\n".join(table_lines)
        + "\n<!-- PROGRESS_END -->"
    )

    if "<!-- PROGRESS_START -->" in content and "<!-- PROGRESS_END -->" in content:
        new_content = re.sub(
            r"<!-- PROGRESS_START -->.*?<!-- PROGRESS_END -->",
            progress_block,
            content,
            flags=re.DOTALL,
        )
    else:
        # Insere logo antes de '## Resumo por Fase' se ainda não existir
        new_content = content.replace(
            "## Resumo por Fase",
            progress_block + "\n\n## Resumo por Fase",
            1,
        )

    README_PATH.write_text(new_content, encoding="utf-8")

if __name__ == "__main__":
    main()
