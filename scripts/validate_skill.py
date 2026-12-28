from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

def require(condition, message):
    if not condition:
        errors.append(message)

skill_path = ROOT / "SKILL.md"
readme_path = ROOT / "README.md"
require(skill_path.is_file(), "Missing SKILL.md")
require(readme_path.is_file(), "Missing README.md")

if skill_path.is_file():
    content = skill_path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", content, re.S)
    require(match is not None, "SKILL.md must start with YAML frontmatter")
    if match:
        frontmatter = match.group(1)
        name = re.search(r"(?m)^name:\s*([^\s]+)\s*$", frontmatter)
        description = re.search(r"(?m)^description:\s*(.*?)\s*$", frontmatter)
        require(name is not None, "Frontmatter is missing name")
        require(description is not None, "Frontmatter is missing description")
        if name:
            require(name.group(1) == ROOT.name, "Frontmatter name must match repository name")
            require(bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name.group(1))), "Skill name must be kebab-case")
        if description:
            value = description.group(1).strip().strip('"').strip("'")
            require(bool(value), "Description must not be empty")
            require(len(value) <= 1024, "Description must be 1024 characters or fewer")
    require(len(content.strip()) > 100, "SKILL.md appears unexpectedly short")

if readme_path.is_file():
    readme = readme_path.read_text(encoding="utf-8")
    require(bool(re.search(r"(?m)^#\s+\S", readme)), "README.md needs a top-level heading")
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", readme):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        local = (ROOT / target.split("#", 1)[0]).resolve()
        require(local.is_relative_to(ROOT.resolve()), f"Link escapes repository: {target}")
        require(local.exists(), f"Broken local README link: {target}")

for required in (
    "references/data-quality-and-cleaning.md",
    "references/analysis-and-sql-playbook.md",
    "references/visualization-and-reporting.md",
):
    require((ROOT / required).is_file(), f"Missing reference guide: {required}")

if errors:
    print("Validation failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("DataPilot AI skill validation passed.")
