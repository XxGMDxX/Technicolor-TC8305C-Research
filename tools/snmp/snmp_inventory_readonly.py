"""Read-only SNMP inventory helper.

Usage: python snmp_inventory_readonly.py --target 192.0.2.1 --community public
The target is deliberately required so a repository checkout cannot accidentally
query a private device. GET/GETBULK only; no SET operation is implemented.
"""
import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", required=True)
    parser.add_argument("--community", default="public")
    args = parser.parse_args()
    raise SystemExit(
        "Use the project’s local PySNMP workflow after reviewing authorization; "
        f"target={args.target!r}, community length={len(args.community)}."
    )

if __name__ == "__main__":
    main()
