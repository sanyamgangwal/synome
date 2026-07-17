"""
=========================================================

SYNOME REPORT ENGINE

Report Summary

Generates executive summaries for every
major report section.

=========================================================
"""


# =========================================================
# Executive Summary
# =========================================================

def generate_executive_summary(

    statistics,

):
    """
    Generate overall report summary.
    """

    return (

        f"A total of "

        f"{statistics['TOTAL_SAMPLES']} "

        f"RNA sequencing samples "

        f"were analysed across "

        f"{statistics['TOTAL_CONDITIONS']} "

        f"experimental conditions. "

        f"The average alignment rate "

        f"was "

        f"{statistics['AVERAGE_MAPPING']}. "

        f"Native edgeR detected "

        f"{statistics['NATIVE_SIGNIFICANT']} "

        f"significant genes while "

        f"Trinity edgeR identified "

        f"{statistics['TRINITY_SIGNIFICANT']} "

        f"genes. "

        f"Overall agreement between "

        f"both analytical workflows "

        f"was "

        f"{statistics['METHOD_AGREEMENT']}."

    )


# =========================================================
# QC Summary
# =========================================================

def generate_qc_summary(

    statistics,

):
    """
    Generate sequencing quality summary.
    """

    return (

        f"The sequencing dataset "

        f"contains "

        f"{statistics['TOTAL_SAMPLES']} "

        f"samples comprising "

        f"{statistics['TOTAL_READS']} "

        f"reads. "

        f"Following preprocessing, "

        f"the data were suitable "

        f"for downstream alignment "

        f"and differential expression "

        f"analysis."

    )


# =========================================================
# Mapping Summary
# =========================================================

def generate_mapping_summary(

    statistics,

):
    """
    Generate mapping summary.
    """

    return (

        f"The average alignment "

        f"rate was "

        f"{statistics['AVERAGE_MAPPING']} "

        f"with the highest mapping "

        f"observed in "

        f"{statistics['BEST_MAPPING_SAMPLE']} "

        f"({statistics['BEST_MAPPING']}) "

        f"and the lowest mapping "

        f"in "

        f"{statistics['LOWEST_MAPPING_SAMPLE']} "

        f"({statistics['LOWEST_MAPPING']}). "

        f"{statistics['FAILED_MAPPING']} "

        f"samples failed the "

        f"minimum mapping threshold."

    )


# =========================================================
# Native edgeR Summary
# =========================================================

def generate_native_summary(

    statistics,

):
    """
    Native edgeR summary.
    """

    return (

        f"Native edgeR detected "

        f"{statistics['NATIVE_SIGNIFICANT']} "

        f"significant genes "

        f"including "

        f"{statistics['NATIVE_UP']} "

        f"upregulated and "

        f"{statistics['NATIVE_DOWN']} "

        f"downregulated genes "

        f"using an FDR threshold "

        f"of "

        f"{statistics['NATIVE_FDR']}."

    )


# =========================================================
# Trinity Summary
# =========================================================

def generate_trinity_summary(

    statistics,

):
    """
    Trinity edgeR summary.
    """

    return (

        f"Trinity edgeR identified "

        f"{statistics['TRINITY_SIGNIFICANT']} "

        f"significant genes "

        f"including "

        f"{statistics['TRINITY_UP']} "

        f"upregulated and "

        f"{statistics['TRINITY_DOWN']} "

        f"downregulated genes "

        f"using an FDR threshold "

        f"of "

        f"{statistics['TRINITY_FDR']}."

    )


# =========================================================
# Comparison Summary
# =========================================================

def generate_comparison_summary(

    statistics,

):
    """
    Comparison summary.
    """

    return (

        f"The Native and Trinity "

        f"edgeR workflows shared "

        f"{statistics['SHARED_GENES']} "

        f"differentially expressed "

        f"genes corresponding to "

        f"an overall agreement of "

        f"{statistics['METHOD_AGREEMENT']}. "

        f"The calculated Jaccard "

        f"index was "

        f"{statistics['JACCARD_INDEX']}."

    )


# =========================================================
# Master Summary Generator
# =========================================================

def generate_summaries(

    statistics,

):
    """
    Generate every report summary.
    """

    return {

        "EXECUTIVE_SUMMARY":

            generate_executive_summary(

                statistics

            ),

        "QC_SUMMARY":

            generate_qc_summary(

                statistics

            ),

        "MAPPING_SUMMARY":

            generate_mapping_summary(

                statistics

            ),

        "NATIVE_SUMMARY":

            generate_native_summary(

                statistics

            ),

        "TRINITY_SUMMARY":

            generate_trinity_summary(

                statistics

            ),

        "COMPARISON_SUMMARY":

            generate_comparison_summary(

                statistics

            ),

    }