# US nonprofits, foundation funders, federal grants and NIH and NSF research awards in Python

Python recipes for four grant and nonprofit datasets kept by [SpecStream](https://specstream.ai/data/funders?src=gh-nonprofits-grants), the live web data engine: every US nonprofit on the IRS Exempt Organizations Business Master File, private foundations and their grants from each one's latest Form 990-PF, open federal grant opportunities on Grants.gov, and NIH and NSF research awards. Each row carries the official source link. Standard library only, no key for the free sample.

| Dataset | Rows on December 2, 2026 | Page |
|---|---|---|
| Nonprofits in California, from the IRS master file read December 2, 2026 | 204,755 | [/data/nonprofits/california](https://specstream.ai/data/nonprofits/california) |
| Nonprofits in Texas | 156,333 | [/data/nonprofits/texas](https://specstream.ai/data/nonprofits/texas) |
| Health care nonprofits in Texas | 3,323 | [/data/nonprofits/category/health-care/texas](https://specstream.ai/data/nonprofits/category/health-care/texas) |
| Private foundations and their grants, latest Form 990-PF filed 2024 to 2026 | 129,222 | [/data/funders](https://specstream.ai/data/funders) |
| Private foundations funding education | 28,919 | [/data/funders/cause/education](https://specstream.ai/data/funders/cause/education) |
| Foundations that paid $100,000 or more in grants and fund New York nonprofits | 16,190 | [/data/funders/state/new-york/grants-over-100-thousand](https://specstream.ai/data/funders/state/new-york/grants-over-100-thousand) |
| Open and forecast federal grant opportunities on Grants.gov | 1,097 | [/data/grants](https://specstream.ai/data/grants) |
| NIH and NSF research awards, NIH fiscal years 2021 to 2025 and NSF 2022 to 2026 | 176,803 | [/data/research-funding](https://specstream.ai/data/research-funding) |
| NIH and NSF awards on clinical research | 44,143 | [/data/research-funding/topic/clinical-research](https://specstream.ai/data/research-funding/topic/clinical-research) |

Each recipe prints its list's live count first, so you see today's number.

## Run

```bash
git clone https://github.com/specstream/nonprofits-funders-grants-research-python
cd nonprofits-funders-grants-research-python

python recipes/nonprofits_by_state.py        # no key, no install
python recipes/foundations.py
python recipes/foundations_by_cause.py
python recipes/open_grants.py
python recipes/research_awards.py
```

```
Private foundations funding education: 28,919 rows, each foundation's latest Form 990-PF return, filed with the IRS from 2024 to 2026
https://specstream.ai/data/funders/cause/education

Foundation                                City                State  Assets    Grants paid in latest year  Typical grant  Causes funded
Zimmerman Foundation Inc                  Orlando             FL     9195172   388350                      10000          Education; Arts, culture and humanities;
Richard E Bennett Foundation              Jacksonville Beach  FL     1204090   48602                       2900           Education
```

Without a key, each prints the 10 newest rows. Narrow any dataset by state, cause, size or topic:

```bash
python find_lists.py "new york" --family funders
#    26,143  $   341.43  /data/funders/state/new-york
#    16,190  $   241.90  /data/funders/state/new-york/grants-over-100-thousand
#     6,290  $   142.90  /data/funders/state/new-york/assets-over-10-million
python find_lists.py "health care nonprofits texas"
#     3,323  $   113.23  /data/nonprofits/category/health-care/texas
python find_lists.py "clinical research" --family research-awards
#    44,143  $   521.43  /data/research-funding/topic/clinical-research

python recipes/foundations.py --list /data/funders/state/new-york/grants-over-100-thousand
python recipes/nonprofits_by_state.py --list /data/nonprofits/category/health-care/texas
python recipes/research_awards.py --list /data/research-funding/topic/clinical-research
```

With a key, pull the rows and write a CSV:

```bash
export SPECSTREAM_API_KEY=your_key
python recipes/open_grants.py --rows --since 2026-11-01 --max-cents 0          # prices them, charges nothing
python recipes/open_grants.py --rows --since 2026-11-01 --max-cents 500 --csv grants.csv
```

## Who uses which list

* **Grant writers and development teams:** `foundations_by_cause.py` for the funders of your cause in your state, with assets, what each paid last year and its typical grant, then `open_grants.py` for federal deadlines.
* **Vendors that sell to nonprofits** (fundraising software, audit, insurance, payroll): `nonprofits_by_state.py` by state and category, with revenue, assets and ruling year.
* **Research offices and lab suppliers:** `research_awards.py` by topic, with the organization, the institute and the amount in the window. Research award lists have no date column, so they come whole as CSV or Excel from their page, and `--rows` is for the dated lists: nonprofits, foundations and grants.

## A weekly feed

```bash
# cron: every Monday at 8
0 8 * * 1  cd /path/to/nonprofits-funders-grants-research-python && SPECSTREAM_API_KEY=... python recipes/open_grants.py --rows --new-only --max-cents 300 --csv new-grants.csv
0 8 * * 1  cd /path/to/nonprofits-funders-grants-research-python && SPECSTREAM_API_KEY=... python recipes/nonprofits_by_state.py --list /data/nonprofits/texas --rows --new-only --max-cents 500 --csv new-nonprofits.csv
```

Each run takes only the rows your key has not had, so each new grant opportunity and each newly ruled nonprofit arrives once.

## The rows, in code

```python
from specstream_lists import describe, sample, find_lists, rows, write_csv

describe("/data/funders")                                # rows, columns, period, last update
sample("/data/grants")                                   # the 10 newest rows, free
find_lists("california", family="nonprofits")            # sub-lists by state, city and category
rows("/data/nonprofits/texas", max_cents=0)             # prices the rows waiting, charges nothing
rows("/data/grants", max_cents=300, new_only=True)       # only the rows your key has not had
```

`specstream_lists.py` is one file, standard library only, Python 3.9+. `rows` reads `SPECSTREAM_API_KEY` (Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace)) and never spends more than `max_cents`. A row costs 5¢ the first time your account takes it, and a row it had comes again free. The same file also has `web_search()` and `extract()` for the live web, for example to read a foundation's own guidelines page.

## Prices

| | Price |
|---|---|
| Free sample and list search | free, no key |
| Rows by API | 5¢ a row the first time, free after |
| A whole list as CSV or Excel, from its page | 5¢ a row for the first 2,000 rows and 1¢ after, $15 at least |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month across every list and $49 of API credit |
| Free credit on sign-up | $2, which is 2,000 fast searches, no card |
| Fast web search / Extract API | $1 per 1,000 searches / $0.80 per 1,000 pages |

## Links

* Foundation funders: [specstream.ai/data/funders](https://specstream.ai/data/funders)
* Federal grants: [specstream.ai/data/grants](https://specstream.ai/data/grants)
* Research awards: [specstream.ai/data/research-funding](https://specstream.ai/data/research-funding)
* Nonprofits: [specstream.ai/data/nonprofits](https://specstream.ai/data/nonprofits)
* For nonprofits: [specstream.ai/for/nonprofits](https://specstream.ai/for/nonprofits)
* For grants and tenders: [specstream.ai/for/grants-and-tenders](https://specstream.ai/for/grants-and-tenders)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## Related data and plans

* Open samples with DOIs: [UK new companies 2026](https://zenodo.org/records/24810777), [industrial manufacturers in 45 countries](https://zenodo.org/records/24808956) and [chain store locations across 11 countries](https://zenodo.org/records/24814024)
* API reference, quickstarts and the MCP server: [specstream.ai/docs](https://specstream.ai/docs)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT. The data keeps the terms of its official source.
