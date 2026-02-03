# 📋 Log File Analyzer

A Python tool to analyze log files and generate comprehensive reports. Useful for automotive testing logs (DLT, CAN), system logs, and application logs. Automatically detects errors, warnings, and provides health status.

## 📋 Features

- **Automated Analysis**: Scan log files for ERROR, WARNING, and INFO messages
- **Detailed Reports**: Generate summary with statistics and percentages
- **Export Capability**: Save analysis reports to text files
- **Sample Data**: Includes automotive-themed sample log for testing
- **Docker Support**: Containerized for easy deployment
- **Health Status**: Automatic assessment of log file health

## 🛠️ Technologies Used

- **Python 3.11** - Core programming language
- **Regular Expressions** - Pattern matching for log parsing
- **Docker** - Containerization

## 📦 Project Structure

```
log-analyzer/
├── log_analyzer.py      # Main Python script
├── requirements.txt     # Python dependencies (none needed!)
├── Dockerfile          # Docker configuration
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- Docker (optional, for containerized deployment)

### Running Locally (Without Docker)

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/log-analyzer.git
cd log-analyzer
```

2. Run the script:
```bash
python3 log_analyzer.py
```

The script will automatically create a sample log file if none exists.

### Running with Docker

1. Build the Docker image:
```bash
docker build -t log-analyzer .
```

2. Run the container:
```bash
docker run --rm log-analyzer
```

### Analyzing Your Own Log Files

Modify the `main()` function to point to your log file:

```python
# In log_analyzer.py
log_file = 'your_log_file.log'
analyzer = LogAnalyzer(log_file)
```

## 📊 Sample Output

```
======================================================================
📊 LOG ANALYSIS REPORT
======================================================================

File: sample.log
Analysis Time: 2024-02-03 14:30:25

──────────────────────────────────────────────────────────────────────
SUMMARY:
──────────────────────────────────────────────────────────────────────
Total Lines:      20
ERROR messages:   2
WARNING messages: 3
INFO messages:    13

Error Rate:   10.00%
Warning Rate: 15.00%
Info Rate:    65.00%

──────────────────────────────────────────────────────────────────────
HEALTH STATUS:
──────────────────────────────────────────────────────────────────────
⚠ ATTENTION NEEDED - Few errors detected
```

## 🎯 Use Cases

### Automotive Testing
- Analyze DLT (Diagnostic Log and Trace) files
- Parse CAN bus logs
- Review ECU diagnostic outputs
- Monitor test bench results

### General Purpose
- Application log analysis
- System log monitoring
- CI/CD pipeline log parsing
- Error tracking and reporting

## 🔧 Customization

### Adding New Log Levels

Edit the `analyze()` method to detect custom log levels:

```python
# Add your custom pattern
elif re.search(r'\bdebug\b', line_lower):
    self.debug_count += 1
```

### Changing Report Format

Modify the `generate_report()` method to customize output format.

## 📝 What I Learned

- Python file I/O operations
- Regular expressions for pattern matching
- Object-oriented programming (classes)
- Docker containerization
- Log analysis techniques
- Automotive log formats (DLT, CAN)

## 🎯 Future Improvements

- [ ] Support for multiple log formats (JSON, XML, CSV)
- [ ] Real-time log monitoring
- [ ] Web dashboard for visualization
- [ ] Email alerts for critical errors
- [ ] Integration with automotive tools (CANoe, DTS Monaco)
- [ ] Advanced filtering options
- [ ] Performance metrics tracking

## 💼 Relevance to Automotive Industry

This tool is particularly useful for:
- **Test Engineers**: Analyze automated test results
- **DevOps Engineers**: Monitor CI/CD pipeline logs
- **Quality Assurance**: Track defect patterns
- **System Integration**: Debug ECU communication issues

## 👤 Author

**Shamsher Lala**
- LinkedIn: [linkedin.com/in/shamsherlala](https://linkedin.com/in/shamsherlala)
- Email: shamsherlala95@gmail.com
- Background: Automotive Software Test Engineer

## 📄 License

This project is open source and available for learning purposes.

---

**Note:** This is a learning project demonstrating DevOps and automation skills for the automotive industry.
