import json
from src.logger import log_event

ALLOWLIST = "config/allowlist.json"
BLOCKLIST = "config/blocklist.json"

def load_json(path):
    with open(path, "r") as f:
        return json.load(f)

def is_allowed(device):
    allowlist = load_json(ALLOWLIST)["approved_devices"]
    return device in allowlist

def is_blocked(device):
    blocklist = load_json(BLOCKLIST)["blocked_devices"]
    for d in blocklist:
        if d["vendor_id"] == device["vendor_id"]:
            return True
    return False
