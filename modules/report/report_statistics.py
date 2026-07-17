"""
=========================================================

SYNOME REPORT ENGINE

Report Statistics

Collects every statistic required by the
SYNOME HTML report.

This module contains NO HTML.

It only reads pipeline outputs and returns
a dictionary of statistics.

=========================================================
"""

from pathlib import Path
from datetime import datetime

import pandas as pd


# =========================================================
# Utility Functions
# =========================================================

def _require_file(file_path):
    """
    Ensure a required file exists.
    """

    file_path = Path(file_path)

    if not file_path.exists():

        raise FileNotFoundError(

            f"\nRequired file not found:\n"

            f"{file_path}"

        )

    return file_path


# =========================================================
# Metadata
# =========================================================

def collect_metadata(

    metadata_csv,

):
    """
    Collect metadata statistics.

    Parameters
    ----------
    metadata_csv : str or Path

    Returns
    -------
    dict
    """

    metadata_csv = _require_file(

        metadata_csv

    )

    metadata = pd.read_csv(

        metadata_csv

    )

    if "sample_id" not in metadata.columns:

        raise ValueError(

            "metadata.csv is missing "

            "'sample_id' column."

        )

    if "condition" not in metadata.columns:

        raise ValueError(

            "metadata.csv is missing "

            "'condition' column."

        )

    total_samples = len(

        metadata

    )

    conditions = sorted(

        metadata["condition"]

        .unique()

        .tolist()

    )

    statistics = {

        # -------------------------------------------------

        "TOTAL_SAMPLES":

            total_samples,

        "TOTAL_CONDITIONS":

            len(

                conditions

            ),

        "CONDITIONS":

            ", ".join(

                conditions

            ),

        "CONDITION_LIST":

            conditions,

        "SAMPLE_IDS":

            metadata[

                "sample_id"

            ].tolist(),

        "GENERATED_DATE":

            datetime.now().strftime(

                "%d %B %Y"

            ),

        "CURRENT_YEAR":

            datetime.now().year,

        "PIPELINE_STATUS":

            "SUCCESS",

    }

    return statistics


# =========================================================
# Project Information
# =========================================================

def collect_project_information():
    """
    Static project information.

    These values may later be loaded
    from a configuration file.
    """

    return {

        "PROJECT_NAME":

            "RNA-Seq Differential Expression Analysis",

        "PROJECT_DESCRIPTION":

            "Integrated RNA sequencing analysis "

            "performed using the SYNOME "

            "computational pipeline.",

        "DATASET":

            "Alzheimer's Disease",

        "SPECIES":

            "Homo sapiens",

        "REFERENCE_GENOME":

            "GRCh38",

        "ANNOTATION":

            "GENCODE",

        "PLATFORM":

            "Illumina",

        "PIPELINE_VERSION":

            "SYNOME v1.0",

    }

# =========================================================
# Mapping Statistics
# =========================================================

def collect_mapping_statistics(

    mapping_summary_csv,

    minimum_mapping_rate=90.0,

):
    """
    Collect mapping statistics from
    mapping_summary.csv.

    Parameters
    ----------
    mapping_summary_csv : str or Path

    minimum_mapping_rate : float

    Returns
    -------
    dict
    """

    mapping_summary_csv = _require_file(

        mapping_summary_csv

    )

    mapping = pd.read_csv(

        mapping_summary_csv

    )

    required_columns = [

        "Sample",

        "Total Reads",

        "Mapped Reads",

        "Mapping Rate (%)",

    ]

    missing = [

        column

        for column in required_columns

        if column not in mapping.columns

    ]

    if missing:

        raise ValueError(

            "mapping_summary.csv is missing:\n"

            + "\n".join(missing)

        )

    total_reads = int(

        mapping["Total Reads"].sum()

    )

    mapped_reads = int(

        mapping["Mapped Reads"].sum()

    )

    average_mapping = float(

        mapping["Mapping Rate (%)"].mean()

    )

    best_row = mapping.loc[

        mapping["Mapping Rate (%)"].idxmax()

    ]

    worst_row = mapping.loc[

        mapping["Mapping Rate (%)"].idxmin()

    ]

    failed = mapping[

        mapping["Mapping Rate (%)"]

        < minimum_mapping_rate

    ]

    if average_mapping >= 95:

        mapping_quality = "Excellent"

        mapping_score = 100

    elif average_mapping >= 90:

        mapping_quality = "Very Good"

        mapping_score = 95

    elif average_mapping >= 80:

        mapping_quality = "Good"

        mapping_score = 85

    elif average_mapping >= 70:

        mapping_quality = "Moderate"

        mapping_score = 70

    else:

        mapping_quality = "Poor"

        mapping_score = 50

    statistics = {

    "TOTAL_READS":

        f"{total_reads:,}",

    "TOTAL_MAPPED_READS":

        f"{mapped_reads:,}",

    "AVERAGE_MAPPING":

        f"{average_mapping:.2f}%",

    "AVERAGE_MAPPING_VALUE":

        average_mapping,

    "BEST_MAPPING":

        f"{best_row['Mapping Rate (%)']:.2f}%",

    "BEST_MAPPING_SAMPLE":

        best_row["Sample"],

    "LOWEST_MAPPING":

        f"{worst_row['Mapping Rate (%)']:.2f}%",

    "LOWEST_MAPPING_SAMPLE":

        worst_row["Sample"],

    "FAILED_MAPPING":

        len(failed),

    "FAILED_MAPPING_SAMPLES":

        failed["Sample"].tolist(),

    "MAPPING_SCORE":

        mapping_score,

    "MAPPING_QUALITY":

        mapping_quality,

    # -----------------------------------------------------
    # DataFrames used by report_tables.py
    # -----------------------------------------------------

    "MAPPING_RESULTS":

        mapping,

}

    return statistics

