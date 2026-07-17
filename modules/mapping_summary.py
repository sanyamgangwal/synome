from pathlib import Path

import pandas as pd


def generate_mapping_summary(
    mapping_stats_directory,
    output_csv,
):
    """
    Create a mapping summary table from
    samtools flagstat outputs.

    Returns
    -------
    pandas.DataFrame
    """

    mapping_stats_directory = Path(
        mapping_stats_directory
    )

    output_csv = Path(
        output_csv
    )

    if not mapping_stats_directory.exists():

        raise FileNotFoundError(

            f"\nDirectory not found:\n"

            f"{mapping_stats_directory}"

        )

    records = []

    for stats_file in sorted(

        mapping_stats_directory.glob(

            "*_mapping_stats.txt"

        )

    ):

        sample = stats_file.name.replace(

            "_mapping_stats.txt",

            ""

        )

        total = None

        mapped = None

        with open(

            stats_file,

            "r",

            encoding="utf-8",

        ) as f:

            for line in f:

                line = line.strip()

                # Total reads
                if "in total" in line:

                    total = int(

                        line.split()[0]

                    )

                # Mapped reads
                elif (

                    " mapped"

                    in line

                    and

                    "mate"

                    not in line

                ):

                    mapped = int(

                        line.split()[0]

                    )

        if (

            total is None

            or

            mapped is None

        ):

            print(

                f"⚠ Could not parse: {stats_file.name}"

            )

            continue

        percentage = round(

            (mapped / total) * 100,

            2,

        )

        records.append(

            {

                "Sample": sample,

                "Total Reads": total,

                "Mapped Reads": mapped,

                "Mapping Rate (%)": percentage,

            }

        )

    df = pd.DataFrame(

        records

    )

    output_csv.parent.mkdir(

        parents=True,

        exist_ok=True,

    )

    df.to_csv(

        output_csv,

        index=False,

    )

    print()

    print("=" * 60)

    print("Mapping summary generated.")

    print(f"Samples : {len(df)}")

    print(f"Output  : {output_csv}")

    print("=" * 60)

    print()

    return df