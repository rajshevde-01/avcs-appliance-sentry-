#!/usr/bin/env python3
import argparse
import yaml
import sys
from src.core import ApplianceAuditor
from src.reporter import ReportGenerator
from rich.console import Console

console = Console()

def main():
    parser = argparse.ArgumentParser(description='AVCS Appliance Sentry')
    subparsers = parser.add_subparsers(dest='command')
    
    scan_parser = subparsers.add_parser('scan')
    scan_parser.add_argument('--config', required=True, help='Path to config.yaml')
    scan_parser.add_argument('--format', choices=['text', 'json'], default='text')
    scan_parser.add_argument('--output', help='Output file path')

    args = parser.parse_args()

    if args.command == 'scan':
        with open(args.config, 'r') as f:
            config = yaml.safe_load(f)
        
        auditor = ApplianceAuditor(config)
        results = auditor.run_all()
        
        reporter = ReportGenerator(results)
        if args.format == 'json':
            reporter.to_json(args.output)
        else:
            reporter.to_console()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()