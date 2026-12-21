# DexGuard

DexGuard is a privacy focused python tool that anybody can use to improve online security without needing to rely on complicated services or apis needed. 

## Features
### Password Audit
Analyze the basic strength of a password locally.

The module evaluates:

- Password length
- Uppercase and lowercase characters
- Numbers
- Symbols
- Estimated entropy
- Overall password strength

### EHA (Email Header Analyzer)
EHA inspects raw email headers for useful information. However, it does not verify SPF, DKIM, or DMARC during this analysis.

This module shows:
- Sender information
- Reply-To address
- Return-Path
- Message ID
- Message date
- SPF results
- DKIM results
- DMARC results
- Received header routing
- Sender and Reply-To domain inconsistencies


### URL Deobfuscator
Convert commonly defanged URLs into a readable format for analysis. It's intended for inspecting URLs without requiring the user to manually reconstruct them. It does not automatically open URLs to analyze.

For example:

```text
hxxps://example[.]com/login
```

can be converted to:

```text
https://example.com/login
```

### Network Interface Checker

Display basic information about the local computer's network configuration.

Information includes:

- Hostname
- Local IPv4 address

### Secure Passphrase Generator

Generate randomized passphrases using Python's cryptographically secure `secrets` module.

Example:

```text
river-falcon-lantern-velvet-harbor-planet
```

## Installation

DexGuard requires Python 3.

Clone or download the project and navigate to the DexGuard directory:

```bash
cd DexGuard
```

Run the application:

```bash
python main.py
```

On some Windows installations:

```bash
py main.py
```

## Project Structure

```text
DexGuard/
│
├── main.py
│
└── modules/
    ├── password_audit.py
    ├── email_header.py
    ├── url_deobfuscator.py
    ├── network_checker.py
    └── passphrase_generator.py
```

## Privacy

DexGuard processes information locally and does not transmit user input to external services. 

## Disclaimer

DexGuard is provided "AS IS," without warranties. I assume no liability for damages, losses, misuse, or legal consequences arising from the use or distribution of this project, to the extent permitted by law.

---

**DexGuard**  
*Guardian Tools for the Digital World*