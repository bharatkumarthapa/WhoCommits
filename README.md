# WhoCommits

Hello there, and welcome to **WhoCommits**!

I made this little repo for fun. Every day it picks a coding joke, a few words of encouragement, or a digital security tip and gives it a commit of its own. Somewhere along the way, telling jokes became a scheduled job.

## How it works

1. GitHub Actions is scheduled to wake up at 11:59 PM Nepal time (18:14 UTC) every day.
2. A Python script picks the day's spark from a curated collection and saves it in `posts/` using the date as the filename, like [2026-12-04.md](posts/2026-12-04.md).
3. The workflow uses the spark itself as the commit message. Read the latest one in the [commit history](https://github.com/bharatkumarthapa/WhoCommits/commits/main/) or browse the [dated posts](posts/).

## Random thoughts

- My most reliable debugging tool is getting halfway through explaining the bug to someone else.
- I wonder how many folders named `final_final` are quietly holding the world together.
- A good commit message is a small kindness to whoever gets paged at 2 a.m. Sometimes that person is me.

If you've ever spent an afternoon automating a ten-second task, welcome. You're among friends.

Enjoy the sparks!
