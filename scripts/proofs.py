"""Locate the Lean theorems for a printed section and ask Lean for their types."""
import argparse
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
FORMAL = ROOT / "formal"
SOURCE = FORMAL / "Communication.lean"


def locations():
    """Follow Communication's named namespaces and top-level theorem headers."""
    scope = []
    for number, line in enumerate(SOURCE.read_text().splitlines(), 1):
        if line.startswith("namespace "):
            scope.append(line.split()[1])
        elif line.startswith("end "):
            if scope.pop() != line.split()[1]:
                raise ValueError(f"Unexpected namespace at {SOURCE}:{number}")
        elif line.startswith("theorem "):
            yield ".".join([*scope, line.split()[1]]), number


def statements():
    # The same file can be opened directly in Lean. Keep line numbers out of it.
    headings = ()
    note = ""
    for line in (FORMAL / "Statements.lean").read_text().splitlines():
        if line.startswith(("-- §", "-- notes/")):
            headings = tuple(line[3:].split())
            note = ""
        elif line.startswith("-- "):
            note = line[3:]
        elif line.startswith("#check "):
            name = line.split()[1]
            if not headings or not re.fullmatch(r"MastersTools\.[.\w]+", name):
                raise ValueError(f"Expected a heading and qualified theorem name for {line}")
            yield headings, name, note
            note = ""


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--section", help="show types and axioms, e.g. 16 or §16")
    section = parser.parse_args().section
    label = None
    if section is not None:
        label = section if section.startswith(("§", "notes/")) else "§" + section
    lines = dict(locations())
    selected = []
    for headings, name, note in statements():
        if label is None or label in headings:
            if note and label is not None:
                print(note)
            print(f"{' '.join(headings):<22} formal/Communication.lean:{lines[name]:<5} {name}")
            selected.append(name)
    if not selected:
        parser.error(f"no Lean entry for {section!r}. Run make proofs to list the entries.")
    if label is None:
        return
    # Do not query an old .olean after the source has changed.
    commands = "import Communication\n" + "".join(
        f"#check {name}\n#print axioms {name}\n" for name in selected
    )
    print("\nTypes and axiom dependencies of these declarations\n", flush=True)
    try:
        subprocess.run(["lake", "--wfail", "build", "Communication"], cwd=FORMAL, check=True)
        subprocess.run(["lake", "env", "lean", "--stdin"], cwd=FORMAL,
                       input=commands, text=True, check=True)
    except FileNotFoundError:
        parser.error("Lake is required to display types. Install Elan and run make lean first.")
    except subprocess.CalledProcessError as err:
        raise SystemExit(err.returncode) from err


if __name__ == "__main__":
    main()
