"""
=========================================================

SYNOME REPORT ENGINE

Template Engine

Responsible for rendering the final
HTML report.

=========================================================
"""

from pathlib import Path


class TemplateEngine:
    """
    Lightweight HTML template renderer.
    """

    def __init__(

        self,

        template_file,

    ):

        self.template_file = Path(

            template_file

        )

        if not self.template_file.exists():

            raise FileNotFoundError(

                f"\nTemplate not found:\n"

                f"{self.template_file}"

            )

        self.template = self.template_file.read_text(

            encoding="utf-8"

        )

    # -----------------------------------------------------

    def inject_components(

        self,

        components,

    ):
        """
        Replace HTML component placeholders.
        """

        html = self.template

        for key, value in components.items():

            html = html.replace(

                "{{"

                + key

                + "}}",

                value,

            )

        return html

    # -----------------------------------------------------

    def inject_statistics(

        self,

        html,

        statistics,

    ):
        """
        Replace report statistics.
        """

        for key, value in statistics.items():

            html = html.replace(

                "{{"

                + key.upper()

                + "}}",

                str(value),

            )

        return html

    # -----------------------------------------------------

    def inject_lists(

        self,

        html,

        lists,

    ):
        """
        Replace generated HTML lists.

        Used later for

        • Tables

        • Download cards

        • Gene lists

        • QC summaries

        """

        for key, value in lists.items():

            html = html.replace(

                "{{"

                + key.upper()

                + "}}",

                value,

            )

        return html

    # -----------------------------------------------------

    def clean(

        self,

        html,

    ):
        """
        Remove unreplaced placeholders.
        """

        import re

        html = re.sub(

            r"\{\{.*?\}\}",

            "",

            html,

        )

        return html

    # -----------------------------------------------------

    def build(

        self,

        components,

        statistics,

        generated_html,

    ):
        """
        Render complete report.
        """

        html = self.inject_components(

            components,

        )

        html = self.inject_statistics(

            html,

            statistics,

        )

        html = self.inject_lists(

            html,

            generated_html,

        )

        html = self.clean(

            html,

        )

        return html                                                                             