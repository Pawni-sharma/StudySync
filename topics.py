# StudySync - Topics Database
# ============================

topics = {

    # ---------------- PYTHON ----------------

    "python": [
        "Variables",
        "Data Types",
        "Operators",
        "If Else",
        "Loops",
        "Functions",
        "Lists",
        "Tuples",
        "Dictionary",
        "OOP"
    ],

    # ---------------- C ----------------

    "c": [
        "Variables",
        "Data Types",
        "Operators",
        "If Else",
        "Loops",
        "Functions",
        "Arrays",
        "Pointers",
        "Strings",
        "Structures"
    ],

    # ---------------- JAVA ----------------

    "java": [
        "Variables",
        "Data Types",
        "Methods",
        "Loops",
        "Arrays",
        "OOP",
        "Inheritance",
        "Polymorphism",
        "Exception Handling",
        "Collections"
    ],

    # ---------------- DSA ----------------

    "dsa": [
        "Arrays",
        "Linked List",
        "Stack",
        "Queue",
        "Recursion",
        "Searching",
        "Sorting",
        "Trees",
        "Graphs",
        "Hashing"
    ],
        # ---------------- DBMS ----------------

     "dbms": [
        "Introduction",
        "ER Model",
        "SQL",
        "Normalization",
        "Transactions",
        "Keys",
        "Joins",
        "Views",
        "Indexes",
        "Constraints"
     ],

    # ---------------- OPERATING SYSTEM ----------------

    "operating system": [
        "Introduction",
        "Process",
        "Threads",
        "CPU Scheduling",
        "Deadlock",
        "Memory Management",
        "Paging",
        "Segmentation",
        "Virtual Memory",
        "File System"
    ],

    # ---------------- COMPUTER NETWORKS ----------------

    "computer networks": [
        "OSI Model",
        "TCP/IP",
        "IP Address",
        "Routing",
        "Switch",
        "DNS",
        "HTTP",
        "HTTPS",
        "Network Topology",
        "Protocols"
    ],

    # ---------------- ARTIFICIAL INTELLIGENCE ----------------

    "artificial intelligence": [
        "Introduction",
        "Search Algorithms",
        "Knowledge Representation",
        "Expert Systems",
        "Neural Networks",
        "Natural Language Processing",
        "Computer Vision",
        "Robotics",
        "Applications",
        "Advantages"
    ],

    # ---------------- MACHINE LEARNING ----------------

    "machine learning": [
        "Introduction",
        "Supervised Learning",
        "Unsupervised Learning",
        "Regression",
        "Classification",
        "Clustering",
        "Decision Trees",
        "Random Forest",
        "Neural Networks",
        "Model Evaluation"
    ]
}
def choose_topic(subject):

    subject = subject.strip().lower()

    if subject not in topics:

        print("\n❌ Subject not found.")
        print("Currently available subjects are:\n")

        for sub in topics:
            print("•", sub.title())

        return input("\nEnter Topic Manually: ")

    print("\n📚 Available Topics")
    print("-" * 40)
    print("Notes & Quiz are available for selected topics.\n")

    for i, topic in enumerate(topics[subject], start=1):
        print(f"{i}. {topic}")

    while True:

        try:

            choice = int(input("\nChoose Topic Number: "))

            if 1 <= choice <= len(topics[subject]):
                return topics[subject][choice - 1]

            print("❌ Invalid choice! Try again.")

        except ValueError:
            print("❌ Please enter a valid number.")
            