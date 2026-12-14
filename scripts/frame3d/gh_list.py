"""Print name, type and size of each entry in a saved GitHub API 'contents' JSON listing.

Usage: python gh_list.py LISTING.json
"""
import json
import sys

with open(sys.argv[1], encoding="utf-8") as f:
    data = json.load(f)
if isinstance(data, dict):
    data = [data]
for item in data:
    print(f"{item.get('type','?'):5} {item.get('size',0):>12,}  {item.get('name')}  {item.get('download_url') or ''}")
