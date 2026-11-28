import re
from datetime import date, datetime, timedelta
from pathlib import Path

README_PATH = Path("README.md")
SCHEDULE_PATTERN = re.compile(
    r"^## Cronograma Diário \((\d{2}/\d{2}/\d{4}) a (\d{2}/\d{2}/\d{4})\)$",
    flags=re.MULTILINE,
)

SECTIONS = [
    ("Base", "### BASE"),
    ("Nível 1", "### NÍVEL 1"),
    ("Nível 2", "### NÍVEL 2"),
    ("Nível 3", "### NÍVEL 3"),
]


def make_bar(pct: float, length: int = 20) -> str:
    filled = round((pct / 100) * length)
    return "█" * filled + "░" * (length - filled)


def estimate_end_date(content: str, done: int, items: int) -> date:
    schedule_match = SCHEDULE_PATTERN.search(content)
    if schedule_match is None:
        raise ValueError("Datas do cronograma não encontradas no README.md")

    start_date, planned_end_date = (
        datetime.strptime(value, "%d/%m/%Y").date()
        for value in schedule_match.groups()
    )
    today = date.today()
    elapsed_days = (today - start_date).days
    if done == 0 or items == 0 or elapsed_days <= 0:
        return planned_end_date

    projected_days = (elapsed_days * items + done - 1) // done
    return start_date + timedelta(days=projected_days)


def main():
    content = README_PATH.read_text(encoding="utf-8")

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
    estimated_end = estimate_end_date(content, total_done, total_items)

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
        + "\n".join(table_lines)
        + "\n<!-- PROGRESS_END -->"
    )

    content, estimate_replacements = re.subn(
        r"(?m)^(- \*\*Término estimado atualizado:\*\* )\d{2}/\d{2}/\d{4}$",
        lambda match: f"{match.group(1)}{estimated_end:%d/%m/%Y}",
        content,
    )
    if estimate_replacements != 1:
        raise ValueError("Campo 'Término estimado atualizado' não encontrado no README.md")

    if "<!-- PROGRESS_START -->" in content and "<!-- PROGRESS_END -->" in content:
        new_content = re.sub(
            r"<!-- PROGRESS_START -->.*?<!-- PROGRESS_END -->",
            progress_block,
            content,
            flags=re.DOTALL,
        )
    else:
        new_content = content.replace(
            "## Resumo por Fase",
            progress_block + "\n\n## Resumo por Fase",
            1,
        )

    README_PATH.write_text(new_content, encoding="utf-8")


if __name__ == "__main__":
    main()
