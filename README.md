# Simple Python TCP Port Scanner

A lightweight, multi-port TCP scanner written in pure Python using the native `socket` library. This tool helps identify open services on a target IP address by attempting a standard TCP 3-way handshake.

It is designed for network administrators, security enthusiasts, and developers looking for a straightforward, zero-dependency network scanning utility.

---

## ✨ Features

* **Zero Dependencies:** Built entirely with Python's standard library (`socket` and `sys`).
* **Optimized Performance:** Includes a `0.5` second timeout threshold to prevent hanging on filtered or blocked ports.
* **Safe Traversal:** Robust exception handling ensures the scanner continues running even if it encounters unexpected network drops or system errors.
* **Clean Formatting:** Displays live status feedback during execution and generates a structured summary report upon completion.

---

## 🛠️ How It Works

1. **The Core Scanner (`scan_port`):** Configures an IPv4 standard protocol (`socket.AF_INET`) combined with a connection-oriented TCP socket (`socket.SOCK_STREAM`).
2. **Handshake Attempt:** Sends a request to a designated port. If the connection succeeds, it flags the port as `OPEN`. If the connection times out or is explicitly refused, it flags it as `CLOSED`.
3. **Resource Management:** Ensures network handles and local memory addresses are cleanly released via a `finally` block after every attempt.

---

## 🚀 Getting Started

### Prerequisites
* **Python 3.x** must be installed on your machine.

### Installation
Clone this repository to your local machine:
```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd YOUR_REPO_NAME