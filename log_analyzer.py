import re
from datetime import datetime
from collections import Counter

class LogAnalyzer:
    """Automates parsing of application logs and generates performance reports"""

    def __init__(self, log_file):
        self.log_file = log_file
        self.errors = []
        self.warnings = []
        self.info_count = 0
        self.error_types = Counter()

    def parse_logs(self):
        """Parse log file and extract errors, warnings, info"""
        try:
            with open(self.log_file, 'r') as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if not line:
                        continue

                    if 'ERROR' in line.upper():
                        self.errors.append(f"Line {line_num}: {line}")
                        # Extract error category using regex
                        match = re.search(r'ERROR[:\s-]*([\w\s]+)', line, re.IGNORECASE)
                        if match:
                            error_type = match.group(1).strip().split()[0]
                            self.error_types[error_type] += 1

                    elif 'WARNING' in line.upper():
                        self.warnings.append(f"Line {line_num}: {line}")

                    elif 'INFO' in line.upper():
                        self.info_count += 1

            return True

        except FileNotFoundError:
            print(f"Error: File {self.log_file} not found")
            return False
        except Exception as e:
            print(f"Error parsing logs: {e}")
            return False

    def generate_report(self):
        """Generate automated performance report"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("performance_report.txt", "w") as report:
            report.write("=" * 50 + "\n")
            report.write("LOG ANALYSIS & PERFORMANCE REPORT\n")
            report.write("=" * 50 + "\n")
            report.write(f"Generated On: {timestamp}\n")
            report.write(f"Source File: {self.log_file}\n\n")

            report.write("SUMMARY STATISTICS\n")
            report.write("-" * 30 + "\n")
            report.write(f"Total INFO logs: {self.info_count}\n")
            report.write(f"Total WARNINGS: {len(self.warnings)}\n")
            report.write(f"Total ERRORS: {len(self.errors)}\n")
            report.write(f"Error Rate: {len(self.errors)/(self.info_count+1)*100:.1f}%\n\n")

            report.write("TOP ERROR CATEGORIES\n")
            report.write("-" * 30 + "\n")
            if self.error_types:
                for error_type, count in self.error_types.most_common(5):
                    report.write(f"{error_type}: {count} occurrences\n")
            else:
                report.write("No errors detected\n")

            report.write("\nLAST 5 ERRORS FOUND\n")
            report.write("-" * 30 + "\n")
            for error in self.errors[-5:]:
                report.write(f"{error}\n")

        print(f"Report saved to performance_report.txt")
        print(f"Summary: {len(self.errors)} errors, {len(self.warnings)} warnings found")

def create_sample_log():
    """Creates application.log for testing if you don't have one"""
    sample_data = """2026-08-26 09:00:01 INFO Application startup completed
2026-08-26 09:05:12 WARNING High memory usage detected: 82%
2026-08-26 09:10:45 ERROR Database connection failed: timeout
2026-08-26 09:15:30 INFO User authentication successful
2026-08-26 09:20:18 ERROR API request failed: 500 Internal Server Error
2026-08-26 09:25:03 WARNING Disk space below 15%
2026-08-26 09:30:55 ERROR Database connection failed: connection refused
2026-08-26 09:35:22 INFO Scheduled backup completed
2026-08-26 09:40:11 ERROR Timeout error: service unavailable
2026-08-26 09:45:33 INFO Health check passed
"""
    with open("application.log", "w") as f:
        f.write(sample_data)
    print("Sample log file created: application.log")

if __name__ == "__main__":
    # Step 1: Create sample log for testing
    create_sample_log()

    # Step 2: Run analyzer
    analyzer = LogAnalyzer("application.log")
    if analyzer.parse_logs():
        analyzer.generate_report()