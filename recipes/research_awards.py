"""NIH and NSF research awards: the award, institute or division, organization, amount and dates.

    python recipes/research_awards.py
    python recipes/research_awards.py --list /data/research-funding/topic/clinical-research
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/research-funding', ['Award', 'Agency', 'Organization', 'State', 'Amount in window', 'Start', 'End'])
