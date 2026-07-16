from pathlib import Path
import subprocess
from shutil import copy2
from modules.edger_output import EdgeROutput


def run_trinity_edger(
    matrix_file,
    samples_file,
    output_directory,
):
    """
    Run Trinity Differential Expression Analysis
    using edgeR.

    Parameters
    ----------
    matrix_file : str or Path
        Trinity-compatible gene count matrix (.tsv)

    samples_file : str or Path
        Trinity samples.txt file

    output_directory : str or Path
        Directory where Trinity outputs will be written

    Returns
    -------
    Path
        Output directory containing Trinity DE results.
    """

    matrix_file = Path(matrix_file)
    samples_file = Path(samples_file)
    output_directory = Path(output_directory)

    print("\n========== DEBUG TRINITY ==========")
    print("Matrix exists :", matrix_file.exists())
    print("Samples exists:", samples_file.exists())
    print("Output dir    :", output_directory)
    print("Files in dir  :", list(output_directory.iterdir()))
    print("===================================\n")

    if not matrix_file.exists():

        raise FileNotFoundError(

            f"\nMatrix file not found:\n"

            f"{matrix_file}"

        )

    if not samples_file.exists():

        raise FileNotFoundError(

            f"\nSamples file not found:\n"

            f"{samples_file}"

        )

    output_directory.mkdir(

        parents=True,

        exist_ok=True,

    )

    print("Checking skip condition...")
    print((output_directory / "normalized_counts.csv").exists())
    print((output_directory / "edger_results.csv").exists())

    # --------------------------------------------------
    # Skip if already completed
    # --------------------------------------------------

    if (
    (output_directory / "normalized_counts.csv").exists()
    and
    (output_directory / "edger_results.csv").exists()
):
        print()

        print("=" * 60)
        print("✅ Trinity edgeR already completed.")
        print("=" * 60)

        return EdgeROutput(
            directory=output_directory,
            normalized=output_directory / "normalized_counts.csv",
            deg=output_directory / "edger_results.csv",
            plots=output_directory / "plots",
        )

    print()

    print("=" * 60)

    print("Running Trinity Differential Expression (edgeR)")

    print("=" * 60)

    print("=== DEBUG ===")
    print("Matrix:", matrix_file)
    print("Samples:", samples_file)
    print("Output:", output_directory)

    print("Running run_DE_analysis.pl ...")

    subprocess.run(

        [

            "run_DE_analysis.pl",

            "--matrix",

            str(matrix_file),

            "--method",

            "edgeR",

            "--samples_file",

            str(samples_file),

        ],

        cwd=output_directory,

        check=True,

    )

    print("Finished run_DE_analysis.pl")
    print("Contents of output directory:")
    print(list(output_directory.iterdir()))

    edge_dirs = list(output_directory.glob("edgeR.*.dir"))

    print("edge_dirs =", edge_dirs)

    if not edge_dirs:
        raise RuntimeError(
            "Trinity edgeR output directory was not created."
        )

    edge_dir = edge_dirs[0]

    deg_file = next(

        edge_dir.glob("*.edgeR.DE_results"),

        None,

    )

    count_file = next(

        edge_dir.glob("*.edgeR.count_matrix"),

        None,

    )

    if deg_file is None:

        raise RuntimeError(

            "Trinity DEG results not found."

        )

    if count_file is None:

        raise RuntimeError(

            "Trinity count matrix not found."

        )
    
    plots_dir = output_directory / "plots"

    plots_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    copy2(

        deg_file,

        output_directory / "edger_results.csv",

    )

    copy2(

        count_file,

        output_directory / "normalized_counts.csv",

    )


    print()

    print("=" * 60)

    print("✅ Trinity edgeR completed successfully.")

    print("=" * 60)

    return EdgeROutput(
        directory=output_directory,
        normalized=output_directory / "normalized_counts.csv",
        deg=output_directory / "edger_results.csv",
        plots=plots_dir,
    )