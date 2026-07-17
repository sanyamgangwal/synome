from pathlib import Path

ROOT = Path(__file__).parent

LOGS = ROOT / "logs"
LOG_FILE = LOGS / "synome.log"

DATA = ROOT / "data"

RAW = DATA / "raw"
FASTQ = DATA / "fastq"
TRIMMED = DATA / "trimmed"

REFERENCE_DIR = DATA / "reference"
REFERENCE = REFERENCE_DIR

INDEX = DATA / "index"
BOWTIE_INDEX = INDEX / "genome"

METADATA_DIR = DATA / "metadata"
METADATA = METADATA_DIR / "metadata.csv"

QC_RAW = DATA / "qc_raw"
MULTIQC_RAW = DATA / "multiqc_raw"

QC_TRIMMED = DATA / "qc_trimmed"
MULTIQC_TRIMMED = DATA / "multiqc_trimmed"

ALIGNMENTS = DATA / "alignments"

STRINGTIE = DATA / "stringtie"

COUNTS = DATA / "counts"
SAMPLE_LIST = COUNTS / "sample_list.txt"

TRINITY_SAMPLES = COUNTS / "samples.txt"
TRINITY_MATRIX = COUNTS / "gene_count_matrix.tsv"

RESULTS = DATA / "results"

NATIVE_EDGER = RESULTS / "native_edger"
NATIVE_PLOTS = NATIVE_EDGER / "plots"
NATIVE_NORMALIZED = NATIVE_EDGER / "normalized_counts.csv"
NATIVE_DEG = NATIVE_EDGER / "edger_results.csv"

TRINITY_EDGER = RESULTS / "trinity_edger"
TRINITY_PLOTS = TRINITY_EDGER / "plots"
TRINITY_NORMALIZED = TRINITY_EDGER / "normalized_counts.csv"
TRINITY_DEG = TRINITY_EDGER / "edger_results.csv"

COMPARISON = RESULTS / "comparison"

MAPPING_STATS = RESULTS / "mapping_stats"

PLOTS = RESULTS / "plots"

RESOURCES = ROOT / "resources"

ADAPTERS = RESOURCES / "adapters" / "TruSeq3-PE.fa"

PREPDE = RESOURCES / "adapters" / "stringtie" / "prepDE.py3"

EDGER = ROOT / "scripts" / "edger_analysis.R"

REPORT = ROOT / "report"

REPORT_HTML = REPORT / "report.html"


REPORT_LAYOUT = REPORT / "layout.html"

REPORT_TEMPLATE = REPORT / "report_template.html"

REPORT_STYLE = REPORT / "style.css"

REPORT_SCRIPT = REPORT / "script.js"

REPORT_ASSETS = REPORT / "assets"

REPORT_NATIVE = REPORT_ASSETS / "native"

REPORT_TRINITY = REPORT_ASSETS / "trinity"

REPORT_MAPPING = REPORT_ASSETS / "mapping"

REPORT_COMPARISON = REPORT_ASSETS / "comparison"