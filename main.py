import platform
import shutil

def check_disk_space(free_gib, minimum_gib=10):
    if free_gib >= minimum_gib:
        return f"PASS: At least {minimum_gib} GiB of disk space is available."
    else:
        return f"WARNING: Less than {minimum_gib} GiB of disk space is available."

def main():
    print("PC Diagnostics")
    print("--------------")
    print(f"Operating system: {platform.system()}")
    print(f"OS release: {platform.release()}")
    print(f"Architecture: {platform.machine()}")
    print(f"Python version: {platform.python_version()}")

    disk = shutil.disk_usage(".")
    free_gib = disk.free / (1024 ** 3)
    
    print(f"Free disk space: {free_gib:.2f} GiB")
    
    result = check_disk_space(free_gib)
    print(result)

if __name__ == "__main__":
    main()

