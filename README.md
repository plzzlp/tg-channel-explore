# tg-channel-exporter

A lightweight Python CLI utility for archiving and exporting public Telegram channel posts into clean, structured JSON files—without requiring Telegram API credentials or MTProto sessions.

## Features

- **Zero API Setup:** Parses public web previews (`t.me/s/<channel>`) directly.
- **Structured Output:** Extracts post ID, timestamp, view count, and clean UTF-8 text.
- **Dataset & LLM Ready:** Ideal for building local backups, news archives, and structured JSON datasets.

## Installation

```bash
git clone [https://github.com/plzzlp/tg-channel-exporter.git](https://github.com/plzzlp/tg-channel-exporter.git)
cd tg-channel-exporter
pip install -r requirements.txt
