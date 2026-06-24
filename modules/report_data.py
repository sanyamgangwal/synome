from datetime import datetime


class ReportData:

    def __init__(self):

        self.organism = "Unknown"

        self.comparison = "Unknown"

        self.reference = "Unknown"

        self.generated = datetime.now().strftime(
            "%d %b %Y %H:%M"
        )

        self.version = "2.0.0"

        self.samples = 0

        self.total_reads = 0

        self.mapping_rate = 0

        self.genes = 0

        self.de_genes = 0

        self.upregulated = 0

        self.downregulated = 0

        self.fastqc = "N/A"

        self.multiqc = "N/A"

        self.alignment = "N/A"

        self.edger = "N/A"

        self.runtime = "Unknown"

        self.output = ""

        self.html = ""  