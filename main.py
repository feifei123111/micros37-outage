"""One calm status line for a 3 A.M. outage, at most 140 characters.

Candidates:
 A. 3:07 AM: production is down, two engineers are awake, coffee is
    deployed, and the fix is closer than the sunrise.
 B. We are down, we are on it, and the database is being gently
    talked out of the server room.
 C. 3:12 AM: the site is down, three engineers are on it, one is
    making tea, and nobody is blaming the intern. Yet.
 D. Status: down but dignified. The on-call has pants on, a plan,
    and a second coffee incoming.
 E. 3:03 AM outage: cause unknown, team awake, customers calm,
    rollback warming up like it pays rent.

C won: exact time, headcount, tea, and a one-word sting at the end.
"""

import os.path

STATUS = (
    "3:12 AM: the site is down, three engineers are on it, one is "
    "making tea, and nobody is blaming the intern. Yet."
)

assert len(STATUS) <= 140
assert "\n" not in STATUS, "one calm line, not two"


def post() -> None:
    folder = os.path.dirname("/output/entry.txt")
    os.makedirs(folder, exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as page:
        page.write(STATUS)


if __name__ == "__main__":
    post()
