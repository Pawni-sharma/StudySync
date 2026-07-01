from datetime import datetime, timedelta

def generate_schedule(subjects, start_time):

    schedule = []

    current = datetime.strptime(start_time, "%I:%M %p")

    subjects = sorted(
        subjects,
        key=lambda x: (
            x["days_left"] if x["days_left"] != 0 else 999,
            -x["difficulty"]
        )
    )

    for subject in subjects:

        if subject["difficulty"] == 3:
            minutes = 120

        elif subject["difficulty"] == 2:
            minutes = 90

        else:
            minutes = 60

        end = current + timedelta(minutes=minutes)

        exam = (
            f"{subject['days_left']} day(s) left"
            if subject["days_left"] != 0
            else "No upcoming exam"
        )

        schedule.append(
            f"""
🕒 {current.strftime("%I:%M %p")} - {end.strftime("%I:%M %p")}
📚 Subject : {subject['name']}
🎯 Topic : {subject['hard_topic']}
📅 Exam : {exam}
"""
        )

        current = end + timedelta(minutes=10)

    return schedule