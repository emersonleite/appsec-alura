import re
from pathlib import Path

README_PATH = Path("README.md")

START_MARKER = "<!-- PROGRESS_BAR_START -->"
END_MARKER = "<!-- PROGRESS_BAR_END -->"


def render_progress_bar(percentage: float, width: int = 25) -> str:
    filled = int(round(width * percentage / 100))
    empty = width - filled
    return f"[{'█' * filled}{'░' * empty}] {percentage:.1f}%"


def calculate_progress(content: str) -> tuple[int, int, dict[str, tuple[int, int]]]:
    lines = content.splitlines()
    total_tasks = 0
    completed_tasks = 0
    sections: dict[str, list[int]] = {}
    current_section = "Geral"

    for line in lines:
        section_match = re.match(r"^###\s+(.+)", line.strip())
        if section_match:
            current_section = section_match.group(1).strip()

        task_match = re.match(r"^\s*-\s*\[([ xX])\]\s+", line)
        if task_match:
            is_done = task_match.group(1).lower() == "x"
            total_tasks += 1
            if is_done:
                completed_tasks += 1

            if current_section not in sections:
                sections[current_section] = [0, 0]
            sections[current_section][1] += 1
            if is_done:
                sections[current_section][0] += 1

    parsed_sections = {k: (v[0], v[1]) for k, v in sections.items()}
    return completed_tasks, total_tasks, parsed_sections


def build_progress_block(completed: int, total: int, sections: dict[str, tuple[int, int]]) -> str:
    pct = (completed / total * 100) if total > 0 else 0.0
    overall_bar = render_progress_bar(pct, width=30)

    lines = [
        START_MARKER,
        "## 📊 Progresso Geral",
        "",
        f"**Concluído:** `{completed}/{total}` aulas — `{overall_bar}`",
        "",
        "| Fase | Progresso | Concluídas |",
        "| :--- | :--- | :---: |",
    ]

    for section_name, (sec_done, sec_total) in sections.items():
        sec_pct = (sec_done / sec_total * 100) if sec_total > 0 else 0.0
        sec_bar = render_progress_bar(sec_pct, width=18)
        lines.append(f"| {section_name} | `{sec_bar}` | {sec_done}/{sec_total} |")

    lines.append(END_MARKER)
    return "\n".join(lines)


def main() -> None:
    if not README_PATH.exists():
        raise FileNotFoundError("README.md não encontrado na raiz do repositório.")

    content = README_PATH.read_text(encoding="utf-8")
    completed, total, sections = calculate_progress(content)
    progress_block = build_progress_block(completed, total, sections)

    pattern = re.compile(
        f"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        re.DOTALL,
    )

    if pattern.search(content):
        updated_content = pattern.sub(progress_block, content)
    else:
        lines = content.splitlines()
        insert_idx = 0
        for i, line in enumerate(lines):
            if line.startswith("# "):
                insert_idx = i + 1
                break
        lines.insert(insert_idx, "\n" + progress_block + "\n")
        updated_content = "\n".join(lines)

    README_PATH.write_text(updated_content, encoding="utf-8")
    print(f"Progresso atualizado: {completed}/{total} aulas concluídas.")


if __name__ == "__main__":
    main()
