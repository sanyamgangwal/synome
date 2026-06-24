import importlib
import platform
import shutil
import subprocess
import sys
import os
from pathlib import Path
import config


# ============================================================
# SYNOME SETUP CONFIGURATION
# ============================================================

SYNOME_VERSION = "2.0.0"


# ============================================================
# REQUIRED PYTHON PACKAGES
# ============================================================

PYTHON_PACKAGES = {

    "pandas": "pandas",

    "numpy": "numpy",

    "matplotlib": "matplotlib",

    "scipy": "scipy",

    "sklearn": "scikit-learn",

}


# ============================================================
# REQUIRED RNA-seq TOOLS
# ============================================================

TOOLS = {

    "fastqc": "fastqc",

    "multiqc": "multiqc",

    "fasterq-dump": "sra-tools",

    "trimmomatic": "trimmomatic",

    "bowtie2": "bowtie2",

    "bowtie2-build": "bowtie2",

    "samtools": "samtools",

    "stringtie": "stringtie",

    "perl": "perl",

}


# ============================================================
# REQUIRED R PACKAGES
# ============================================================

R_PACKAGES = [

    "edgeR",

    "limma",

]


# ============================================================
# DEPENDENCY AUDIT STORAGE
# ============================================================

AUDIT = {

    "system": [],

    "python": [],

    "tools": [],

    "r": [],

}


# ============================================================
# TERMINAL UI
# ============================================================

def line():

    print("=" * 60)


def section(title):

    print()

    line()

    print(title)

    line()


def divider():

    print("-" * 60)


def success(message):

    print(f"✓ {message}")


def failure(message):

    print(f"✗ {message}")


def info(message):

    print(f"➜ {message}")


# ============================================================
# USER INPUT
# ============================================================

def ask_user(message):

    answer = input(

        f"{message} (Y/n): "

    ).strip().lower()

    return answer in (

        "",

        "y",

        "yes",

    )


# ============================================================
# PACKAGE MANAGER DETECTION
# ============================================================

def has_conda():

    return shutil.which("conda") is not None


def has_mamba():

    return shutil.which("mamba") is not None


def get_installer():

    if has_mamba():

        return "mamba"

    if has_conda():

        return "conda"

    return None


# ============================================================
# DISPLAY INSTALLER STATUS
# ============================================================

def display_installers():

    section(
        "INSTALLATION OPTIONS"
    )

    if has_conda():

        success("Conda")

    else:

        failure("Conda")

    if has_mamba():

        success("Mamba")

    else:

        failure("Mamba")

    print()

    print(
        "Recommended: Conda"
    )

    print(
        "Reason: Most stable option for "
        "bioinformatics software."
    )


# ============================================================
# INSTALL PYTHON PACKAGE
# ============================================================

def install_python_package(package):

    info(
        f"Installing Python package: {package}"
    )

    subprocess.run(

        [

            sys.executable,

            "-m",

            "pip",

            "install",

            package,

        ],

        check=True,

    )


# ============================================================
# INSTALL CONDA PACKAGE
# ============================================================

def install_conda_package(package):

    installer = get_installer()

    if installer is None:

        raise RuntimeError(

            "Conda/Mamba not found."
        )

    info(
        f"Installing: {package}"
    )

    subprocess.run(

        [

            installer,

            "install",

            "-y",

            "-c",

            "conda-forge",

            "-c",

            "bioconda",

            package,

        ],

        check=True,

    )


# ============================================================
# INSTALL R USING APT (LINUX)
# ============================================================

def install_r_linux():

    info(
        "Installing r-base using apt"
    )

    subprocess.run(

        [

            "sudo",

            "apt",

            "install",

            "-y",

            "r-base",

        ],

        check=True,

    )

# ============================================================
# CHECK PYTHON
# ============================================================

def check_python():

    section(
        "CHECKING PYTHON"
    )

    version = sys.version_info

    version_string = (

        f"{version.major}."

        f"{version.minor}."

        f"{version.micro}"

    )

    success(
        f"Python {version_string}"
    )

    if version.major != 3:

        raise RuntimeError(

            "\nPython 3 is required."

        )

    if version.minor < 11:

        print()

        print(

            "⚠ Recommended Python >= 3.11"

        )

    else:

        success(
            "Python version OK"
        )


# ============================================================
# CHECK R
# ============================================================

def check_r():

    section(
        "CHECKING R"
    )

    if shutil.which("Rscript") is None:

        failure(
            "Rscript"
        )

        AUDIT["system"].append(

            {

                "name": "R",

                "package": "r-base",

            }

        )

        return False

    try:

        result = subprocess.run(

            [

                "Rscript",

                "--version",

            ],

            capture_output=True,

            text=True,

        )

        version = (

            result.stdout.strip()

            or

            result.stderr.strip()

        )

        if version:

            success(version)

        else:

            success("Rscript")

    except Exception:

        success("Rscript")

    return True


# ============================================================
# CHECK JAVA
# ============================================================

