"""One-shot Figshare metadata screen, suitable for a local run or CI. No login."""
import json
from get_sources import articles, LOCAL
from screen import process

if __name__=="__main__":
    articles(100)
    folder=LOCAL/'direct'
    process(['figshare-100'],folder)
    summary=json.loads((folder/'summary.json').read_bytes())
    print(json.dumps(summary,indent=2))
    print('Historical count 7,876. Delta in unique provider IDs:',summary['unique_item_ids']-7876)
    print('Results refer to the API snapshot. Verify identity with the original web search separately.')
