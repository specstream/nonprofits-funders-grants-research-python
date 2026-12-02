"""Open and forecast federal grant opportunities on Grants.gov, with agency, deadline, award ceiling and who may apply.

    python recipes/open_grants.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/grants', ['Title', 'Agency', 'Posted', 'Closes', 'Award ceiling', 'Total funding', 'Funding instruments'])
