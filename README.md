# GitHub Actions Schedule Automation

This project automatically fetches 5 latest articles from dev.to every day at 6 AM using GitHub Actions.

## Files
- `fetch_articles.py` - Worker file, fetches 5 articles and creates articles.md
- `.github/workflows/schedule.yml` - Manager file, runs fetch file on schedule
- `articles.md` - Automatically created file with latest articles

## How it works
Schedule runs Fetch file -> Fetch file creates articles.md -> Schedule saves articles.md to repo

## How to run
Go to Actions -> Scheduled Articles Update -> Run workflow
