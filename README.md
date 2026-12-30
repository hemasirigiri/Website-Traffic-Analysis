# Website-Traffic-Analysis
# Website Traffic Analysis

Analysis of GA4 traffic data by acquisition channel, 6 April to 3 May 2024.

![Dashboard](dashboard.png)

## Objective
Understand where visitors come from, how they engage and what to improve.

## Dataset
`data/traffic.csv`: 3,182 rows, one per channel and hour. Fields include users, sessions, engaged sessions, engagement time, events and engagement rate.

## Key metrics
| Metric | Value |
|---|---|
| Sessions | 162,895 |
| Engaged sessions | 90,132 |
| Engagement rate | 55.3% |
| Bounce rate (100% − engagement rate) | 44.7% |
| Engaged time per session | 58s |
| Events per session | 4.73 |

## Insights
- **Organic Social** is the largest source (37.2%), followed by Direct (22.8%), Organic Search (20.5%) and Referral (19.0%).
- **Referral** has the best engagement among major channels (66.6%, 94s per session).
- **Direct** has the highest bounce rate among major channels (53.7%).
- **Unassigned** traffic shows 0.7% engagement, a likely tracking issue.

## Recommendations
1. Grow referral partnerships.
2. Review Direct landing pages and add UTM tags to campaign links.
3. Improve Organic Social landing pages.
4. Fix channel tracking for Unassigned traffic.

## Tools
Python, pandas, Playwright, HTML, CSS and SVG.

## How to run
```bash
pip install pandas playwright
playwright install chromium
python dashboard.py    # creates dashboard.png
python analysis.py     # creates index.html
```



## Limitations
The data has no page, conversion, goal or pages-per-session fields, so conversion rates and page performance are not analyzed. No paid channel appears in the data.
