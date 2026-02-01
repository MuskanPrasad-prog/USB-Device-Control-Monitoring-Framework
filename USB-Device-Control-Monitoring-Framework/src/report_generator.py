def generate_report():
    with open("logs/usb_activity.log", "r") as log:
        data = log.read()

    with open("reports/final_usb_report.txt", "w") as report:
        report.write("USB Device Control & Monitoring Report\n")
        report.write("=" * 50 + "\n")
        report.write(data)
