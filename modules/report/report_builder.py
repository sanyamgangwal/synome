"""
=========================================================

SYNOME REPORT ENGINE

Report Builder

Coordinates the complete report generation
workflow.

=========================================================
"""

from pathlib import Path

from .asset_manager import AssetManager
from .component_loader import ComponentLoader
from .template_engine import TemplateEngine
from .validator import ReportValidator


class ReportBuilder:
    """
    Main report builder.
    """

    def __init__(

        self,

        report_directory,

        template_file,

        component_directory,

        statistics,

        generated_html,

    ):

        self.report_directory = Path(

            report_directory

        )

        self.output_file = (

            self.report_directory

            / "report.html"

        )

        self.statistics = statistics

        self.generated_html = generated_html

        self.asset_manager = AssetManager(

            self.report_directory

        )

        self.component_loader = ComponentLoader(

            component_directory

        )

        self.template_engine = TemplateEngine(

            template_file

        )

        self.validator = ReportValidator()

    # -----------------------------------------------------

    def prepare_assets(

        self,

        native_plot_directory,

        trinity_plot_directory,

        mapping_directory,

        comparison_directory,

        css_directory,

        js_directory,

    ):
        """
        Copy all report assets.
        """

        self.asset_manager.build(

            native_plot_directory,

            trinity_plot_directory,

            mapping_directory,

            comparison_directory,

            css_directory,

            js_directory,

        )

    # -----------------------------------------------------

    def render(self):
        """
        Render report HTML.
        """

        components = (

            self.component_loader.build()

        )

        html = (

            self.template_engine.build(

                components,

                self.statistics,

                self.generated_html,

            )

        )

        self.validator.build(

            html,

            components,

            self.statistics,

            self.report_directory

            / "assets",

        )

        return html

    # -----------------------------------------------------

    def save(

        self,

        html,

    ):
        """
        Save report.
        """

        self.output_file.parent.mkdir(

            parents=True,

            exist_ok=True,

        )

        self.output_file.write_text(

            html,

            encoding="utf-8",

        )

    # -----------------------------------------------------

    def summary(self):
        """
        Print generation summary.
        """

        print()

        print("=" * 60)

        print(

            "SYNOME REPORT"

        )

        print("=" * 60)

        print()

        print(

            f"Output : "

            f"{self.output_file}"

        )

        print(

            f"Statistics : "

            f"{len(self.statistics)}"

        )

        print()

        print(

            "✓ Report generated successfully."

        )

        print()

    # -----------------------------------------------------

    def build(

        self,

        native_plot_directory,

        trinity_plot_directory,

        mapping_directory,

        comparison_directory,

        css_directory,

        js_directory,

    ):
        """
        Complete report workflow.
        """

        print()

        print("=" * 60)

        print(

            "Generating SYNOME Report..."

        )

        print("=" * 60)

        self.prepare_assets(

            native_plot_directory,

            trinity_plot_directory,

            mapping_directory,

            comparison_directory,

            css_directory,

            js_directory,

        )

        html = self.render()

        self.save(

            html,

        )

        self.summary()

        return self.output_file