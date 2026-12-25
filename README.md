<div align="center">

<img src="assets/network-diagnostic-banner.png" alt="Network Diagnostic Tool banner" width="100%">

# Network Diagnostic Tool

A Python-based command-line utility for basic network diagnostics.

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)](https://www.python.org/)

</div>

## About

Network Diagnostic Tool is a command-line project written in Python. It brings several basic network diagnostic tasks together in one menu-driven application.

## Features

- **Network Interface Information** — displays the host name, local IP address, and available MAC addresses.
- **Public IP Lookup** — retrieves the public IP address.
- **Advanced DNS Lookup** — looks up IPv4 and IPv6 addresses for a domain.
- **Port Range Scanner** — checks a range of TCP ports on a target host.
- **Network Speed Test** — runs `speedtest-cli` and returns ping, download, and upload results.
- **Diagnostic Report** — exports public-IP and speed-test results to `network_report.txt`.

## Requirements

- Python 3
- An internet connection for public IP lookup and speed testing
- The Python packages listed in `requirements.txt`

## Installation

Clone your GitHub repository (replace the URL below with your repository's actual URL):

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

Optionally, create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the application from the project directory:

```bash
python main.py
```

Choose an option from the displayed menu and follow the prompts.

## Project Structure

```text
Network_Diagnostic_Tool/
├── main.py
├── network_info.py
├── connection.py
├── Advanced_DNS_Lookup.py
├── port_range_scanner.py
├── speed_test.py
├── report.py
├── requirements.txt
├── README.md
└── assets/
    └── network-diagnostic-banner.png
```

## Responsible Use

Use the port scanner only on systems and networks that you own or have explicit permission to test. Scanning systems without authorization may violate laws, policies, or service terms.

## Notes

- The speed test depends on the availability of the `speedtest-cli` service and may take some time or fail because of network or server conditions.
- The diagnostic report is saved as `network_report.txt` in the current working directory.
- This project is intended for learning and basic diagnostics. It is not a replacement for professional network monitoring or security tools.

## Author

**Ali Zare**

GitHub: [@AliZare0101](https://github.com/AliZare0101)
