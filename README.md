# WhoCommits 🌙

**Who commits code while I'm asleep in Nepal?**

A Python script. I gave it the night shift.

Every night, GitHub Actions picks a coding joke, a little encouragement, or a security tip. The whole post fits in a commit message, so you can read this project with `git log --oneline`.

[Read the latest commits](https://github.com/bharatkumarthapa/WhoCommits/commits/main/) · [Browse the archive](posts/) · [Check the night shift](https://github.com/bharatkumarthapa/WhoCommits/actions/workflows/daily-post.yml)

## Three nights in December

> The real final boss was a missing environment variable.

[December 7](posts/2026-12-07.md) · Engineering

> Backups are like seatbelts: best set up before you need them.

[December 4](posts/2026-12-04.md) · Security

> Progress on a first code review can be as small as crossing one bad guess off the list.

[December 30](posts/2026-12-30.md) · Motivation

## Behind the commits

The goal is one post a day between **11 PM and 4 AM in Nepal**. GitHub can start scheduled jobs late. You can see the exact triggers in the [workflow](.github/workflows/daily-post.yml).

The [Python script](scripts/generate_daily_post.py) uses the Nepal date to pick one of 3,127 messages and save it as `posts/YYYY-MM-DD.md`. If today's file already exists, the script leaves it alone. That gives the night shift a chance to try again without posting twice.

## Try it locally

With Python 3 installed, run these from the repository root.

```sh
python -m unittest discover -s tests
python scripts/generate_daily_post.py
```

The second command writes today's post locally. You decide whether to commit it.

---

Built for fun in Nepal 🇳🇵. If you catch me committing at 2 AM, I have an alibi.
