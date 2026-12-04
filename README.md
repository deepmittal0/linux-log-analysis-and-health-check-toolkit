# Linux Log Analysis and Health-Check Toolkit

**Portfolio project #35**  
**Target roles:** Cloud & Technical Support  
**Suggested stack:** Bash, Python, cron

## Status
The runnable example below demonstrates one part of the proposed stack using Python and SQLite.

## Data and security
Use synthetic or authorized data only. Keep API keys in environment variables and do not commit credentials or personal/confidential data.

## Worked example

Aggregate example service errors by unit. Run the example from the repository root using Python 3. It uses the standard library and opens an in-memory database.

```sh
python example/run.py
```

### Expected output

```text
unit | errors | entries
api | 1 | 2
worker | 1 | 1
```

Change the synthetic observations in [fixture.sql](example/fixture.sql), then rerun to see how the result changes. The calculation and ordering are in [report.sql](example/report.sql).

[Watch the illustrated example (MP4)](example/walkthrough.mp4)

## Analyze a Linux journal export

Run `journalctl -o json --no-pager > journal.jsonl` on the source machine. Run `python src/main.py journal.jsonl` to count entries and errors by systemd unit. Priorities 0 through 3 count as errors. The utility reads the export one record at a time and reports malformed input with the line number. Run `python src/main.py --check` for the built-in severity check.
