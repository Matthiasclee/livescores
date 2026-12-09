#!/usr/bin/env python3
import json
import sys
import requests

def main():
    try:
        with open("secrets.json", "r") as f:
            secrets = json.load(f)
        token = secrets["discord_secret"]
    except (FileNotFoundError, KeyError, json.JSONDecodeError) as e:
        print(f"Error loading token from secrets.json: {e}", file=sys.stderr)
        sys.exit(1)

    channel_id = input("Channel ID: ").strip()
    if not channel_id:
        print("Channel ID is required.", file=sys.stderr)
        sys.exit(1)

    message = input("Message: ").strip()
    if not message:
        print("Message cannot be empty.", file=sys.stderr)
        sys.exit(1)

    url = f"https://discord.com/api/v10/channels/{channel_id}/messages"
    headers = {
        "Authorization": f"Bot {token}",
        "Content-Type": "application/json",
        "User-Agent": "DiscordBot (script, 1.0)"
    }
    payload = {"content": message}

    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=15)
        if resp.status_code in (200, 201):
            print("Message sent successfully.")
        else:
            print(f"Failed ({resp.status_code}): {resp.text}", file=sys.stderr)
            sys.exit(1)
    except requests.RequestException as e:
        print(f"Request error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
