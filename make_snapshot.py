import os
import datetime
import shutil
import sys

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
    name = os.path.basename(path)

    if any(name.endswith(ext) for ext in EXCLUDED_FILE_EXT):
        return True

    if name in EXCLUDED_FILE_NAMES:
        return True

    if "snapshots" in path:
        return True

    return False

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = find_project_root(script_dir)

    if not project_root:
        print("ERROR: No Godot project detected (.godot folder missing).")
        return

    snapshot_dir = os.path.join(project_root, "snapshots")
    os.makedirs(snapshot_dir, exist_ok=True)

    # self-install (copy script to snapshots)
    target_script = os.path.join(snapshot_dir, "make_snapshot.py")
    if not os.path.exists(target_script):
        shutil.copy(__file__, target_script)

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

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("# Project Snapshot\n\n")
        f.write(f"Project root: `{project_root}`\n\n")
        f.write(f"Generated: `{timestamp}`\n\n")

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

        for file in sorted(all_files):
            if file.endswith((".gd", ".tscn")):
                full = os.path.join(project_root, file)

                lang = "gdscript" if file.endswith(".gd") else "ini"

                f.write(f"```{lang}\n")
                f.write("# ======================================\n")
                f.write(f"# File: {file}\n")
                f.write("# ======================================\n")

                try:
                    with open(full, "r", encoding="utf-8", errors="ignore") as rf:
                        f.write(rf.read())
                except:
                    f.write("# Could not read file\n")

                f.write("\n```\n\n")

        project_file = os.path.join(project_root, "project.godot")
        if os.path.exists(project_file):
            f.write("```ini\n")
            f.write("# project.godot\n")
            with open(project_file, "r", encoding="utf-8", errors="ignore") as rf:
                f.write(rf.read())
            f.write("\n```\n\n")

        f.write("---\n\n")
        f.write(f"Snapshot saved to: `{output_file}`\n")

    print("\nSnapshot created:")
    print(output_file)

if __name__ == "__main__":
    main()