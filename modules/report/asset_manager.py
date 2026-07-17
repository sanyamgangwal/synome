"""
=========================================================

SYNOME REPORT ENGINE

Asset Manager

Responsible for copying every resource required
by the HTML report.

Assets include

• CSS
• JavaScript
• Images
• Plot PNGs
• CSV files
• Logos
• Icons

=========================================================
"""

from pathlib import Path
import shutil


class AssetManager:
    """
    Handles every asset required by
    the HTML report.
    """

    def __init__(

        self,

        report_directory,

    ):

        self.report_directory = Path(

            report_directory

        )

        self.assets_directory = (

            self.report_directory

            / "assets"

        )

        self.assets_directory.mkdir(

            parents=True,

            exist_ok=True,

        )

    # -----------------------------------------------------

    def ensure_directory(

        self,

        directory,

    ):

        """
        Create directory if needed.
        """

        Path(

            directory

        ).mkdir(

            parents=True,

            exist_ok=True,

        )

    # -----------------------------------------------------

    def copy_file(

        self,

        source,

        destination,

    ):

        """
        Copy one file.

        Returns True if copied.
        """

        source = Path(source)

        destination = Path(destination)

        if not source.exists():

            print(

                f"⚠ Missing asset:\n"

                f"{source}"

            )

            return False

        destination.parent.mkdir(

            parents=True,

            exist_ok=True,

        )

        shutil.copy2(

            source,

            destination,

        )

        return True

    # -----------------------------------------------------

    def copy_directory(

        self,

        source,

        destination,

    ):

        """
        Copy entire directory.
        """

        source = Path(source)

        destination = Path(destination)

        if not source.exists():

            print(

                f"⚠ Missing directory:\n"

                f"{source}"

            )

            return

        destination.mkdir(

            parents=True,

            exist_ok=True,

        )

        for item in source.iterdir():

            if item.is_dir():

                shutil.copytree(

                    item,

                    destination / item.name,

                    dirs_exist_ok=True,

                )

            else:

                shutil.copy2(

                    item,

                    destination / item.name,

                )

    # -----------------------------------------------------

    def copy_native_plots(

        self,

        native_plot_directory,

    ):

        """
        Copy Native edgeR plots.
        """

        destination = (

            self.assets_directory

            / "native"

        )

        self.copy_directory(

            native_plot_directory,

            destination,

        )

    # -----------------------------------------------------

    def copy_trinity_plots(

        self,

        trinity_plot_directory,

    ):

        """
        Copy Trinity edgeR plots.
        """

        destination = (

            self.assets_directory

            / "trinity"

        )

        self.copy_directory(

            trinity_plot_directory,

            destination,

        )

    # -----------------------------------------------------

    def copy_mapping(

        self,

        mapping_directory,

    ):

        """
        Copy mapping files.
        """

        destination = (

            self.assets_directory

            / "mapping"

        )

        self.copy_directory(

            mapping_directory,

            destination,

        )

    # -----------------------------------------------------

    def copy_comparison(

        self,

        comparison_directory,

    ):

        """
        Copy comparison assets.
        """

        destination = (

            self.assets_directory

            / "comparison"

        )

        self.copy_directory(

            comparison_directory,

            destination,

        )

    # -----------------------------------------------------

    def copy_css(

        self,

        css_directory,

    ):

        """
        Copy CSS files.
        """

        destination = (

            self.report_directory

            / "css"

        )

        self.copy_directory(

            css_directory,

            destination,

        )

    # -----------------------------------------------------

    def copy_js(

        self,

        js_directory,

    ):

        """
        Copy JavaScript files.
        """

        destination = (

            self.report_directory

            / "js"

        )

        self.copy_directory(

            js_directory,

            destination,

        )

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
        Build report assets.
        """

        print()

        print("=" * 60)

        print(

            "Preparing report assets..."

        )

        print("=" * 60)

        self.copy_native_plots(

            native_plot_directory,

        )

        self.copy_trinity_plots(

            trinity_plot_directory,

        )

        self.copy_mapping(

            mapping_directory,

        )

        self.copy_comparison(

            comparison_directory,

        )

        self.copy_css(

            css_directory,

        )

        self.copy_js(

            js_directory,

        )

        print()

        print(

            "✓ Report assets ready."

        )

        print()