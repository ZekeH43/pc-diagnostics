import argparse
import json
import platform
import shutil
from datetime import datetime, timezone


def check_disk_space(free_gib, minimum_gib=10):
    if free_gib >= minimum_gib:
        return f"PASS: At least {minimum_gib} GiB of disk space is available."
    else:
        return f"WARNING: Less than {minimum_gib} GiB of disk space is available."


def main():
    parser = argparse.ArgumentParser(
        description="Display basic PC diagnostics."
    )

    parser.add_argument(
        "--minimum-gib",
        type=int,
        default=10,
        help="Minimum free disk space in GiB (default: 10)"
    )

    parser.add_argument(
        "--output",
        help="Save a JSON report to the specified file"
    )

    args = parser.parse_args()

    if args.minimum_gib < 0:
        parser.error("--minimum-gib must be zero or greater")

    print("PC Diagnostics")
    print("--------------")
    print(f"Operating system: {platform.system()}")
    print(f"OS release: {platform.release()}")
    print(f"Architecture: {platform.machine()}")
    print(f"Python version: {platform.python_version()}")

    disk = shutil.disk_usage(".")
    free_gib = disk.free / (1024 ** 3)

    print(f"Free disk space: {free_gib:.2f} GiB")

    result = check_disk_space(free_gib, args.minimum_gib)
    print(result)

    if args.output:
        report = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "operating_system": platform.system(),
            "os_release": platform.release(),
            "architecture": platform.machine(),
            "python_version": platform.python_version(),
            "free_disk_gib": free_gib,
            "minimum_disk_gib": args.minimum_gib,
            "disk_check": result
        }

        try:
            with open(args.output, "x", encoding="utf-8") as report_file:
                json.dump(report, report_file, indent=4)
        except OSError as error:
            parser.error(f"Could not save report: {error}")

        print(f"Report saved to: {args.output}")


if __name__ == "__main__":
    main()