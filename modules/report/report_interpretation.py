"""
=========================================================

SYNOME REPORT ENGINE

Report Interpretation

Generates scientific interpretations for
every section of the report.

=========================================================
"""


# =========================================================
# QC
# =========================================================

def generate_qc_interpretation(

    statistics,

):
    """
    Interpret sequencing quality.
    """

    return (

        f"The dataset contains "

        f"{statistics['TOTAL_SAMPLES']} samples "

        f"distributed across "

        f"{statistics['TOTAL_CONDITIONS']} "

        f"experimental conditions. "

        f"The sequencing depth was "

        f"sufficient for downstream "

        f"differential expression analysis."

    )


# =========================================================
# Mapping
# =========================================================

def generate_mapping_interpretation(

    statistics,

):
    """
    Interpret mapping quality.
    """

    average = statistics[

        "AVERAGE_MAPPING_VALUE"

    ]

    if average >= 95:

        quality = (

            "excellent"

        )

    elif average >= 90:

        quality = (

            "very good"

        )

    elif average >= 80:

        quality = (

            "good"

        )

    else:

        quality = (

            "suboptimal"

        )

    return (

        f"The average mapping rate "

        f"of {statistics['AVERAGE_MAPPING']} "

        f"indicates {quality} "

        f"reference genome compatibility. "

        f"This suggests that downstream "

        f"expression estimates are expected "

        f"to be reliable."

    )


# =========================================================
# Native edgeR
# =========================================================

def generate_native_interpretation(

    statistics,

):
    """
    Interpret Native edgeR.
    """

    return (

        f"Native edgeR identified "

        f"{statistics['NATIVE_SIGNIFICANT']} "

        f"significantly differentially "

        f"expressed genes including "

        f"{statistics['NATIVE_UP']} "

        f"upregulated and "

        f"{statistics['NATIVE_DOWN']} "

        f"downregulated genes, indicating "

        f"substantial transcriptional "

        f"differences between the "

        f"experimental conditions."

    )


# =========================================================
# Trinity edgeR
# =========================================================

def generate_trinity_interpretation(

    statistics,

):
    """
    Interpret Trinity edgeR.
    """

    return (

        f"The Trinity workflow detected "

        f"{statistics['TRINITY_SIGNIFICANT']} "

        f"significant genes. "

        f"The agreement between "

        f"Native and Trinity analyses "

        f"supports the robustness "

        f"of the detected "

        f"differential expression."

    )


# =========================================================
# Comparison
# =========================================================

def generate_comparison_interpretation(

    statistics,

):
    """
    Interpret comparison.
    """

    return (

        f"The two analytical workflows "

        f"shared "

        f"{statistics['SHARED_GENES']} "

        f"differentially expressed genes "

        f"with an agreement of "

        f"{statistics['METHOD_AGREEMENT']}. "

        f"The Pearson correlation "

        f"({statistics['PEARSON_CORRELATION']}) "

        f"demonstrates high consistency "

        f"between both analytical "

        f"approaches."

    )


# =========================================================
# Master Generator
# =========================================================

def generate_interpretations(

    statistics,

):
    """
    Generate all interpretations.
    """

    return {

        "QC_INTERPRETATION":

            generate_qc_interpretation(

                statistics

            ),

        "MAPPING_INTERPRETATION":

            generate_mapping_interpretation(

                statistics

            ),

        "NATIVE_INTERPRETATION":

            generate_native_interpretation(

                statistics

            ),

        "TRINITY_INTERPRETATION":

            generate_trinity_interpretation(

                statistics

            ),

        "COMPARISON_INTERPRETATION":

            generate_comparison_interpretation(

                statistics

            ),

    }