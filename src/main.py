import argparse
p=argparse.ArgumentParser(description="Starter utility")
p.add_argument("--check",action="store_true")
a=p.parse_args()
print("Starter check passed; implement project-specific logic next." if a.check else "Run with --help")
