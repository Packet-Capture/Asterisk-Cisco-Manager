# Flask Asterisk Cisco Manager

A Python Flask application to manage Cisco IP Phones via TFTP and integrate with an Asterisk server.

## Features
- **Flask Web Interface**: Dashboard, Firmware Management, Phone Configuration.
- **TFTP Server**: Built-in TFTP server to provision Cisco phones.
- **Asterisk Integration**: Control Asterisk (reload, status) via AMI.
- **Config Generation**: Generates `SEP<MAC>.cnf.xml` files.

## Installation

1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python app.py
   ```

## Configuration
- Place firmware binaries (e.g., `*.bin`, `*.loads`) in the `output/` directory.
- Access the dashboard at `http://localhost:5000`.

## Notes
- Ensure Port 69 (TFTP) is available and the application has permission to bind to it (Administrator/Root required).
