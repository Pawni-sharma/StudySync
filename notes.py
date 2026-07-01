# ============================
# StudySync - Notes Database
# ============================

notes = {

    # ---------- PYTHON ----------

    "variables":
"""VARIABLES

• Variables are used to store data.
• A variable is created when a value is assigned.
• No need to declare data type.
Example:
x = 10
name = "Rahul"
""",

    "data types":
"""DATA TYPES

Common Data Types:
• int
• float
• str
• bool
• list
• tuple
• dictionary

Example:
age = 20
pi = 3.14
""",

    "operators":
"""OPERATORS

Arithmetic:
+ - * / // % **

Comparison:
== != > < >= <=

Logical:
and
or
not
""",

    "if else":
"""IF ELSE

Used for decision making.

Example:

if marks >= 40:
    print("Pass")
else:
    print("Fail")
""",

    "loops":
"""LOOPS

Used to repeat a task.

Types:
• for loop
• while loop

Example:

for i in range(5):
    print(i)
""",

    "functions":
"""FUNCTIONS

Functions help reuse code.

Example:

def add(a, b):
    return a + b

print(add(2,3))
""",

    "lists":
"""LISTS

Ordered and mutable collection.

Example:

fruits = ["Apple","Mango","Banana"]

Methods:
append()
remove()
sort()
""",

    "tuples":
"""TUPLES

Ordered but immutable.

Example:

numbers = (1,2,3,4)

Tuple values cannot be changed.
""",

    "dictionary":
"""DICTIONARY

Stores data as key-value pairs.

Example:

student = {
"name":"Aman",
"Age":20
}

Access:
student["name"]
""",

    "oop":
"""OBJECT ORIENTED PROGRAMMING

Main Concepts:

• Class
• Object
• Inheritance
• Polymorphism
• Encapsulation
• Abstraction
"""
}


def get_notes(topic):

    topic = topic.strip().lower()

    return notes.get(
        topic,
        "📘 Sorry! Notes are not available for this topic yet."
    )
# ---------- C PROGRAMMING ----------

notes.update({

    "variables in c":
"""VARIABLES IN C

• Variables store data.
• Declaration is required before use.

Example:

int age = 20;
float marks = 89.5;
char grade = 'A';
""",

    "data types in c":
"""DATA TYPES IN C

Common Data Types:

• int
• float
• char
• double

Example:

int a = 10;
char ch = 'A';
""",

    "operators in c":
"""OPERATORS IN C

Arithmetic:
+ - * / %

Comparison:
== != > < >= <=

Logical:
&& || !
""",

    "if else in c":
"""IF ELSE IN C

Used for decision making.

Example:

if(age >= 18)
    printf("Eligible");
else
    printf("Not Eligible");
""",

    "loops in c":
"""LOOPS IN C

Types:

• for
• while
• do-while

Example:

for(int i=1;i<=5;i++)
{
    printf("%d", i);
}
""",

    "functions in c":
"""FUNCTIONS IN C

Functions help divide code into smaller parts.

Example:

int add(int a,int b)
{
    return a+b;
}
""",

    "arrays":
"""ARRAYS

Array stores multiple values of same type.

Example:

int arr[5]={1,2,3,4,5};
""",

    "pointers":
"""POINTERS

Pointer stores address of a variable.

Example:

int a=10;
int *p=&a;

*p gives value.
""",

    "strings":
"""STRINGS

String is an array of characters.

Example:

char name[]="StudySync";

Useful Functions:

strlen()
strcpy()
strcmp()
""",

    "structures":
"""STRUCTURES

Structure stores different data types together.

Example:

struct Student
{
    char name[20];
    int age;
};
"""
})
# ---------- JAVA ----------

notes.update({

    "variables in java":
"""VARIABLES IN JAVA

• Variables store data.
• Java is a strongly typed language.

Example:

int age = 20;
String name = "Rahul";
""",

    "data types in java":
"""DATA TYPES IN JAVA

Primitive Data Types:

• int
• float
• double
• char
• boolean

Non-Primitive:

• String
• Array
• Class
""",

    "methods":
"""METHODS

Methods are blocks of code that perform a specific task.

Example:

public static void greet()
{
    System.out.println("Hello");
}
""",

    "loops in java":
"""LOOPS IN JAVA

Types:

• for
• while
• do-while

Example:

for(int i=1;i<=5;i++)
{
    System.out.println(i);
}
""",

    "arrays in java":
"""ARRAYS IN JAVA

Array stores multiple values of same data type.

Example:

int[] arr = {1,2,3,4,5};
""",

    "oop in java":
"""OBJECT ORIENTED PROGRAMMING

Main Concepts:

• Class
• Object
• Inheritance
• Polymorphism
• Encapsulation
• Abstraction
""",

    "inheritance":
"""INHERITANCE

Inheritance allows one class to acquire properties of another class.

Types:

• Single
• Multilevel
• Hierarchical

Keyword:

extends
""",

    "polymorphism":
"""POLYMORPHISM

One interface, multiple forms.

Types:

• Method Overloading
• Method Overriding
""",

    "exception handling":
"""EXCEPTION HANDLING

Used to handle runtime errors.

Keywords:

try
catch
finally
throw
throws
""",

    "collections":
"""COLLECTIONS

Java Collection Framework includes:

• ArrayList
• LinkedList
• HashSet
• HashMap
• Queue
"""
})
# ---------- DSA ----------

