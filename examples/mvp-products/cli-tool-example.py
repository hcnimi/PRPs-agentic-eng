#!/usr/bin/env python3
"""
Example CLI Tool Pattern

This demonstrates the standard pattern for building CLI applications
with proper argument parsing, error handling, and extensibility.

Usage:
    python cli-tool-example.py --help
    python cli-tool-example.py process --input file.txt --output result.txt
    python cli-tool-example.py analyze --data data.json --verbose
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, Any, Optional


class CLITool:
    """Main CLI tool class following standard patterns."""
    
    def __init__(self):
        self.verbose = False
    
    def setup_parser(self) -> argparse.ArgumentParser:
        """Set up command-line argument parser."""
        parser = argparse.ArgumentParser(
            description="Example CLI tool demonstrating standard patterns"
        )
        parser.add_argument(
            "--verbose", "-v", 
            action="store_true",
            help="Enable verbose output"
        )
        
        subparsers = parser.add_subparsers(dest="command", help="Available commands")
        
        # Process command
        process_parser = subparsers.add_parser("process", help="Process input file")
        process_parser.add_argument("--input", "-i", required=True, help="Input file")
        process_parser.add_argument("--output", "-o", required=True, help="Output file")
        
        # Analyze command
        analyze_parser = subparsers.add_parser("analyze", help="Analyze data")
        analyze_parser.add_argument("--data", "-d", required=True, help="Data file")
        
        return parser
    
    def log(self, message: str, level: str = "INFO") -> None:
        """Log message if verbose mode is enabled."""
        if self.verbose:
            print(f"[{level}] {message}", file=sys.stderr)
    
    def handle_error(self, error: Exception, context: str = "") -> None:
        """Handle errors consistently."""
        error_msg = f"Error{f' in {context}' if context else ''}: {error}"
        print(error_msg, file=sys.stderr)
        sys.exit(1)
    
    def process_command(self, input_file: str, output_file: str) -> None:
        """Handle process command."""
        try:
            self.log(f"Processing {input_file} -> {output_file}")
            
            input_path = Path(input_file)
            if not input_path.exists():
                raise FileNotFoundError(f"Input file not found: {input_file}")
            
            # Example processing logic
            content = input_path.read_text()
            processed_content = content.upper()  # Simple transformation
            
            output_path = Path(output_file)
            output_path.write_text(processed_content)
            
            self.log("Processing completed successfully")
            print(f"Processed content written to: {output_file}")
            
        except Exception as e:
            self.handle_error(e, "process command")
    
    def analyze_command(self, data_file: str) -> None:
        """Handle analyze command."""
        try:
            self.log(f"Analyzing data from {data_file}")
            
            data_path = Path(data_file)
            if not data_path.exists():
                raise FileNotFoundError(f"Data file not found: {data_file}")
            
            # Example analysis logic
            with open(data_path) as f:
                data = json.load(f)
            
            analysis = {
                "total_items": len(data) if isinstance(data, list) else len(data.keys()),
                "data_type": type(data).__name__,
                "sample_keys": list(data.keys())[:5] if isinstance(data, dict) else None
            }
            
            self.log("Analysis completed")
            print(json.dumps(analysis, indent=2))
            
        except Exception as e:
            self.handle_error(e, "analyze command")
    
    def run(self, args: Optional[list] = None) -> None:
        """Main entry point for the CLI tool."""
        parser = self.setup_parser()
        parsed_args = parser.parse_args(args)
        
        self.verbose = parsed_args.verbose
        
        if not parsed_args.command:
            parser.print_help()
            sys.exit(1)
        
        if parsed_args.command == "process":
            self.process_command(parsed_args.input, parsed_args.output)
        elif parsed_args.command == "analyze":
            self.analyze_command(parsed_args.data)
        else:
            print(f"Unknown command: {parsed_args.command}", file=sys.stderr)
            sys.exit(1)


def main():
    """Entry point for the CLI application."""
    tool = CLITool()
    tool.run()


if __name__ == "__main__":
    main()