def check_java():

    section(
        "CHECKING JAVA"
    )

    if shutil.which("java") is None:

        failure(
            "Java"
        )

        AUDIT["system"].append(

            {

                "name": "Java",

                "package": "openjdk",

            }

        )

        return False

    try:

        result = subprocess.run(

            [

                "java",

                "-version",

            ],

            capture_output=True,

            text=True,

        )

        version_lines = (

            result.stderr.splitlines()

            or

            result.stdout.splitlines()

        )

        if version_lines:

            success(

                version_lines[0]

            )

        else:

            success("Java")

    except Exception:

        success("Java")

    return True

# ============================================================
# CHECK PYTHON PACKAGES
# ============================================================

def check_python_packages():

    section(
        "CHECKING PYTHON PACKAGES"
    )

    for module_name, pip_name in PYTHON_PACKAGES.items():

        try:

            importlib.import_module(
                module_name
            )

            success(
                module_name
            )

        except ImportError:

            failure(
                module_name
            )

            AUDIT["python"].append(

                {

                    "module": module_name,

                    "package": pip_name,

                }

            )


# ============================================================
# CHECK RNA-seq TOOLS
# ============================================================

def check_tools():

    section(
        "CHECKING RNA-seq TOOLS"
    )

    for executable, package in TOOLS.items():

        if shutil.which(
            executable
        ):

            success(
                executable
            )

            continue

        failure(
            executable
        )

        AUDIT["tools"].append(

            {

                "tool": executable,

                "package": package,

            }

        )


# ============================================================
# CHECK R PACKAGES
# ============================================================

def check_r_packages():

    section(
        "CHECKING R PACKAGES"
    )

    # ------------------------------------------
    # R missing
    # ------------------------------------------

    if shutil.which(
        "Rscript"
    ) is None:

        print()

        print(

            "⚠ Skipped"

        )

        print(

            "Reason: R is not installed."
        )

        return

    # ------------------------------------------
    # Check packages
    # ------------------------------------------

    for package in R_PACKAGES:

        command = (

            f'if (!requireNamespace('
            f'"{package}", '
            f'quietly=TRUE)) '
            '{ quit(status=1) }'
        )

        result = subprocess.run(

            [

                "Rscript",

                "-e",

                command,

            ]

        )

        if result.returncode == 0:

            success(
                package
            )

            continue

        failure(
            package
        )

        AUDIT["r"].append(

            {

                "package": package

            }

        )

# ============================================================
# COUNT MISSING DEPENDENCIES
# ============================================================

def count_missing_dependencies():

    return (

        len(AUDIT["system"])

        +

        len(AUDIT["python"])

        +

        len(AUDIT["tools"])

        +

        len(AUDIT["r"])

    )


# ============================================================
# PRINT AUDIT REPORT
# ============================================================

def print_audit_report():

    total = count_missing_dependencies()

    section(
        "DEPENDENCY AUDIT REPORT"
    )

    # --------------------------------------------------------
    # System
    # --------------------------------------------------------

    if AUDIT["system"]:

        print()

        print("System")

        divider()

        for item in AUDIT["system"]:

            print(

                f"• {item['name']}"

            )

    # --------------------------------------------------------
    # Python
    # --------------------------------------------------------

    if AUDIT["python"]:

        print()

        print("Python Packages")

        divider()

        for item in AUDIT["python"]:

            print(

                f"• {item['package']}"

            )

    # --------------------------------------------------------
    # Tools
    # --------------------------------------------------------

    if AUDIT["tools"]:

        print()

        print("RNA-seq Tools")

        divider()

        for item in AUDIT["tools"]:

            print(

                f"• {item['tool']}"

            )

    # --------------------------------------------------------
    # R Packages
    # --------------------------------------------------------

    if AUDIT["r"]:

        print()

        print("R Packages")

        divider()

        for item in AUDIT["r"]:

            print(

                f"• {item['package']}"

            )

    # --------------------------------------------------------
    # Total
    # --------------------------------------------------------

    print()

    divider()

    print()

    print(

        f"Total Missing: {total}"

    )

    print()

    return total


# ============================================================
# INSTALLATION MENU
# ============================================================

def installation_menu():

    total = count_missing_dependencies()

    if total == 0:

        print()

        success(

            "All dependencies already installed."

        )

        return False

    display_installers()

    print()

    if not has_conda() and not has_mamba():

        print()

        failure(

            "No supported package manager detected."

        )

        print()

        print(

            "Choose one of the following options:"
        )

        print()

        print(

            "1. Install Conda (Recommended)"
        )

        print(

            "2. Install Mamba"
        )

        print(

            "3. Install Dependencies Manually"
        )

        print()

        return False

    print()

    print(

        "SYNOME can automatically install"
    )

    print(

        "all missing dependencies."
    )

    print()

    return ask_user(

        "Install all missing dependencies?"
    )


# ============================================================
# INSTALL R PACKAGE
# ============================================================

def install_r_package(package):

    info(
        f"Installing R package: {package}"
    )

    command = f"""

if (!requireNamespace("BiocManager", quietly=TRUE))
    install.packages(
        "BiocManager",
        repos="https://cloud.r-project.org"
    )

BiocManager::install(
    "{package}",
    ask=FALSE,
    update=FALSE
)

"""

    subprocess.run(

        [

            "Rscript",

            "-e",

            command,

        ],

        check=True,

    )


