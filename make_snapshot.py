import os
import datetime
import shutil
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

EXCLUDED_DIRS = {
    ".git", ".godot", ".import", ".mono",
    ".assets", "assets", "import", "exports",
    "build", "builds", "dist", "bin", "obj", "out",
    ".vs", ".idea", ".vscode",
    "coverage", "tmp", "temp", "logs",
    "node_modules",
    "venv", ".venv",
    "snapshots"
}

EXCLUDED_FILE_EXT = (".tmp", ".uid", ".import", ".translation")

EXCLUDED_FILE_NAMES = {
    "export.cfg",
    "export_credentials.cfg",
    ".nomedia"
}


def find_project_root(start):
    current = start
    while True:
        if os.path.isdir(os.path.join(current, ".godot")):
            return current
        parent = os.path.dirname(current)
        if parent == current:
            return None
        current = parent


def should_exclude_file(path):
    normalized = path.replace("\\", "/")
    name = os.path.basename(normalized)

    if any(name.endswith(ext) for ext in EXCLUDED_FILE_EXT):
        return True

    if name in EXCLUDED_FILE_NAMES:
        return True

    if normalized.startswith("snapshots/"):
        return True

    return False


def parse_args():
    include_tres = False
    for arg in sys.argv[1:]:
        if arg == "--include-tres":
            include_tres = True
    return include_tres


def main():
    include_tres = parse_args()

    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = find_project_root(script_dir)

    if not project_root:
        print("ERROR: No Godot project detected (.godot folder missing).")
        return

    snapshot_dir = os.path.join(project_root, "snapshots")
    os.makedirs(snapshot_dir, exist_ok=True)

    # Self-install: copy Python script into snapshots/
    current_py_path = os.path.abspath(__file__)
    target_py_path = os.path.join(snapshot_dir, "make_snapshot.py")
    if os.path.abspath(current_py_path) != os.path.abspath(target_py_path):
        shutil.copy2(current_py_path, target_py_path)

    # Self-install: copy BAT launcher into snapshots/ if it exists
    current_bat_path = os.path.join(script_dir, "make_snapshot.bat")
    target_bat_path = os.path.join(snapshot_dir, "make_snapshot.bat")
    if os.path.isfile(current_bat_path):
        if os.path.abspath(current_bat_path) != os.path.abspath(target_bat_path):
            shutil.copy2(current_bat_path, target_bat_path)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M")
    output_file = os.path.join(snapshot_dir, f"snapshot_{timestamp}.md")

    top_dirs = []
    for name in os.listdir(project_root):
        full = os.path.join(project_root, name)
        if os.path.isdir(full) and name not in EXCLUDED_DIRS:
            top_dirs.append(name)

    all_files = []
    for d in top_dirs:
        for root, _, files in os.walk(os.path.join(project_root, d)):
            for file in files:
                path = os.path.relpath(os.path.join(root, file), project_root)
                if not should_exclude_file(path):
                    all_files.append(path)

    script_scene_files = sorted(
        [f for f in all_files if f.endswith((".gd", ".tscn"))]
    )
    tres_files = sorted(
        [f for f in all_files if f.endswith(".tres")]
    )

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("# Project Snapshot\n\n")
        f.write(f"Project root: `{project_root}`\n\n")
        f.write(f"Generated: `{timestamp}`\n\n")
        f.write(f"Include .tres contents: `{include_tres}`\n\n")

        f.write("## Top-level directories\n```text\n")
        for d in sorted(top_dirs):
            f.write(d + "\n")
        f.write("```\n\n")

        f.write("## Files\n```text\n")
        for file in sorted(all_files):
            f.write(file + "\n")

        if os.path.exists(os.path.join(project_root, "project.godot")):
            f.write("project.godot\n")

        f.write("```\n\n")

        f.write("## Script and scene contents\n\n")
        for file in script_scene_files:
            full = os.path.join(project_root, file)
            lang = "gdscript" if file.endswith(".gd") else "ini"

            f.write(f"```{lang}\n")
            f.write("# ======================================\n")
            f.write(f"# File: {file}\n")
            f.write("# ======================================\n")

            try:
                with open(full, "r", encoding="utf-8", errors="ignore") as rf:
                    f.write(rf.read())
            except Exception:
                f.write("# Could not read file\n")

            f.write("\n```\n\n")

        project_file = os.path.join(project_root, "project.godot")
        if os.path.exists(project_file):
            f.write("```ini\n")
            f.write("# project.godot\n")
            with open(project_file, "r", encoding="utf-8", errors="ignore") as rf:
                f.write(rf.read())
            f.write("\n```\n\n")

        f.write("## .tres contents\n\n")
        if include_tres:
            if tres_files:
                for file in tres_files:
                    full = os.path.join(project_root, file)

                    f.write("```ini\n")
                    f.write("# ======================================\n")
                    f.write(f"# File: {file}\n")
                    f.write("# ======================================\n")

                    try:
                        with open(full, "r", encoding="utf-8", errors="ignore") as rf:
                            f.write(rf.read())
                    except Exception:
                        f.write("# Could not read file\n")

                    f.write("\n```\n\n")
            else:
                f.write("No `.tres` files were found in the included project files.\n\n")
        else:
            f.write("The option to dump `.tres` file contents was not selected.\n\n")

        f.write("---\n\n")
        f.write(f"Snapshot saved to: `{output_file}`\n")

    print("\nSnapshot created:")
    print(output_file)


if __name__ == "__main__":
    main()