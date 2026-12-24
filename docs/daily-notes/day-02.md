# DAY 02 — Linux Logs and Log Formats

## 1. Where are Linux logs stored?

Many Linux systems store logs inside:

`/var/log/`

Examples:
- `/var/log/auth.log` — authentication-related logs on many Ubuntu systems.
- `/var/log/syslog` — general system logs.
- `/var/log/kern.log` — kernel-related logs.
- `/var/log/dpkg.log` — package management logs.

Note: Log locations vary by Linux distribution and configuration. Some systems primarily use systemd journal.

## 2. What is SSH?

SSH stands for Secure Shell. It allows secure remote access to another computer.

SSH authentication logs can help identify suspicious login attempts.

## 3. Understanding a raw log

Example:

`Nov 23 10:31:15 ubuntu sshd: Failed password for admin from 192.168.1.20`

Breakdown:
- Timestamp: Nov 23 10:31:15
- Hostname: ubuntu
- Service: sshd
- Event: Failed password
- Username: admin
- IP address: 192.168.1.20

## 4. Log formats

**Unstructured logs:** Plain-text entries that require parsing to extract fields.

**Structured logs:** Logs organized into fields, often using JSON.

Example JSON:

```json
{
    "event": "login_failed",
    "username": "admin",
    "ip_address": "192.168.1.20"
}
```

## 5. Log normalization

Normalization means converting different log formats into one common structure.

Why?
- Easier processing
- Consistent data
- Simpler detection rules
- Easier integration of multiple log sources

## 6. Important takeaway

Different sources can produce different log formats, but SENTINEL should convert them into a common format before detection.

## 7. Revision questions

1. Where are many Linux log files stored?
2. What is SSH?
3. What is the difference between structured and unstructured logs?
4. What is log normalization?
5. Why do we need normalization?