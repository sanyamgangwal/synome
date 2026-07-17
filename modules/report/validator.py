"""
=========================================================

SYNOME REPORT ENGINE

Validator

Validates every resource required before
the HTML report is generated.

=========================================================
"""

from pathlib import Path
import re


class ReportValidator:
    """
    Validate the complete report
    before export.
    """

    def __init__(self):

        self.errors = []

        self.warnings = []

    # -----------------------------------------------------

    def error(self, message):

        self.errors.append(message)

    # -----------------------------------------------------

    def warning(self, message):

        self.warnings.append(message)

    # -----------------------------------------------------

    def validate_file(
        self,
        file,
        required=True,
    ):
        """
        Validate one file.
        """

        file = Path(file)

        if not file.exists():

            if required:

                self.error(

                    f"Missing file:\n{file}"

                )

            else:

                self.warning(

                    f"Optional file missing:\n{file}"

                )

            return False

        return True

    # -----------------------------------------------------

    def validate_directory(
        self,
        directory,
    ):
        """
        Validate directory.
        """

        directory = Path(directory)

        if not directory.exists():

            self.error(

                f"Missing directory:\n{directory}"

            )

            return False

        return True

    # -----------------------------------------------------

    def validate_components(
        self,
        components,
    ):
        """
        Ensure every component
        contains HTML.
        """

        for name, html in components.items():

            if not html.strip():

                self.error(

                    f"Empty component:\n{name}"

                )

    # -----------------------------------------------------

    def validate_statistics(
        self,
        statistics,
    ):
        """
        Ensure statistics dictionary
        is not empty.
        """

        if not statistics:

            self.error(

                "Statistics dictionary is empty."

            )

            return

        for key, value in statistics.items():

            if value is None:

                self.warning(

                    f"Statistic '{key}' is None."

                )

    # -----------------------------------------------------

    def validate_placeholders(
        self,
        html,
    ):
        """
        Detect unreplaced placeholders.
        """

        placeholders = re.findall(

            r"\{\{.*?\}\}",

            html,

        )

        if placeholders:

            self.error(

                "Unresolved placeholders found:\n"

                + "\n".join(placeholders)

            )

    # -----------------------------------------------------

    def validate_internal_links(
        self,
        html,
    ):
        """
        Check that every internal anchor
        has a matching id.
        """

        ids = set(

            re.findall(

                r'id="([^"]+)"',

                html,

            )

        )

        anchors = re.findall(

            r'href="#([^"]+)"',

            html,

        )

        for anchor in anchors:

            if anchor not in ids:

                self.warning(

                    f"Broken internal link: #{anchor}"

                )

    # -----------------------------------------------------

    def validate_report(
        self,
        html,
    ):
        """
        Validate generated HTML.
        """

        if "<html" not in html.lower():

            self.error(

                "Missing <html> tag."

            )

        if "</html>" not in html.lower():

            self.error(

                "Missing </html> tag."

            )

        if "<body" not in html.lower():

            self.error(

                "Missing <body>."

            )

    # -----------------------------------------------------

    def validate_assets(
        self,
        asset_directory,
    ):
        """
        Validate report asset folder.
        """

        asset_directory = Path(asset_directory)

        self.validate_directory(

            asset_directory

        )

    # -----------------------------------------------------

    def summary(self):
        """
        Print validation summary.
        """

        print()

        print("=" * 60)

        print("REPORT VALIDATION")

        print("=" * 60)

        if self.errors:

            print()

            print("ERRORS")

            print("-" * 60)

            for e in self.errors:

                print("•", e)

        if self.warnings:

            print()

            print("WARNINGS")

            print("-" * 60)

            for w in self.warnings:

                print("•", w)

        if (

            not self.errors

            and

            not self.warnings

        ):

            print()

            print(

                "✓ Validation successful."

            )

        print()

    # -----------------------------------------------------

    def build(
        self,
        html,
        components,
        statistics,
        asset_directory,
    ):
        """
        Run complete validation.
        """

        self.validate_assets(

            asset_directory

        )

        self.validate_components(

            components

        )

        self.validate_statistics(

            statistics

        )

        self.validate_placeholders(

            html

        )

        self.validate_internal_links(

            html

        )

        self.validate_report(

            html

        )

        self.summary()

        if self.errors:

            raise RuntimeError(

                "\nReport validation failed."

            )

        return True