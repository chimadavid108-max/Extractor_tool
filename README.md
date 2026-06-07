# 🔍 Email & Phone Extractor

A CLI tool that scans any block of text and extracts
all email addresses and phone numbers automatically.
Results are deduplicated, normalized, and optionally
saved to JSON.

## Features
- Extracts emails — handles subdomains, plus addressing
- Extracts phones — handles 7 different formats
- Deduplicates and normalizes all results
- Saves results to JSON with timestamp

## Structure
```
extractor_tool/
├── main.py
├── config.py
├── exceptions.py
├── core/
│   ├── email_extractor.py
│   ├── phone_extractor.py
│   └── storage.py
└── ui/
    ├── display.py
    └── cli.py
```

## How to Run
python main.py

## What I Learned
- Regex patterns: character sets, quantifiers, groups
- Anchors and word boundaries
- re.finditer vs re.findall
- Named groups and flags
- Building a multi-file CLI tool with proper architecture
