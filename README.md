# File Integrity Monitor (FIM)

Simple Python-based File Integrity Monitor project.

## Features

- SHA-256 hashing
- Baseline creation
- Integrity verification
- Detects file modifications
- JSON baseline storage

---
# How It Works

1. Generate SHA-256 hash of a file
2. Store original hash inside `baseline.json`
3. Recalculate hash later
4. Compare hashes
5. Alert if file changed

---
# Real World Usage

File integrity monitoring is widely used in cybersecurity to detect unauthorized file modifications.

One common real-world example is verifying downloaded files from the internet.

When downloading software, ISO images, tools, or updates, vendors often provide SHA-256 hashes alongside the download. After downloading the file, users can calculate the local file hash and compare it with the official published hash.

Integrity verification is an important defensive security practice used in:
- software distribution
- malware analysis
- incident response
- forensic investigations
- backup verification
- operating system package management