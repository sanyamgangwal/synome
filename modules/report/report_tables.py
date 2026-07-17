"""
=========================================================

SYNOME REPORT ENGINE

Report Tables

Generates HTML tables for the report.

=========================================================
"""

import pandas as pd


# =========================================================
# Generic HTML Table Generator
# =========================================================

def dataframe_to_html(

    dataframe,

    table_id="table",

):
    """
    Convert a pandas DataFrame into
    a styled HTML table.
    """

    if dataframe is None:

        return "<p>No data available.</p>"

    if dataframe.empty:

        return "<p>No data available.</p>"

    return dataframe.to_html(

        classes=[

            "synome-table",

            "display",

        ],

        table_id=table_id,

        border=0,

        index=True,

        escape=False,

    )


# =========================================================
# Mapping Table
# =========================================================

def generate_mapping_table(

    statistics,

):
    """
    Mapping summary table.
    """

    return dataframe_to_html(

        statistics["MAPPING_RESULTS"],

        "mapping_table",

    )


# =========================================================
# Native Top Genes
# =========================================================

def generate_native_table(

    statistics,

):
    """
    Native edgeR top genes.
    """

    return dataframe_to_html(

        statistics["NATIVE_TOP10"],

        "native_table",

    )


# =========================================================
# Trinity Top Genes
# =========================================================

def generate_trinity_table(

    statistics,

):
    """
    Trinity edgeR top genes.
    """

    return dataframe_to_html(

        statistics["TRINITY_TOP10"],

        "trinity_table",

    )


# =========================================================
# Shared Gene Table
# =========================================================

def generate_shared_gene_table(

    statistics,

):
    """
    Shared DEG table.
    """

    return dataframe_to_html(

        statistics["SHARED_RESULTS"],

        "shared_table",

    )


# =========================================================
# Native Complete Gene Table
# =========================================================

def generate_native_gene_table(

    statistics,

):
    """
    Complete Native results.
    """

    return dataframe_to_html(

        statistics["NATIVE_RESULTS"],

        "native_gene_table",

    )


# =========================================================
# Trinity Complete Gene Table
# =========================================================

def generate_trinity_gene_table(

    statistics,

):
    """
    Complete Trinity results.
    """

    return dataframe_to_html(

        statistics["TRINITY_RESULTS"],

        "trinity_gene_table",

    )


# =========================================================
# Master Generator
# =========================================================

def generate_tables(

    statistics,

):
    """
    Generate every HTML table
    required by the report.
    """

    return {

        "MAPPING_TABLE":

            generate_mapping_table(

                statistics

            ),

        "NATIVE_TOP_GENES":

            generate_native_table(

                statistics

            ),

        "TRINITY_TOP_GENES":

            generate_trinity_table(

                statistics

            ),

        "SHARED_GENE_TABLE":

            generate_shared_gene_table(

                statistics

            ),

        "NATIVE_GENE_TABLE":

            generate_native_gene_table(

                statistics

            ),

        "TRINITY_GENE_TABLE":

            generate_trinity_gene_table(

                statistics

            ),

    }