# =========================================================
# Native edgeR Statistics
# =========================================================

def collect_native_statistics(

    native_deg_csv,

    fdr_threshold=0.05,

    logfc_threshold=1.0,

):
    """
    Collect statistics from Native edgeR
    differential expression results.

    Parameters
    ----------
    native_deg_csv : str or Path

    Returns
    -------
    dict
    """

    native_deg_csv = _require_file(

        native_deg_csv

    )

    deg = pd.read_csv(

        native_deg_csv,

        sep=None,

        engine="python",

        index_col=0,

    )

    required_columns = [

        "logFC",

        "PValue",

        "FDR",

        "logCPM",

    ]

    missing = [

        column

        for column in required_columns

        if column not in deg.columns

    ]

    if missing:

        raise ValueError(

            "Native edgeR results missing:\n"

            + "\n".join(missing)

        )

    significant = deg[

        (deg["FDR"] <= fdr_threshold)

        &

        (

            deg["logFC"].abs()

            >= logfc_threshold

        )

    ]

    upregulated = significant[

        significant["logFC"] > 0

    ]

    downregulated = significant[

        significant["logFC"] < 0

    ]

    if len(significant):

        top_up = significant.loc[

            significant["logFC"].idxmax()

        ]

        top_down = significant.loc[

            significant["logFC"].idxmin()

        ]

    else:

        top_up = None

        top_down = None

    statistics = {

        "TOTAL_GENES":

            len(

                deg

            ),

        "NATIVE_SIGNIFICANT":

            len(

                significant

            ),

        "NATIVE_UP":

            len(

                upregulated

            ),

        "NATIVE_DOWN":

            len(

                downregulated

            ),

        "NATIVE_FDR":

            fdr_threshold,

        "NATIVE_LOGFC":

            logfc_threshold,

        "NATIVE_MEDIAN_LOGFC":

            round(

                deg["logFC"].median(),

                3,

            ),

        "NATIVE_MEAN_LOGFC":

            round(

                deg["logFC"].mean(),

                3,

            ),

    }

    if top_up is not None:

        statistics.update(

            {

                "NATIVE_TOP_UP_GENE":

                    str(

                        top_up.name

                    ),

                "NATIVE_TOP_UP_LOGFC":

                    round(

                        top_up["logFC"],

                        3,

                    ),

                "NATIVE_TOP_UP_FDR":

                    top_up["FDR"],

            }

        )

    else:

        statistics.update(

            {

                "NATIVE_TOP_UP_GENE": "-",

                "NATIVE_TOP_UP_LOGFC": "-",

                "NATIVE_TOP_UP_FDR": "-",

            }

        )

    if top_down is not None:

        statistics.update(

            {

                "NATIVE_TOP_DOWN_GENE":

                    str(

                        top_down.name

                    ),

                "NATIVE_TOP_DOWN_LOGFC":

                    round(

                        top_down["logFC"],

                        3,

                    ),

                "NATIVE_TOP_DOWN_FDR":

                    top_down["FDR"],

            }

        )

    else:

        statistics.update(

            {

                "NATIVE_TOP_DOWN_GENE": "-",

                "NATIVE_TOP_DOWN_LOGFC": "-",

                "NATIVE_TOP_DOWN_FDR": "-",

            }

        )

    top10 = (

        significant

        .sort_values(

            "FDR"

        )

        .head(

            10

        )

    )

    statistics[

        "NATIVE_TOP10"

    ] = top10

    statistics[

        "NATIVE_RESULTS"

    ] = deg

    statistics[

        "NATIVE_SIGNIFICANT_RESULTS"

    ] = significant

    return statistics

