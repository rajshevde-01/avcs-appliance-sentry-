import json
from rich.table import Table
from rich.console import Console

class ReportGenerator:
    def __init__(self, results):
        self.results = results
        self.console = Console()

    def to_console(self):
        table = Table(title="AVCS Audit Results")
        table.add_column("Host", style="cyan")
        table.add_column("Type", style="magenta")
        table.add_column("Vulnerability", style="yellow")
        table.add_column("Status", style="bold")
        table.add_column("Detail")

        for r in self.results:
            status_style = "green" if r.get("status") == "SECURE" else "red"
            table.add_row(
                r['host'], 
                r['type'], 
                r.get('vulnerability', 'N/A'), 
                f"[{status_style}]{r['status']}[/ {status_style}]", 
                r['detail']
            )
        self.console.print(table)

    def to_json(self, path):
        with open(path, 'w') if path else sys.stdout as f:
            json.dump(self.results, f, indent=2)