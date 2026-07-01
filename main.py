from scheduler import generate_schedule
from quotes import get_quote
from topics import choose_topic
from notes import get_notes
from quiz import start_quiz


def get_input(prompt, default=""):
    try:
        value = input(prompt)
    except EOFError:
        value = ""

    if value == "":
        return default

    return value


def get_valid_int(prompt, min_value=None, max_value=None, default=None):
    while True:
        try:
            raw_value = get_input(prompt, default="")
            if raw_value == "" and default is not None:
                return default

            value = int(raw_value)
        except ValueError:
            print("❌ Please enter a valid number.")
            continue

        if min_value is not None and value < min_value:
            print(f"❌ Please enter a number greater than or equal to {min_value}.")
            continue

        if max_value is not None and value > max_value:
            print(f"❌ Please enter a number less than or equal to {max_value}.")
            continue

        return value


print("=" * 60)
print("           📚 Welcome to StudySync 📚")
print("      Plan Smarter • Study Better • Score Higher")
print("=" * 60)

name = get_input("\n👋 Enter your Name: ", default="Student")

print(f"\nWelcome {name}! Let's plan your study today. 🚀")

start = get_input("\n⏰ Study Start Time (Example: 4:00 PM): ", default="4:00 PM")
end = get_input("⏰ Study End Time (Example: 9:00 PM): ", default="9:00 PM")

n = get_valid_int("\n📚 How many subjects do you want to study today? ", min_value=1, default=1)

subjects = []

exam_days = get_valid_int("\n📅 Days left for your nearest exam (0 if no exam): ", min_value=0, default=0)

for i in range(n):

    print("\n" + "=" * 50)
    print(f"📖 Subject {i+1}")
    print("=" * 50)

    subject = get_input("Subject Name: ", default="Python")

    topic = choose_topic(subject)

    print("\nDifficulty Level")
    print("1. 😊 Easy")
    print("2. 😐 Medium")
    print("3. 😵 Hard")
    difficulty = get_valid_int("Choose (1-3): ", min_value=1, max_value=3, default=1)

    subjects.append({
        "name": subject,
        "days_left": exam_days,
        "difficulty": difficulty,
        "hard_topic": topic
    })

print("\n⏳ Creating your personalized study schedule...\n")

schedule = generate_schedule(subjects,start)

print("=" * 60)
print(f"📅 {name}'s Study Schedule")
print("=" * 60)

for item in schedule:
    print(item)

print("\n" + "=" * 60)
print("🎯 TODAY'S MISSION")
print("=" * 60)
for sub in subjects:

    print("\n" + "=" * 60)
    print(f"📘 Subject : {sub['name']}")
    print(f"🎯 Topic : {sub['hard_topic']}")
    print("=" * 60)

    if sub["difficulty"] == 1:

        print("🌟 Great! This topic is easy for you.")
        print("Keep revising regularly and stay consistent. 💯")

    elif sub["difficulty"] == 2:

        print("📚 This topic needs a little more practice.")
        print("Revise it carefully and solve some questions.")

    else:

        print("🔥 This is a difficult topic.")
        print("Don't worry! We'll master it together. 💪")

    # ---------- NOTES ----------

    note_choice = get_input("\n📖 Do you want Notes? (yes/no): ", default="no").lower()

    if note_choice == "yes":
        get_notes(sub["hard_topic"])

    # ---------- QUIZ ----------

    quiz_choice = get_input("\n📝 Do you want to attempt Quiz? (yes/no): ", default="no").lower()

    if quiz_choice == "yes":
        start_quiz(sub["hard_topic"])

print("\n" + "=" * 60)
print("💭 Daily Motivation")
print("=" * 60)

print(get_quote(subjects))

print("\n" + "=" * 60)
print("🎯 Daily Goal")
print("=" * 60)

print("✔ Complete today's timetable")
print("✔ Revise all selected topics")
print("✔ Practice at least 10 questions")
print("✔ Stay consistent")

print("\n" + "=" * 60)
completed = 0

for sub in subjects:
    ans = get_input(f"\n✅ Did you finish studying {sub['name']}? (yes/no): ", default="yes").lower()

    if ans == "yes":
        completed += 1

progress = (completed / len(subjects)) * 100

print(f"\n📊 Study Progress: {progress:.0f}%")
status = get_input("✅ Did you complete today's target?\n(yes / partially / no): ", default="yes").lower()

print()

if status == "yes":

    print("🏆 Amazing!")
    print("You completed today's goal.")
    print("Keep this consistency and success will follow! 🚀")

elif status == "partially":

    print("👏 Good effort!")
    print("You made progress today.")
    print("Tomorrow you'll do even better. 🌱")
else:

    print("💪 It's okay!")
    print("Tomorrow is a new opportunity.")
    print("Start fresh and keep believing in yourself. ❤️")

# -------- Save Study Report --------

with open("study_report.txt", "w") as file:

    file.write("========== STUDY REPORT ==========\n\n")
    file.write(f"Student Name : {name}\n")
    file.write(f"Study Progress : {progress:.0f}%\n")
    file.write(f"Daily Target Status : {status}\n\n")

    file.write("Subjects Studied:\n")
    file.write("-" * 30 + "\n")

    for sub in subjects:
        file.write(f"Subject : {sub['name']}\n")
        file.write(f"Topic : {sub['hard_topic']}\n")

        if sub["difficulty"] == 1:
            level = "Easy"
        elif sub["difficulty"] == 2:
            level = "Medium"
        else:
            level = "Hard"

        file.write(f"Difficulty : {level}\n")
        file.write("\n")

print("\n📄 Study report saved as 'study_report.txt'")

print("\n" + "=" * 60)
print("❤️ Thank you for using StudySync.")
print(f"Have a wonderful day, {name}! 🌸")
print("=" * 60)

    

