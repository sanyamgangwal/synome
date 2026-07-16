import subprocess
from pathlib import Path

from dataclasses import dataclass
from pathlib import Path

from modules.edger_output import EdgeROutput

@dataclass
class EdgeROutput:
    directory: Path
    normalized: Path
    deg: Path
    plots: Path


def run_native_edger(
    r_script,
    count_matrix,
    metadata,
    output_directory,
):
    r_script = Path(r_script)
    count_matrix = Path(count_matrix)
    metadata = Path(metadata)
    output_directory = Path(output_directory)

    if not r_script.exists():
        raise FileNotFoundError(f"R script not found:\n{r_script}")

    if not count_matrix.exists():
        raise FileNotFoundError(f"Count matrix not found:\n{count_matrix}")

    if not metadata.exists():
        raise FileNotFoundError(f"Metadata not found:\n{metadata}")

    output_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    normalized_counts = (
        output_directory
        / "normalized_counts.csv"
    )

    deg_results = (
        output_directory
        / "edger_results.csv"
    )

    if (
        normalized_counts.exists()
        and
        deg_results.exists()
    ):

        print("\n" + "=" * 60)
        print("Native edgeR already completed.")
        print("=" * 60)

    return EdgeROutput(
        directory=output_directory,
        normalized=normalized_counts,
        deg=deg_results,
        plots=output_directory,
    )

    print("\n" + "=" * 60)
    print("Running Native edgeR")
    print("=" * 60)

    subprocess.run(
        [
            "Rscript",
            str(r_script),
            str(count_matrix),
            str(metadata),
            str(output_directory),
        ],
        check=True,
    )

    if not normalized_counts.exists():
        raise RuntimeError(
            "normalized_counts.csv was not generated."
        )

    if not deg_results.exists():
        raise RuntimeError(
            "edger_results.csv was not generated."
        )

    print("✅ Native edgeR completed.")

    return EdgeROutput(
    directory=output_directory,
    normalized=normalized_counts,
    deg=deg_results,
    plots=output_directory / "plots",
    bcv=output_directory / "BCV_plot.png",
    mds=output_directory / "MDS_plot.png",
)