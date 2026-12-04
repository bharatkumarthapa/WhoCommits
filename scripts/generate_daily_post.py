from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
POSTS_PATH = ROOT / "posts"

POSTS = [
    ("Engineering", "Me: I'll just make one small change.  |  The test suite: Allow me to introduce myself."),
    ("Motivation", "Every production-ready system was once a tiny commit that someone dared to ship."),
    ("Engineering", "There are two hard things in computer science: naming things, cache invalidation, and off-by-one errors."),
    ("Security", "Strong passwords are good. A password manager means you don't have to be the one remembering them."),
    ("Engineering", "Today's workout: lifting legacy code without waking up the bugs."),
    ("Motivation", "A bug found by a test is a bug that didn't surprise a user."),
    ("Engineering", "It worked on my machine. So I brought my machine to the stand-up."),
    ("Security", "MFA: because one lock is good, and a second independent check is better."),
    ("Engineering", "The best documentation is the kind you can find before asking the person who wrote the code."),
    ("Motivation", "Small, reviewed changes make a big project feel possible."),
    ("Engineering", "Commit message of the day: 'fix typo' — in the function that deleted the database."),
    ("Security", "Least privilege: give every account only the access it needs, not the access it might someday want."),
    ("Engineering", "A code review is a chance to share context, not a spelling bee for semicolons."),
    ("Motivation", "You don't need to know everything. You need to stay curious and keep learning."),
    ("Engineering", "Refactoring: changing the engine while the software is still flying."),
    ("Security", "Backups are like seatbelts: best set up before you need them."),
    ("Engineering", "When in doubt, add a test. When still in doubt, add a comment explaining the weird part."),
    ("Motivation", "One thoughtful improvement today is better than waiting for the perfect rewrite."),
    ("Engineering", "The real final boss was a missing environment variable."),
    ("Security", "Patch early, patch regularly, and make updates part of the routine."),
    ("Engineering", "A good abstraction saves future time. A premature one schedules future meetings."),
    ("Motivation", "Every expert has a search history full of questions they once thought were obvious."),
    ("Engineering", "The fastest code is the code you don't have to debug twice."),
    ("Security", "Pause before you click. A moment of verification can prevent a day of cleanup."),
    ("Engineering", "Merge conflicts: your code and your teammate's code having a very detailed conversation."),
    ("Motivation", "Progress is often just a clear TODO list and the courage to start at the top."),
    ("Engineering", "If the deployment is boring, the automation is doing its job."),
    ("Security", "Secrets belong in a secrets manager, not in source control or screenshots."),
    ("Engineering", "Naming things is hard because names are tiny user interfaces for future readers."),
    ("Motivation", "The next line of code doesn't need to be brilliant. It needs to move you forward."),
    ("Security", "Security is a team habit: thoughtful defaults, timely updates, and reporting issues early."),
]


def main():
    today = datetime.now(timezone.utc).date()
    day_number = today.toordinal()
    category, message = POSTS[day_number % len(POSTS)]
    post_content = (
        f"# Daily Tech Spark — {today.isoformat()}\n\n"
        f"**{category}**\n\n"
        f"> {message}\n"
    )

    POSTS_PATH.mkdir(exist_ok=True)
    (POSTS_PATH / f"{today.isoformat()}.md").write_text(
        post_content, encoding="utf-8"
    )
    return message


if __name__ == "__main__":
    print(main())
