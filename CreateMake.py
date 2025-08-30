import os
import sys
import platform


def detect_activation():
    system = platform.system().lower()

    if system == "windows":
        # Default to batch script
        return ".\\env\\Scripts\\activate.bat"
    else:
        shell = os.environ.get("SHELL", "").lower()
        if "fish" in shell:
            return "source env/bin/activate.fish"
        else:
            return "source env/bin/activate"


def generate_makefile():
    python_cmd = f"\"{sys.executable}\""
    activate_cmd = detect_activation()

    lines = []
    lines.append(".ONESHELL:")
    lines.append("")
    lines.append("build:")
    lines.append("")
    lines.append("setup-env:")
    lines.append(f"\t{python_cmd} -m venv env")
    lines.append(f"\t{python_cmd} -m pip install -r requirements.txt")
    lines.append("")
    lines.append("requirements:")
    lines.append(f"\t\"{activate_cmd}\"")
    lines.append(f"\t{python_cmd} -m pip freeze > requirements.txt")

    return "\n".join(lines)


if __name__ == "__main__":
    content = generate_makefile()
    with open("Makefile", "w") as f:
        f.write(content)
    print("Makefile generated successfully!")