notes.update({

    "arrays":
"""ARRAYS

• Array stores elements of the same data type.
• Elements are stored in contiguous memory locations.
• Index starts from 0.

Example:
[10, 20, 30, 40]

Time Complexity:
Access : O(1)
Search : O(n)
""",

    "linked list":
"""LINKED LIST

• Collection of nodes.
• Each node contains data and next pointer.
• Dynamic in size.

Types:
• Singly Linked List
• Doubly Linked List
• Circular Linked List
""",

    "stack":
"""STACK

• Follows LIFO (Last In First Out).

Operations:
• Push
• Pop
• Peek

Applications:
• Function Calls
• Undo Operation
""",

    "queue":
"""QUEUE

• Follows FIFO (First In First Out).

Operations:
• Enqueue
• Dequeue
• Front

Applications:
• Printer Queue
• CPU Scheduling
""",

    "recursion":
"""RECURSION

• Function calls itself.
• Must have a Base Case.

Example:
Factorial
Fibonacci
Tree Traversal
""",

    "searching":
"""SEARCHING

Types:

• Linear Search
• Binary Search

Linear Search:
Time Complexity: O(n)

Binary Search:
Time Complexity: O(log n)
(Requires sorted array)
""",

    "sorting":
"""SORTING

Popular Algorithms:

• Bubble Sort
• Selection Sort
• Insertion Sort
• Merge Sort
• Quick Sort

Purpose:
Arrange data in ascending or descending order.
""",

    "trees":
"""TREES

• Hierarchical data structure.

Common Terms:
• Root
• Parent
• Child
• Leaf

Types:
• Binary Tree
• BST
• AVL Tree
""",

    "graphs":
"""GRAPHS

• Collection of Vertices and Edges.

Traversal:
• BFS
• DFS

Applications:
• Google Maps
• Social Networks
""",

    "hashing":
"""HASHING

• Stores data using Key-Value pairs.
• Very fast searching.

Common Data Structures:
• Hash Table
• Hash Map
• Dictionary

Average Search Time:
O(1)
"""
})
# ---------- DBMS ----------

notes.update({

    "introduction":
"""DBMS INTRODUCTION

• DBMS stands for Database Management System.
• It is used to store, manage and retrieve data efficiently.

Examples:
• MySQL
• Oracle
• SQL Server
""",

    "er model":
"""ER MODEL

ER Model represents the database structure.

Components:
• Entity
• Attribute
• Relationship

Used before creating a database.
""",

    "sql":
"""SQL

SQL = Structured Query Language

Common Commands:

SELECT
INSERT
UPDATE
DELETE
CREATE
DROP

Example:

SELECT * FROM Student;
""",

    "normalization":
"""NORMALIZATION

Normalization removes redundancy.

Normal Forms:

• 1NF
• 2NF
• 3NF
• BCNF

Benefits:
• Better data organization
• Less duplication
""",

    "transactions":
"""TRANSACTIONS

Transaction Properties (ACID):

• Atomicity
• Consistency
• Isolation
• Durability
""",

    "keys":
"""KEYS

Types:

• Primary Key
• Foreign Key
• Candidate Key
• Composite Key

Keys uniquely identify records.
""",

    "joins":
"""JOINS

Types:

• INNER JOIN
• LEFT JOIN
• RIGHT JOIN
• FULL JOIN

Joins combine data from multiple tables.
""",

    "views":
"""VIEWS

• A View is a virtual table.
• It stores a SQL query, not actual data.

Benefits:
• Security
• Simplicity
""",

    "indexes":
"""INDEXES

Indexes improve searching speed.

Advantages:
• Faster SELECT queries

Disadvantage:
• Extra storage required.
""",

    "constraints":
"""CONSTRAINTS

Common Constraints:

• PRIMARY KEY
• FOREIGN KEY
• UNIQUE
• NOT NULL
• CHECK
"""
})


# ---------- OPERATING SYSTEM ----------

notes.update({

    "process":
"""PROCESS

A process is a program in execution.

States:

• New
• Ready
• Running
• Waiting
• Terminated
""",

    "threads":
"""THREADS

Thread is the smallest execution unit.

Advantages:

• Faster execution
• Better CPU utilization
""",

    "cpu scheduling":
"""CPU SCHEDULING

Algorithms:

• FCFS
• SJF
• Priority
• Round Robin

Goal:
Efficient CPU utilization.
""",

    "deadlock":
"""DEADLOCK

Deadlock occurs when processes wait for each other forever.

Necessary Conditions:

• Mutual Exclusion
• Hold and Wait
• No Preemption
• Circular Wait
""",

    "memory management":
"""MEMORY MANAGEMENT

Memory is allocated and deallocated efficiently.

Techniques:

• Paging
• Segmentation
• Virtual Memory
""",

    "paging":
"""PAGING

Memory is divided into fixed-size pages.

Advantages:

• Eliminates external fragmentation.
""",

    "segmentation":
"""SEGMENTATION

Memory is divided into logical segments.

Examples:

• Code
• Data
• Stack
""",

    "virtual memory":
"""VIRTUAL MEMORY

Allows execution of programs larger than RAM.

Benefits:

• Better multitasking
• Efficient memory usage
""",

    "file system":
"""FILE SYSTEM

Used to organize files.

Examples:

• FAT32
• NTFS
• EXT4
"""
})


