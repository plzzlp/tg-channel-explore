import argparse
import json
import sys
from pathlib import Path
import requests
from bs4 import BeautifulSoup


def fetch_channel_posts(channel: str) -> list[dict]:
    username = channel.lstrip("@").strip()
    url = f"https://t.me/s/{username}"
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; tg-channel-exporter/1.0)"
    }

    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    wraps = soup.select("div.tgme_widget_message_wrap")

    if not wraps:
        raise ValueError(
            f"No public posts found for '{username}'. Ensure the channel is public."
        )

    posts = []
    for wrap in wraps:
        msg_div = wrap.select_one("div.tgme_widget_message")
        post_ref = msg_div.get("data-post", "") if msg_div else ""
        post_id = post_ref.split("/")[-1] if "/" in post_ref else None

        text_div = wrap.select_one("div.tgme_widget_message_text")
        text = text_div.get_text("\n", strip=True) if text_div else ""

        time_tag = wrap.select_one("a.tgme_widget_message_date time")
        published_at = time_tag.get("datetime") if time_tag else None

        views_span = wrap.select_one("span.tgme_widget_message_views")
        views = views_span.get_text(strip=True) if views_span else None

        if text or post_id:
            posts.append(
                {
                    "id": post_id,
                    "channel": username,
                    "published_at": published_at,
                    "views": views,
                    "text": text,
                }
            )

    return posts


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Export recent public Telegram channel posts to JSON."
    )
    parser.add_argument("channel", help="Public Telegram channel username (e.g. durov)")
    parser.add_argument(
        "-o",
        "--output",
        help="Output JSON file path (defaults to <channel>.json)",
    )
    args = parser.parse_args()

    try:
        posts = fetch_channel_posts(args.channel)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    username = args.channel.lstrip("@").strip()
    out_path = Path(args.output or f"{username}.json")
    out_path.write_text(json.dumps(posts, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Exported {len(posts)} posts to {out_path}")


if __name__ == "__main__":
    main()