# =========================================================
# Trinity edgeR Statistics
# =========================================================

def collect_trinity_statistics(

    trinity_deg_csv,

    fdr_threshold=0.05,

    logfc_threshold=1.0,

):
    """
    Collect statistics from Trinity edgeR
    differential expression results.

    Parameters
    ----------
    trinity_deg_csv : str or Path

    Returns
    -------
    dict
    """

    trinity_deg_csv = _require_file(

        trinity_deg_csv

    )

    deg = pd.read_csv(

        trinity_deg_csv,

        sep=None,

        engine="python",

        index_col=0,

    )

    required_columns = [

        "logFC",

        "PValue",

        "FDR",

        "logCPM",

    ]

    missing = [

        column

        for column in required_columns

        if column not in deg.columns

    ]

    if missing:

        raise ValueError(

            "Trinity edgeR results missing:\n"

            + "\n".join(

                missing

            )

        )

    significant = deg[

        (deg["FDR"] <= fdr_threshold)

        &

        (

            deg["logFC"].abs()

            >= logfc_threshold

        )

    ]

    upregulated = significant[

        significant["logFC"] > 0

    ]

    downregulated = significant[

        significant["logFC"] < 0

    ]

    if len(significant):

        top_up = significant.loc[

            significant["logFC"].idxmax()

        ]

        top_down = significant.loc[

            significant["logFC"].idxmin()

        ]

    else:

        top_up = None

        top_down = None

    statistics = {

        "TRINITY_SIGNIFICANT":

            len(

                significant

            ),

        "TRINITY_UP":

            len(

                upregulated

            ),

        "TRINITY_DOWN":

            len(

                downregulated

            ),

        "TRINITY_FDR":

            fdr_threshold,

        "TRINITY_LOGFC":

            logfc_threshold,

        "TRINITY_MEDIAN_LOGFC":

            round(

                deg["logFC"].median(),

                3,

            ),

        "TRINITY_MEAN_LOGFC":

            round(

                deg["logFC"].mean(),

                3,

            ),

    }

    if top_up is not None:

        statistics.update(

            {

                "TRINITY_TOP_UP_GENE":

                    str(

                        top_up.name

                    ),

                "TRINITY_TOP_UP_LOGFC":

                    round(

                        top_up["logFC"],

                        3,

                    ),

                "TRINITY_TOP_UP_FDR":

                    top_up["FDR"],

            }

        )

    else:

        statistics.update(

            {

                "TRINITY_TOP_UP_GENE": "-",

                "TRINITY_TOP_UP_LOGFC": "-",

                "TRINITY_TOP_UP_FDR": "-",

            }

        )

    if top_down is not None:

        statistics.update(

            {

                "TRINITY_TOP_DOWN_GENE":

                    str(

                        top_down.name

                    ),

                "TRINITY_TOP_DOWN_LOGFC":

                    round(

                        top_down["logFC"],

                        3,

                    ),

                "TRINITY_TOP_DOWN_FDR":

                    top_down["FDR"],

            }

        )

    else:

        statistics.update(

            {

                "TRINITY_TOP_DOWN_GENE": "-",

                "TRINITY_TOP_DOWN_LOGFC": "-",

                "TRINITY_TOP_DOWN_FDR": "-",

            }

        )

    top10 = (

        significant

        .sort_values(

            "FDR"

        )

        .head(

            10

        )

    )

    statistics[

        "TRINITY_TOP10"

    ] = top10

    statistics[

        "TRINITY_RESULTS"

    ] = deg

    statistics[

        "TRINITY_SIGNIFICANT_RESULTS"

    ] = significant

    return statistics

# =========================================================
# Method Comparison Statistics
# =========================================================

