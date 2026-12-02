"""US nonprofits on the IRS Exempt Organizations Business Master File, by state, with cause, 501(c) subsection, ruling year, revenue and assets.

    python recipes/nonprofits_by_state.py
    python recipes/nonprofits_by_state.py --list /data/nonprofits/category/health-care/texas
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/nonprofits/california', ['Name', 'City', 'State', 'Cause', 'Subsection', 'Ruling year', 'Revenue', 'Assets'])
