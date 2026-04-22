#!/usr/bin/env python3
"""Export a Yahoo Mail account to a zip of .eml files via IMAP.

Usage:
    python3 export_yahoo_email.py --email you@yahoo.com --output mail.zip

Authentication:
    Yahoo requires an *app password* for IMAP access (not your normal login
    password). Generate one at:
        https://login.yahoo.com/account/security
        -> "Generate app password"

    The script will prompt for it interactively, or you can set the
    YAHOO_APP_PASSWORD environment variable.

What it does:
    - Connects to imap.mail.yahoo.com over TLS (read-only).
    - Walks every folder (Inbox, Sent, Archive, custom folders, etc.).
    - Writes each message as folder/<uid>.eml into a single zip archive.
    - Streams directly into the zip so memory stays bounded on large mailboxes.
"""

from __future__ import annotations

import argparse
import getpass
import imaplib
import os
import re
import sys
import zipfile
from contextlib import closing

IMAP_HOST = "imap.mail.yahoo.com"
IMAP_PORT = 993

# IMAP responses can be larger than the default 10_000-byte line limit when a
# folder holds many messages; bump the ceiling so UID FETCH doesn't blow up.
imaplib._MAXLINE = 10_000_000


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Export Yahoo Mail to a zip of .eml files.")
    p.add_argument("--email", required=True, help="Your Yahoo email address.")
    p.add_argument("--output", default="yahoo_mail_export.zip", help="Path to output zip file.")
    p.add_argument(
        "--folder",
        action="append",
        help="Restrict to a specific folder (may be repeated). Default: all folders.",
    )
    return p.parse_args()


def decode_mailbox_name(raw: bytes) -> str:
    """Decode an IMAP LIST response line into a usable mailbox name."""
    # Typical line: b'(\\HasNoChildren) "/" "INBOX"'
    # The mailbox is the last quoted token, or the last whitespace token.
    text = raw.decode("utf-8", errors="replace")
    match = re.match(r'\(.*?\) ".*?" (?:"(?P<q>.*)"|(?P<u>\S+))$', text)
    if not match:
        return text.strip()
    return match.group("q") if match.group("q") is not None else match.group("u")


def list_folders(conn: imaplib.IMAP4_SSL) -> list[str]:
    status, data = conn.list()
    if status != "OK":
        raise RuntimeError(f"LIST failed: {status} {data!r}")
    return [decode_mailbox_name(line) for line in data if line]


def safe_path_component(name: str) -> str:
    # Replace anything that would confuse a zip reader or filesystem.
    cleaned = re.sub(r"[^A-Za-z0-9._/-]+", "_", name)
    return cleaned.strip("_/") or "folder"


def fetch_folder(conn: imaplib.IMAP4_SSL, folder: str, zf: zipfile.ZipFile) -> int:
    # Quote the mailbox name; Yahoo uses names with spaces (e.g. "Bulk Mail").
    quoted = '"' + folder.replace("\\", "\\\\").replace('"', '\\"') + '"'
    status, _ = conn.select(quoted, readonly=True)
    if status != "OK":
        print(f"  ! skipping {folder!r}: SELECT failed", file=sys.stderr)
        return 0

    status, data = conn.uid("SEARCH", None, "ALL")
    if status != "OK" or not data or not data[0]:
        return 0

    uids = data[0].split()
    safe_folder = safe_path_component(folder)
    written = 0

    for uid in uids:
        status, msg_data = conn.uid("FETCH", uid, "(RFC822)")
        if status != "OK" or not msg_data or not isinstance(msg_data[0], tuple):
            print(f"  ! skipping uid {uid!r} in {folder!r}", file=sys.stderr)
            continue
        raw = msg_data[0][1]
        arcname = f"{safe_folder}/{uid.decode('ascii')}.eml"
        zf.writestr(arcname, raw)
        written += 1
        if written % 100 == 0:
            print(f"    ...{written} messages from {folder}")

    return written


def main() -> int:
    args = parse_args()
    password = os.environ.get("YAHOO_APP_PASSWORD") or getpass.getpass(
        "Yahoo app password (input hidden): "
    )
    if not password:
        print("No password provided.", file=sys.stderr)
        return 2

    out_path = os.path.abspath(args.output)
    if os.path.exists(out_path):
        print(f"Refusing to overwrite existing file: {out_path}", file=sys.stderr)
        return 2

    print(f"Connecting to {IMAP_HOST}:{IMAP_PORT} as {args.email}...")
    with closing(imaplib.IMAP4_SSL(IMAP_HOST, IMAP_PORT)) as conn:
        try:
            conn.login(args.email, password)
        except imaplib.IMAP4.error as e:
            print(f"Login failed: {e}", file=sys.stderr)
            print(
                "Reminder: Yahoo requires an *app password* for IMAP "
                "(login.yahoo.com/account/security -> Generate app password).",
                file=sys.stderr,
            )
            return 1

        folders = args.folder or list_folders(conn)
        print(f"Exporting {len(folders)} folder(s) -> {out_path}")

        total = 0
        with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for folder in folders:
                print(f"  - {folder}")
                count = fetch_folder(conn, folder, zf)
                total += count
                print(f"    {count} messages")

        try:
            conn.logout()
        except Exception:
            pass

    print(f"Done. Wrote {total} messages to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