# ---------- COMPUTER NETWORKS ----------

notes.update({

    "osi model":
"""OSI MODEL

7 Layers:

1. Physical
2. Data Link
3. Network
4. Transport
5. Session
6. Presentation
7. Application
""",

    "tcp/ip":
"""TCP/IP

Main Layers:

• Network Access
• Internet
• Transport
• Application
""",

    "ip address":
"""IP ADDRESS

Types:

• IPv4
• IPv6

Used to identify devices on a network.
""",

    "routing":
"""ROUTING

Routing transfers data between networks.

Devices:

• Router
""",

    "switch":
"""SWITCH

A switch connects devices in a LAN.

Works at Data Link Layer.
""",

    "dns":
"""DNS

DNS converts:

Domain Name
↓

IP Address

Example:

google.com → IP Address
""",

    "http":
"""HTTP

HyperText Transfer Protocol

Used for communication between browser and server.

Port: 80
""",

    "https":
"""HTTPS

Secure version of HTTP.

Uses SSL/TLS encryption.

Port: 443
""",

    "network topology":
"""NETWORK TOPOLOGY

Types:

• Bus
• Star
• Ring
• Mesh
• Tree
""",

    "protocols":
"""PROTOCOLS

Common Protocols:

• HTTP
• HTTPS
• FTP
• SMTP
• TCP
• UDP
"""
})
# ---------- ARTIFICIAL INTELLIGENCE ----------

notes.update({

    "search algorithms":
"""SEARCH ALGORITHMS

Search algorithms are used to find solutions to problems.

Common Algorithms:

• Breadth First Search (BFS)
• Depth First Search (DFS)
• A* Algorithm

Applications:
• Robotics
• Path Finding
""",

    "knowledge representation":
"""KNOWLEDGE REPRESENTATION

Knowledge Representation stores information in a form
that AI systems can understand.

Methods:

• Semantic Network
• Frames
• Logic
• Rules
""",

    "expert systems":
"""EXPERT SYSTEMS

Expert Systems imitate human experts.

Components:

• Knowledge Base
• Inference Engine

Applications:

• Medical Diagnosis
• Banking
""",

    "neural networks":
"""NEURAL NETWORKS

Inspired by the human brain.

Components:

• Input Layer
• Hidden Layer
• Output Layer

Applications:

• Image Recognition
• Speech Recognition
""",

    "natural language processing":
"""NATURAL LANGUAGE PROCESSING

NLP helps computers understand human language.

Applications:

• Chatbots
• Google Translate
• Voice Assistants
""",

    "computer vision":
"""COMPUTER VISION

Allows computers to understand images and videos.

Applications:

• Face Detection
• Self Driving Cars
• Medical Imaging
""",

    "robotics":
"""ROBOTICS

Combination of AI and Engineering.

Applications:

• Industrial Robots
• Medical Robots
• Space Exploration
""",

    "applications":
"""APPLICATIONS OF AI

• Healthcare
• Banking
• Education
• Gaming
• Agriculture
• Cyber Security
""",

    "advantages":
"""ADVANTAGES OF AI

• Automation
• Faster Decision Making
• Higher Accuracy
• Reduced Human Error
"""
})


# ---------- MACHINE LEARNING ----------

notes.update({

    "supervised learning":
"""SUPERVISED LEARNING

Uses labeled data.

Examples:

• Linear Regression
• Decision Tree
• Random Forest
""",

    "unsupervised learning":
"""UNSUPERVISED LEARNING

Uses unlabeled data.

Algorithms:

• K-Means
• Hierarchical Clustering
""",

    "regression":
"""REGRESSION

Used to predict continuous values.

Example:

House Price Prediction
Temperature Prediction
""",

    "classification":
"""CLASSIFICATION

Used to predict categories.

Examples:

• Spam Detection
• Disease Prediction
• Sentiment Analysis
""",

    "clustering":
"""CLUSTERING

Groups similar data together.

Popular Algorithm:

• K-Means Clustering
""",

    "decision trees":
"""DECISION TREES

Tree-based supervised learning algorithm.

Advantages:

• Easy to understand
• Good accuracy
""",

    "random forest":
"""RANDOM FOREST

Collection of multiple Decision Trees.

Advantages:

• Higher Accuracy
• Reduces Overfitting
""",

    "model evaluation":
"""MODEL EVALUATION

Common Metrics:

• Accuracy
• Precision
• Recall
• F1 Score

Used to evaluate ML models.
"""
})