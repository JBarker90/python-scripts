#!/usr/bin/env python3
import argparse

def main():
    parser= argparse.ArgumentParser(description="This is a test script with a help page.")

    # Add a positional argument
    parser.add_argument("--user", type=str, help="The name of the target user.")

    # Add a secondary positional argument
    parser.add_argument("--dbname", type=str, help="This is the database name.")

    args = parser.parse_args()

    print(f"The user you specified is {args.user}.")
    print(f"The database you specified is {args.dbname}")

if __name__ == "__main__":
    main()
