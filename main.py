import platform
import shutil
import argparse


def check_disk_space(free_gib, minimum_gib=10):
    if free_gib >= minimum_gib:
        return f"PASS: At least {minimum_gib} GiB of disk space is available."
    else:
        return f"WARNING: Less than {minimum_gib} GiB of disk space is available."



def main():
    parser = argparse.ArgumentParser(description="Display basic PC diagnostics.")
    parser.add_argument(
        "--minimum-gib",
        type=int,
        default=10,
        help="Minimum free disk space in GiB (default: 10)"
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

if __name__ == "__main__":
    main()

