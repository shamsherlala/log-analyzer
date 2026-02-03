#!/usr/bin/env python3
"""
Log File Analyzer
Analyzes log files and generates summary reports
Useful for automotive testing logs, system logs, application logs, etc.
"""

import os
import re
from datetime import datetime
from collections import Counter

class LogAnalyzer:
    """Analyze log files and extract useful information"""
    
    def __init__(self, log_file_path):
        """
        Initialize the log analyzer
        
        Args:
            log_file_path (str): Path to the log file
        """
        self.log_file_path = log_file_path
        self.lines = []
        self.error_count = 0
        self.warning_count = 0
        self.info_count = 0
        self.total_lines = 0
        self.errors = []
        self.warnings = []
        
    def read_log_file(self):
        """Read the log file into memory"""
        try:
            with open(self.log_file_path, 'r', encoding='utf-8', errors='ignore') as f:
                self.lines = f.readlines()
                self.total_lines = len(self.lines)
            print(f"✓ Successfully read {self.total_lines} lines from {self.log_file_path}")
            return True
        except FileNotFoundError:
            print(f"✗ Error: File '{self.log_file_path}' not found")
            return False
        except Exception as e:
            print(f"✗ Error reading file: {str(e)}")
            return False
    
    def analyze(self):
        """Analyze the log file for errors, warnings, and info messages"""
        print("\n🔍 Analyzing log file...\n")
        
        for line_num, line in enumerate(self.lines, 1):
            line_lower = line.lower()
            
            # Check for ERROR messages
            if re.search(r'\berror\b', line_lower):
                self.error_count += 1
                self.errors.append({
                    'line_num': line_num,
                    'content': line.strip()
                })
            
            # Check for WARNING messages
            elif re.search(r'\bwarning\b|\bwarn\b', line_lower):
                self.warning_count += 1
                self.warnings.append({
                    'line_num': line_num,
                    'content': line.strip()
                })
            
            # Check for INFO messages
            elif re.search(r'\binfo\b', line_lower):
                self.info_count += 1
        
        print("✓ Analysis complete!")
    
    def generate_report(self):
        """Generate and display analysis report"""
        print("\n" + "="*70)
        print("📊 LOG ANALYSIS REPORT")
        print("="*70)
        print(f"\nFile: {self.log_file_path}")
        print(f"Analysis Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"\n{'─'*70}")
        print("SUMMARY:")
        print(f"{'─'*70}")
        print(f"Total Lines:      {self.total_lines}")
        print(f"ERROR messages:   {self.error_count}")
        print(f"WARNING messages: {self.warning_count}")
        print(f"INFO messages:    {self.info_count}")
        
        # Calculate percentages
        if self.total_lines > 0:
            error_pct = (self.error_count / self.total_lines) * 100
            warning_pct = (self.warning_count / self.total_lines) * 100
            info_pct = (self.info_count / self.total_lines) * 100
            
            print(f"\nError Rate:   {error_pct:.2f}%")
            print(f"Warning Rate: {warning_pct:.2f}%")
            print(f"Info Rate:    {info_pct:.2f}%")
        
        # Show first 5 errors if any exist
        if self.errors:
            print(f"\n{'─'*70}")
            print(f"FIRST {min(5, len(self.errors))} ERROR(S):")
            print(f"{'─'*70}")
            for i, error in enumerate(self.errors[:5], 1):
                print(f"\n[{i}] Line {error['line_num']}:")
                print(f"    {error['content'][:100]}...")  # Show first 100 chars
        
        # Show first 5 warnings if any exist
        if self.warnings:
            print(f"\n{'─'*70}")
            print(f"FIRST {min(5, len(self.warnings))} WARNING(S):")
            print(f"{'─'*70}")
            for i, warning in enumerate(self.warnings[:5], 1):
                print(f"\n[{i}] Line {warning['line_num']}:")
                print(f"    {warning['content'][:100]}...")  # Show first 100 chars
        
        # Health status
        print(f"\n{'─'*70}")
        print("HEALTH STATUS:")
        print(f"{'─'*70}")
        if self.error_count == 0:
            print("✓ HEALTHY - No errors found")
        elif self.error_count < 10:
            print("⚠ ATTENTION NEEDED - Few errors detected")
        else:
            print("✗ CRITICAL - Multiple errors detected")
        
        print("\n" + "="*70 + "\n")
    
    def save_report(self, output_file='analysis_report.txt'):
        """Save the analysis report to a file"""
        try:
            with open(output_file, 'w') as f:
                f.write("="*70 + "\n")
                f.write("LOG ANALYSIS REPORT\n")
                f.write("="*70 + "\n\n")
                f.write(f"File: {self.log_file_path}\n")
                f.write(f"Analysis Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                f.write(f"Total Lines: {self.total_lines}\n")
                f.write(f"ERROR messages: {self.error_count}\n")
                f.write(f"WARNING messages: {self.warning_count}\n")
                f.write(f"INFO messages: {self.info_count}\n\n")
                
                if self.errors:
                    f.write("\nERRORS:\n")
                    f.write("-"*70 + "\n")
                    for error in self.errors:
                        f.write(f"Line {error['line_num']}: {error['content']}\n")
                
                if self.warnings:
                    f.write("\nWARNINGS:\n")
                    f.write("-"*70 + "\n")
                    for warning in self.warnings:
                        f.write(f"Line {warning['line_num']}: {warning['content']}\n")
            
            print(f"✓ Report saved to: {output_file}")
        except Exception as e:
            print(f"✗ Error saving report: {str(e)}")


def create_sample_log():
    """Create a sample log file for testing"""
    sample_log_content = """2024-02-03 10:23:45 INFO System startup initiated
2024-02-03 10:23:46 INFO Loading configuration files
2024-02-03 10:23:47 INFO CAN bus initialization started
2024-02-03 10:23:48 WARNING CAN bus response timeout (100ms)
2024-02-03 10:23:49 INFO Retrying CAN bus connection
2024-02-03 10:23:50 INFO CAN bus connected successfully
2024-02-03 10:24:01 INFO IVI system check started
2024-02-03 10:24:02 ERROR Failed to connect to ECU module (ID: 0x123)
2024-02-03 10:24:03 WARNING High memory usage detected (85%)
2024-02-03 10:24:04 INFO Running diagnostic tests
2024-02-03 10:24:05 INFO Diagnostic test 1/10 completed
2024-02-03 10:24:06 INFO Diagnostic test 2/10 completed
2024-02-03 10:24:07 ERROR Timeout waiting for ECU response
2024-02-03 10:24:08 WARNING Temperature sensor reading out of range
2024-02-03 10:24:09 INFO Attempting automatic recovery
2024-02-03 10:24:10 INFO Recovery process initiated
2024-02-03 10:24:11 INFO All systems nominal
2024-02-03 10:24:12 INFO Test sequence completed
2024-02-03 10:24:13 WARNING Low battery voltage detected (11.8V)
2024-02-03 10:24:14 INFO System health check passed
"""
    
    with open('sample.log', 'w') as f:
        f.write(sample_log_content)
    
    print("✓ Sample log file 'sample.log' created")
    return 'sample.log'


def main():
    """Main function"""
    print("\n" + "="*70)
    print("📋 LOG FILE ANALYZER")
    print("="*70 + "\n")
    
    # Check if sample.log exists, if not create it
    if not os.path.exists('sample.log'):
        print("Sample log file not found. Creating one...\n")
        log_file = create_sample_log()
    else:
        log_file = 'sample.log'
    
    # Create analyzer instance
    analyzer = LogAnalyzer(log_file)
    
    # Read and analyze the log file
    if analyzer.read_log_file():
        analyzer.analyze()
        analyzer.generate_report()
        analyzer.save_report()
    else:
        print("\n✗ Failed to analyze log file")
    
    print("\n✓ Log analysis complete!\n")


if __name__ == "__main__":
    main()
