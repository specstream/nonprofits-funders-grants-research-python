"""US private foundations and their grants, from each foundation's latest Form 990-PF: assets, grants paid, typical grant and causes funded.

    python recipes/foundations.py
    python recipes/foundations.py --list /data/funders/state/new-york/grants-over-100-thousand
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/funders', ['Foundation', 'City', 'State', 'Assets', 'Grants paid in latest year', 'Typical grant', 'Causes funded', 'Tax year'])
