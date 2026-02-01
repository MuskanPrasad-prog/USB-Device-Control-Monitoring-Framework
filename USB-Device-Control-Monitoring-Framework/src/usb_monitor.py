import wmi
from src.logger import log_event
from src.device_auth import is_allowed, is_blocked
from src.usb_blocker import block_device

c = wmi.WMI()

def extract_vid_pid(device_id):
    vid = None
    pid = None

    if "VID_" in device_id:
        vid = device_id.split("VID_")[1][:4]

    if "PID_" in device_id:
        pid = device_id.split("PID_")[1][:4]

    return vid, pid


def monitor_usb():
    log_event("USB Monitoring Started")

    for usb in c.Win32_USBHub():
        vid, pid = extract_vid_pid(usb.DeviceID)

        # Skip system/root USB devices
        if not vid or not pid:
            continue

        device = {
            "vendor_id": vid,
            "product_id": pid,
            "serial": usb.PNPDeviceID
        }

        if is_blocked(device):
            log_event(f"Blocked USB detected: {device}")
            block_device()

        elif is_allowed(device):
            log_event(f"Authorized USB connected: {device}")

        else:
            log_event(f"Unauthorized USB detected: {device}")
            block_device()
