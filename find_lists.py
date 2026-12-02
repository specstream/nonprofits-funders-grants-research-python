"""Find SpecStream lists by words, with their row counts and prices. Free, no key.

    python find_lists.py "health care nonprofits texas"
    python find_lists.py "new york" --family funders
"""

import argparse

from specstream_lists import find_lists

parser = argparse.ArgumentParser(description="Find SpecStream ready lists by words")
parser.add_argument("words", nargs="+")
parser.add_argument("--family", default="", help="one family only: nonprofits, funders, grants, research-awards")
args = parser.parse_args()
for found in find_lists(" ".join(args.words), family=args.family, limit=15):
    print(f"{found['rows']:>9,}  ${found['price_usd']:>9,.2f}  {found['page']}")
print("\nRead one with any recipe: --list <path>. Every path is also a page at https://specstream.ai<path>")
