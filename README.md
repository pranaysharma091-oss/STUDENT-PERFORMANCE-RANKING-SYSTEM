# Student Performance Ranking System

**Student Name:** Pranay Sharma\
**Project Name:** Student Performance Ranking System\
**Programming Language:** Python

## 1. Project Overview

The Student Performance Ranking System is a menu-driven Python
application for storing student details, calculating marks and grades,
searching student records, and generating rankings based on total marks.

The project demonstrates the use of lists (array-like data storage),
dictionaries, linear searching, and four sorting algorithms.

## 2. Objectives

-   Add and store student records.
-   Enter marks for five subjects.
-   Calculate total marks, percentage, and grade.
-   Display all stored student records.
-   Search for a student using their roll number.
-   Generate student rankings in descending order of total marks.
-   Display class statistics, including average percentage and topper.

## 3. Concepts and Algorithms Used

  -----------------------------------------------------------------------
  Concept / Algorithm                 How it is used
  ----------------------------------- -----------------------------------
  Python List                         Stores the collection of student
                                      records and subject marks.

  Dictionary                          Stores each student's roll number,
                                      name, marks, total, percentage, and
                                      grade as key-value pairs.

  Linear Search                       Checks student records one by one
                                      to find a roll number.

  Bubble Sort                         Compares adjacent student records
                                      and swaps them when needed.

  Selection Sort                      Selects the student with the
                                      highest remaining total marks for
                                      each position.

  Insertion Sort                      Inserts each student record into
                                      its correct position in the sorted
                                      portion.

  Quick Sort                          Uses a pivot and recursion to
                                      divide and sort the records.

  Functions                           Divides the program into smaller
                                      reusable tasks.

  Loops and Conditions                Control input, validation,
                                      searching, sorting, and the menu.
  -----------------------------------------------------------------------

## 4. Features

1.  **Add Student** --- accepts a roll number, name, and marks for five
    subjects.
2.  **Display All Students** --- displays the records currently stored.
3.  **Search Student** --- searches by roll number using Linear Search.
4.  **Sort Students and Generate Ranking** --- lets the user choose
    Bubble Sort, Selection Sort, Insertion Sort, or Quick Sort.
5.  **Class Result** --- displays the number of students, class average,
    topper, passed count, and failed count.
6.  **Exit** --- closes the menu loop.

## 5. Grade Calculation

The program calculates percentage as:

`Percentage = Total Marks / 5`

The grade rules in the current code are:

  Percentage       Grade
  ---------------- -------
  90 or above      A+
  80 to below 90   A
  70 to below 80   B
  60 to below 70   C
  50 to below 60   D
  Below 50         F

The class result counts a student as passed when their percentage is
**40 or above**. Therefore, in the current version, a student with a
percentage from 40 to below 50 is counted as passed in the class result
but receives grade F. This is the behavior of the supplied code.

## 6. Requirements

-   Python 3
-   No external Python packages are required.

## 7. How to Run

1.  Copy the project code into a file named `student_ranking.py`.
2.  Open a terminal or command prompt in the folder containing the file.
3.  Run:

``` bash
python student_ranking.py
```

On some systems, use:

``` bash
python3 student_ranking.py
```

## 8. Main Menu

When the program starts, it displays these options:

``` text
1. Add Student
2. Display All Students
3. Search Student
4. Sort Students and Generate Ranking
5. Class Result
6. Exit
```

Enter the number for the operation you want to perform.

## 9. Suggested Demonstration

For a project demonstration:

1.  Add a few students with different marks.
2.  Display all student records.
3.  Search for one student using their roll number.
4.  Select each sorting algorithm and show the ranking.
5.  Display the class result.
6.  Select Exit to close the program.

Example test data:

  Student   Roll Number   Subject Marks
  --------- ------------- --------------------
  Rahul     101           80, 85, 90, 75, 80
  Aman      102           70, 75, 80, 85, 90
  Priya     103           95, 92, 90, 88, 95

## 10. Important Notes and Current Limitations

-   The program accepts marks for exactly five subjects.
-   Each subject mark must be between 0 and 100.
-   A duplicate roll number is rejected.
-   Student records are stored in the `students` list while the program
    is running.
-   The current program does not save records to a file or database.
    Records are lost when the program closes.
-   Ranking is based on total marks, from highest to lowest.
-   If two students have equal total marks, the program does not apply a
    separate tie-breaking rule.
-   The class pass count uses a 40% threshold, while the grade F applies
    below 50%, as described in the grading section.

## 11. Conclusion

The Student Performance Ranking System demonstrates how Python lists,
dictionaries, functions, loops, conditions, searching, and sorting
algorithms can be combined to manage student performance records and
generate rankings.

------------------------------------------------------------------------

**Project By:** Pranay Sharma\
**Project:** Student Performance Ranking System\
**Language:** Python
