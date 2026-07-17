"""
=========================================================

SYNOME REPORT ENGINE

HTML Report Generator

Orchestrates the complete report generation
workflow.

=========================================================
"""

from pathlib import Path

from modules.report.report_statistics import (
    collect_statistics,
)

from modules.report.report_summary import (
    generate_summaries,
)

from modules.report.report_tables import (
    generate_tables,
)

from modules.report.report_interpretation import (
    generate_interpretations,
)

from modules.report.component_loader import (
    ComponentLoader,
)

from modules.report.template_engine import (
    TemplateEngine,
)

from modules.report.asset_manager import (
    AssetManager,
)

from modules.report.validator import (
    ReportValidator,
)


def generate_html_report(

    template_file,

    output_file,

    metadata,

    mapping_summary,

    native_deg,

    trinity_deg,

    native_plots,

    trinity_plots,

    report_assets,

):
    """
    Generate the complete SYNOME HTML report.
    """

    print()

    print("=" * 60)

    print("GENERATING SYNOME HTML REPORT")

    print("=" * 60)

    # -----------------------------------------------------
    # Statistics
    # -----------------------------------------------------

    statistics = collect_statistics(

        metadata,

        mapping_summary,

        native_deg,

        trinity_deg,

    )

    # -----------------------------------------------------
    # Summaries
    # -----------------------------------------------------

    summaries = generate_summaries(

        statistics,

    )

    # -----------------------------------------------------
    # Tables
    # -----------------------------------------------------

    tables = generate_tables(

        statistics,

    )

    # -----------------------------------------------------
    # Interpretations
    # -----------------------------------------------------

    interpretations = generate_interpretations(

        statistics,

    )

    # -----------------------------------------------------
    # Merge report context
    # -----------------------------------------------------

    context = {}

    context.update(statistics)

    context.update(summaries)

    context.update(tables)

    context.update(interpretations)

    # -----------------------------------------------------
    # Load Components
    # -----------------------------------------------------

    loader = ComponentLoader(

        Path(template_file).parent / "components",

    )

    components = loader.build()

    # -----------------------------------------------------
    # Copy Assets
    # -----------------------------------------------------

    assets = AssetManager(

        Path(output_file).parent,

    )

    assets.copy_native_plots(

        native_plots,

    )

    assets.copy_trinity_plots(

        trinity_plots,

    )

    # -----------------------------------------------------
    # Render Template
    # -----------------------------------------------------

    engine = TemplateEngine(

        template_file,

    )

    html = engine.build(

        components,

        context,

        {},

    )

    # -----------------------------------------------------
    # Validate
    # -----------------------------------------------------

    validator = ReportValidator()

    validator.build(

        html,

        components,

        context,

        report_assets,

    )

    # -----------------------------------------------------
    # Write Report
    # -----------------------------------------------------

    output_file = Path(

        output_file,

    )

    output_file.parent.mkdir(

        parents=True,

        exist_ok=True,

    )

    output_file.write_text(

        html,

        encoding="utf-8",

    )

    print()

    print("=" * 60)

    print("✓ HTML report generated successfully")

    print(output_file)

    print("=" * 60)

    print()

    return output_file