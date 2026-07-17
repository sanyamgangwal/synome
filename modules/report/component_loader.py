"""
=========================================================

SYNOME REPORT ENGINE

Component Loader

Loads every HTML component required
to build the final report.

=========================================================
"""

from pathlib import Path


class ComponentLoader:
    """
    Loads report HTML components.
    """

    def __init__(

        self,

        component_directory,

    ):

        self.component_directory = Path(

            component_directory

        )

        if not self.component_directory.exists():

            raise FileNotFoundError(

                f"\nComponent directory not found:\n"

                f"{self.component_directory}"

            )

    # -----------------------------------------------------

    def load(

        self,

        filename,

    ):
        """
        Load one HTML component.
        """

        file = (

            self.component_directory

            / filename

        )

        if not file.exists():

            raise FileNotFoundError(

                f"\nMissing component:\n"

                f"{file}"

            )

        return file.read_text(

            encoding="utf-8"

        )

    # -----------------------------------------------------

    def load_all(

        self,

    ):
        """
        Load every report component.

        Returns
        -------
        dict
        """

        components = {

            "SIDEBAR":

                self.load(

                    "sidebar.html"

                ),

            "HERO":

                self.load(

                    "hero.html"

                ),

            "DASHBOARD":

                self.load(

                    "dashboard.html"

                ),

            "PROJECT":

                self.load(

                    "project.html"

                ),

            "PIPELINE":

                self.load(

                    "pipeline.html"

                ),

            "QC":

                self.load(

                    "qc.html"

                ),

            "MAPPING":

                self.load(

                    "mapping.html"

                ),

            "NATIVE":

                self.load(

                    "native.html"

                ),

            "TRINITY":

                self.load(

                    "trinity.html"

                ),

            "COMPARISON":

                self.load(

                    "comparison.html"

                ),

            "DOWNLOADS":

                self.load(

                    "downloads.html"

                ),

            "FOOTER":

                self.load(

                    "footer.html"

                ),

        }

        return components

    # -----------------------------------------------------

    def validate(

        self,

        components,

    ):
        """
        Ensure every component
        contains HTML.
        """

        for name, html in components.items():

            if not html.strip():

                raise ValueError(

                    f"\nComponent is empty:\n"

                    f"{name}"

                )

        return True

    # -----------------------------------------------------

    def build(

        self,

    ):
        """
        Load and validate
        every component.
        """

        print()

        print("=" * 60)

        print(

            "Loading HTML components..."

        )

        print("=" * 60)

        components = self.load_all()

        self.validate(

            components

        )

        print(

            f"✓ Loaded "

            f"{len(components)} "

            f"components."

        )

        print()

        return components