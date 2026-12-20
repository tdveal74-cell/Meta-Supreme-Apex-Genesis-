"""Private, disposable instructor session. No customer data."""

from datetime import date

from services.company import recurring as coach


def main():
    print(coach.BRAND, "| Instructor preview", coach.NOTICE, sep="\n")
    print("Instructor advice only. No live system steps. Enrollment closed.")
    attempts = {}
    held = 0
    try:
        while True:
            for n, d in enumerate(coach.DRILLS, 1):
                print(n, d.topic)
            q = input("Choose a number or describe a fictional topic. Enter to finish: ").strip()
            if not q:
                break
            index = (
                int(q) - 1
                if q in tuple(map(str, range(1, len(coach.DRILLS) + 1)))
                else coach.route(q)
            )
            if index is None:
                held += 1
                print("Tee review needed. No answer sent. Choose a listed drill.")
                continue
            d = coach.DRILLS[index]
            print("Calendar lesson", d.lesson, "| Fictional exercise |", d.record)
            for variant, value in zip("AB", d.values, strict=True):
                print(variant, d.field, value, "| 1", d.actions[0], "| 2", d.actions[1])
                action = input("Your decision (1 or 2): ").strip()
                while action not in ("1", "2"):
                    action = input("Use 1 or 2: ").strip()
                attempts[len(attempts)] = coach.Attempt(date.today(), index, variant, action)
                print(coach.grade(index, variant, action)[1])
            print("Say your brief aloud. What changed, what remains unknown, and who acts next?")
            print(
                "Practice next:",
                coach.weekly(attempts, date.today())["next_topic"] or "choose another topic",
            )
    except (EOFError, KeyboardInterrupt):
        print()
    print("Session only", coach.weekly(attempts, date.today()), "Unmatched topics", held)


if __name__ == "__main__":
    main()