def collect_comparison_statistics(

    native_statistics,

    trinity_statistics,

):
    """
    Compare Native edgeR and Trinity edgeR
    differential expression results.

    Parameters
    ----------
    native_statistics : dict

    trinity_statistics : dict

    Returns
    -------
    dict
    """

    native = native_statistics[

        "NATIVE_SIGNIFICANT_RESULTS"

    ].copy()

    trinity = trinity_statistics[

        "TRINITY_SIGNIFICANT_RESULTS"

    ].copy()

    native_genes = set(

        native.index

    )

    trinity_genes = set(

        trinity.index

    )

    shared = (

        native_genes

        &

        trinity_genes

    )

    native_only = (

        native_genes

        -

        trinity_genes

    )

    trinity_only = (

        trinity_genes

        -

        native_genes

    )

    union = (

        native_genes

        |

        trinity_genes

    )

    if len(union):

        agreement = (

            len(shared)

            / len(union)

            * 100

        )

    else:

        agreement = 0

    if len(union):

        jaccard = (

            len(shared)

            / len(union)

        )

    else:

        jaccard = 0

    correlation = None

    spearman = None

    shared_table = None

    if shared:

        native_shared = native.loc[

            sorted(

                shared

            )

        ][

            ["logFC"]

        ]

        trinity_shared = trinity.loc[

            sorted(

                shared

            )

        ][

            ["logFC"]

        ]

        merged = native_shared.join(

            trinity_shared,

            lsuffix="_native",

            rsuffix="_trinity",

        )

        correlation = merged[

            "logFC_native"

        ].corr(

            merged[

                "logFC_trinity"

            ],

            method="pearson",

        )

        spearman = merged[

            "logFC_native"

        ].corr(

            merged[

                "logFC_trinity"

            ],

            method="spearman",

        )

        shared_table = merged

    else:

        shared_table = pd.DataFrame()

    if agreement >= 95:

        agreement_level = "Excellent"

    elif agreement >= 85:

        agreement_level = "Very High"

    elif agreement >= 70:

        agreement_level = "High"

    elif agreement >= 50:

        agreement_level = "Moderate"

    else:

        agreement_level = "Low"

    statistics = {

        "METHOD_AGREEMENT":

            f"{agreement:.2f}%",

        "METHOD_AGREEMENT_VALUE":

            agreement,

        "AGREEMENT_LEVEL":

            agreement_level,

        "JACCARD_INDEX":

            round(

                jaccard,

                3,

            ),

        "SHARED_GENES":

            len(

                shared

            ),

        "NATIVE_UNIQUE":

            len(

                native_only

            ),

        "TRINITY_UNIQUE":

            len(

                trinity_only

            ),

        "PEARSON_CORRELATION":

            (

                round(

                    correlation,

                    4,

                )

                if correlation is not None

                else None

            ),

        "SPEARMAN_CORRELATION":

            (

                round(

                    spearman,

                    4,

                )

                if spearman is not None

                else None

            ),

        "SHARED_GENE_LIST":

            sorted(

                shared

            ),

        "NATIVE_ONLY_LIST":

            sorted(

                native_only

            ),

        "TRINITY_ONLY_LIST":

            sorted(

                trinity_only

            ),

        "SHARED_RESULTS":

            shared_table,

    }

    return statistics

# =========================================================
# Master Statistics Collector
# =========================================================

def collect_statistics(

    metadata_csv,

    mapping_summary_csv,

    native_deg_csv,

    trinity_deg_csv,

):
    """
    Collect every statistic required by
    the SYNOME report.

    Parameters
    ----------
    metadata_csv : str or Path

    mapping_summary_csv : str or Path

    native_deg_csv : str or Path

    trinity_deg_csv : str or Path

    Returns
    -------
    dict
    """

    statistics = {}

    # -----------------------------------------------------
    # Project Information
    # -----------------------------------------------------

    statistics.update(

        collect_project_information()

    )

    # -----------------------------------------------------
    # Metadata
    # -----------------------------------------------------

    metadata = collect_metadata(

        metadata_csv,

    )

    statistics.update(

        metadata

    )

    # -----------------------------------------------------
    # Mapping
    # -----------------------------------------------------

    mapping = collect_mapping_statistics(

        mapping_summary_csv,

    )

    statistics.update(

        mapping

    )

    # -----------------------------------------------------
    # Native edgeR
    # -----------------------------------------------------

    native = collect_native_statistics(

        native_deg_csv,

    )

    statistics.update(

        native

    )

    # -----------------------------------------------------
    # Trinity edgeR
    # -----------------------------------------------------

    trinity = collect_trinity_statistics(

        trinity_deg_csv,

    )

    statistics.update(

        trinity

    )

    # -----------------------------------------------------
    # Comparison
    # -----------------------------------------------------

    comparison = collect_comparison_statistics(

        native,

        trinity,

    )

    statistics.update(

        comparison

    )

    # -----------------------------------------------------
    # Report Information
    # -----------------------------------------------------

    statistics.update(

        {

            "REPORT_STATUS":

                "SUCCESS",

            "REPORT_GENERATED":

                datetime.now().strftime(

                    "%d %B %Y %H:%M"

                ),

            "PIPELINE_RUNTIME":

                "N/A",

            "RESULT_ARCHIVE":

                "results.zip",

        }

    )

    return statistics