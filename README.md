# ffdata: automatic Forex Factory calendar and gold news

This repository downloads the Forex Factory calendar (this week and next week) and gold headlines every 10 minutes
with GitHub Actions and saves them as `ff.json` and `news.json`. Your bot reads those files.

## Setup (about 5 minutes, free)

1. Create a GitHub account, then a new PUBLIC repository named `ffdata`.
2. In the repository tap **Add file > Upload files** and upload `fetch.py` and `README.md` from this folder. Commit.
3. Tap **Add file > Create new file**. Type this exact name (the slashes create the folders):
   `.github/workflows/update-data.yml`
   Paste everything from `workflow-ff.yml` into it and commit.
4. Open the **Actions** tab. If it asks, tap "I understand my workflows, enable them".
   Select **update-data**, tap **Run workflow**, and wait about a minute for a green tick.
5. Check that `ff.json` and `news.json` now exist in the repository.
   If the run fails when saving, go to Settings > Actions > General > Workflow permissions and choose "Read and write permissions", then run it again.
6. Your calendar link is:
   `https://raw.githubusercontent.com/YOURNAME/ffdata/main/ff.json`
   In the bot open the menu > News, paste the link and tap "Save and load".
   The bot finds `news.json` in the same folder by itself.

## Notes
- GitHub may run the schedule a few minutes late. The files only change when the data changes.
- If a download fails, the old file stays, so the bot never gets an empty file.
- To change the update speed, edit the `cron` line (the lowest GitHub allows is every 5 minutes).
