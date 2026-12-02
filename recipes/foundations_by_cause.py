"""US private foundations that fund one cause, with assets, grants paid and typical grant.

    python recipes/foundations_by_cause.py
    python recipes/foundations_by_cause.py --list /data/funders/cause/human-services
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/funders/cause/education', ['Foundation', 'City', 'State', 'Assets', 'Grants paid in latest year', 'Typical grant', 'Causes funded'])