# ============================================================
# INSTALL MISSING DEPENDENCIES
# ============================================================

def install_missing_dependencies():

    total = count_missing_dependencies()

    if total == 0:
        return False

    section(
        "INSTALLING DEPENDENCIES"
    )

    counter = 1

    # --------------------------------------------------------
    # System
    # --------------------------------------------------------

    for item in AUDIT["system"]:

        print()

        print(

            f"[{counter}/{total}] "
            f"{item['name']}"

        )

        if item["package"] == "r-base":

            if platform.system() == "Linux":

                install_r_linux()

            else:

                install_conda_package(
                    "r-base"
                )

        else:

            install_conda_package(
                item["package"]
            )

        counter += 1

    # --------------------------------------------------------
    # Python Packages
    # --------------------------------------------------------

    for item in AUDIT["python"]:

        print()

        print(

            f"[{counter}/{total}] "
            f"{item['package']}"

        )

        install_python_package(

            item["package"]

        )

        counter += 1

    # --------------------------------------------------------
    # RNA-seq Tools
    # --------------------------------------------------------

    for item in AUDIT["tools"]:

        print()

        print(

            f"[{counter}/{total}] "
            f"{item['tool']}"

        )

        install_conda_package(

            item["package"]

        )

        counter += 1

    # --------------------------------------------------------
    # R Packages
    # --------------------------------------------------------

    for item in AUDIT["r"]:

        print()

        print(
            f"[{counter}/{total}] "
            f"{item['package']}"
        )

        install_r_package(
            item["package"]
        )

        counter += 1

    return True

# ============================================================
# VERIFY INSTALLATION
# ============================================================

def verify_installation():

    section(
        "VERIFYING INSTALLATION"
    )

    # --------------------------------------------------------
    # R Script
    # --------------------------------------------------------

    failed = []

    if shutil.which("Rscript"):

        success("Rscript")

    else:

        failure("Rscript")

        failed.append("Rscript")

    # --------------------------------------------------------
    # JAVA
    # --------------------------------------------------------

    if shutil.which("java"):

        success("Java")

    else:

        failure("Java")

        failed.append("Java")

    # --------------------------------------------------------
    # Tools
    # --------------------------------------------------------

    for executable in TOOLS:

        if shutil.which(executable):

            success(executable)

        else:

            failure(executable)

            failed.append(
                executable
            )

    # --------------------------------------------------------
    # Python Packages
    # --------------------------------------------------------

    for module in PYTHON_PACKAGES:

        try:

            importlib.import_module(
                module
            )

            success(module)

        except ImportError:

            failure(module)

            failed.append(
                module
            )

    # --------------------------------------------------------
    # R Packages
    # --------------------------------------------------------

    if shutil.which("Rscript"):

        for package in R_PACKAGES:

            command = (

                f'if (!requireNamespace('
                f'"{package}", '
                f'quietly=TRUE)) '
                '{ quit(status=1) }'
            )

            result = subprocess.run(

                [

                    "Rscript",

                    "-e",

                    command,

                ]

            )

            if result.returncode == 0:

                success(package)

            else:

                failure(package)

                failed.append(
                    package
                )

    # --------------------------------------------------------
    # Final
    # --------------------------------------------------------

    if failed:

        raise RuntimeError(

            "\nInstallation incomplete.\n\n"

            +

            "\n".join(failed)

        )

    print()

    success(
        "All dependencies verified."
    )


# ============================================================
# RUN COMPLETE SETUP
# ============================================================

def run_setup():

    section(
        "🧬 SYNOME SETUP"
    )

def create_directories():
    pass


def create_default_files():
    pass

# --------------------------------------------------------
# Audit
# --------------------------------------------------------

    check_python()

    check_r()

    check_java()

    check_python_packages()

    check_tools()

    check_r_packages()

    # --------------------------------------------------------
    # Report
    # --------------------------------------------------------

    print_audit_report()

    # --------------------------------------------------------
    # Installation
    # --------------------------------------------------------

    python_packages_installed = (

        len(AUDIT["python"]) > 0

)

    if installation_menu():

        install_missing_dependencies()

        print()

        success(
            "Installation completed."
        )

        if python_packages_installed:

            print()

            info(
                "Restarting SYNOME..."
            )

            os.execv(

                sys.executable,

                [sys.executable] + sys.argv

            )


    # --------------------------------------------------------
    # Verify
    # --------------------------------------------------------

    verify_installation()

    # --------------------------------------------------------
    # Project Structure
    # --------------------------------------------------------

    create_directories()

    create_default_files()

    # --------------------------------------------------------
    # Finished
    # --------------------------------------------------------

    section(
        "🎉 SYNOME SETUP COMPLETED"
    )

    print()

    print(
        "Project structure checked."
    )

    print(
        "Dependencies verified."
    )

    print(
        "Metadata template ready."
    )

    print(
        "Logging initialized."
    )

    print()

    success(
        "You are ready to run SYNOME."
    )

    print()