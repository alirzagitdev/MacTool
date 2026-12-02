# 🛠️ MacTool

> A simple, powerful, and modular Python CLI tool for MAC address management and analysis.

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/version-0.2.0-green.svg)]()

## 📖 About The Project

**MacTool** is a lightweight command-line interface (CLI) designed to help network enthusiasts and developers interact with MAC addresses effortlessly. Whether you need to view your system's interfaces or find out which vendor a specific MAC address belongs to, MacTool has you covered.

### ✨ Features
- [x] **View System MACs:** Display MAC addresses of all network interfaces (Ethernet, Wi-Fi, Loopback) with a clean layout.
- [x] **MAC Analyzer (OUI Lookup):** Input any MAC address and instantly discover the hardware manufacturer/vendor.
- [x] **Smart Normalization:** Automatically formats MAC addresses (handles `-`, `.`, `:`, or no separator).
- [ ] **Change MAC Address (Spoofing):** *Coming in v0.3*
- [ ] **Local Network ARP Scan:** *Coming soon*

## 🚀 Getting Started

Follow these steps to get a local copy up and running.

### Prerequisites
You need Python 3.8 or higher installed on your system.

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/alirzagitdev/MacTool.git
   cd MacTool
