# Linux Journal Analysis Toolkit

![Project illustration](assets/project-illustration.jpg)

## Problem and solution
Parses journalctl JSON-lines exports, groups entries by systemd unit and counts error-priority events.

## Quick start
Python 3.11+; standard library only.

```bash
python journal_analysis.py
python -m unittest discover -s tests
```

## Limitations
On Linux, export authorized logs with journalctl -o json. Live Bash health checks and cron automation are not included.

All bundled examples are synthetic.
