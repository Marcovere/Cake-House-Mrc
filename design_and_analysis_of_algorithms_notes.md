# Module: DESIGN AND ANALYSIS OF ALGORITHMS (553/23/M09)

## Learning Outcome 01: APPLY OBJECT ORIENTED DESIGN CONCEPTS

This LO introduces the fundamental concepts of algorithms, data structures, and the Object-Oriented Programming (OOP) paradigm, which is a powerful way to structure programs.

---

### 1.1 Propose appropriate programming paradigm

A **programming paradigm** is a style or "way" of thinking about and structuring computer programs.

*   **Imperative Programming:** The dominant paradigm. It focuses on describing *how* a program operates, in terms of a sequence of commands that change the program's state.
    *   **Procedural Programming** is a type of imperative programming where the program is built from one or more procedures (also called subroutines or functions). **C** is a classic example.
*   **Object-Oriented Programming (OOP):** An extension of procedural programming that organizes code into "objects." This is the most popular paradigm for large, complex applications. **Java, C++, Python, and C#** are all OOP languages.
*   **Functional Programming:** A paradigm that treats computation as the evaluation of mathematical functions and avoids changing-state and mutable data. **Haskell and Lisp** are examples.

---

### 1.2 Use OOP concepts

OOP is based on several key concepts that help to make code more reusable, flexible, and easy to maintain.

*   **Class:** A blueprint or template for creating objects. It defines a set of attributes (data) and methods (functions) that the objects of that class will have.
    *   **Example:** A `Car` class could have attributes like `color` and `maxSpeed`, and methods like `startEngine()` and `accelerate()`.
*   **Object:** A specific instance of a class.
    *   **Example:** `myCar = new Car()` creates an object (an instance) of the `Car` class. `myCar.color` might be "blue."
*   **Encapsulation:** The bundling of data (attributes) and the methods that operate on that data into a single unit (the object). It also involves restricting direct access to some of an object's components, which is a key part of data hiding.
*   **Inheritance:** A mechanism that allows a new class (the "child" or "subclass") to inherit attributes and methods from an existing class (the "parent" or "superclass"). This promotes code reuse.
    *   **Example:** A `RaceCar` class could inherit from the `Car` class. It would automatically have all the attributes and methods of a `Car`, plus some new ones like `activateNitro()`.
*   **Polymorphism:** (from Greek, meaning "many forms") The ability of a variable, function, or object to take on multiple forms. A common example is method overriding, where a child class provides its own implementation of a method that it inherited from a parent class.
*   **Data Abstraction:** Hiding the complex implementation details from the user and showing only the essential features.
    *   **Example:** When you press the accelerator in a car, you don't need to know how the engine works; you just know that the car goes faster. The complexity is abstracted away.

---

### 1.3 Classify algorithms

An **algorithm** is a well-defined, step-by-step procedure for solving a computational problem.

**Common Algorithm Design Paradigms:**

*   **Brute Force:** A straightforward approach that exhaustively tries all possible solutions to find the correct one. Simple to implement, but often very slow.
*   **Greedy:** At each step, the algorithm makes the choice that looks best at the moment, without considering the overall problem. It makes a "locally optimal" choice in the hope that this will lead to a "globally optimal" solution.
    *   **Example:** Dijkstra's algorithm for finding the shortest path in a graph.
*   **Recursive:** An algorithm that solves a problem by calling itself with smaller and smaller subproblems until it reaches a base case that can be solved directly.
    *   **Example:** Calculating a factorial (`n! = n * (n-1)!`).
*   **Divide and Conquer:**
    1.  **Divide:** Break the problem into smaller, independent subproblems of the same type.
    2.  **Conquer:** Solve the subproblems recursively.
    3.  **Combine:** Combine the solutions to the subproblems to solve the original problem.
    *   **Example:** Merge Sort.

---

### 1.4 Classify data structures

A **data structure** is a specialized format for organizing, processing, retrieving, and storing data.

*   **Linear Data Structures:** Elements are arranged in a sequence.
    *   **Array:** A collection of items stored at contiguous memory locations.
    *   **Linked List:** A sequence of nodes, where each node contains data and a pointer to the next node.
    *   **Stack:** A LIFO (Last-In, First-Out) structure.
    *   **Queue:** A FIFO (First-In, First-Out) structure.
*   **Non-Linear Data Structures:** Elements are not arranged sequentially.
    *   **Tree:** A hierarchical structure with a root node and child nodes.
    *   **Graph:** A set of nodes (vertices) connected by edges.

---
---

## Learning Outcome 02: SOLVE PROGRAMMING PROBLEMS USING RECURSION

**Recursion** is a problem-solving technique in which a function calls itself. A recursive function must have two parts:
1.  **Base Case:** A condition that stops the recursion.
2.  **Recursive Step:** The part of the function that calls itself, usually with a modified input that brings it closer to the base case.

**Example: Factorial**
```cpp
int factorial(int n) {
    // Base Case: 0! is 1
    if (n == 0) {
        return 1;
    }
    // Recursive Step: n! = n * (n-1)!
    else {
        return n * factorial(n - 1);
    }
}
```

---
---

## Learning Outcome 03: ANALYSE ALGORITHMS

**Algorithm Analysis** is the process of determining the computational complexity of algorithms – that is, the amount of time and space they consume.

---

### 3.1 & 3.2 Use Big O analysis and calculate complexity

**Big O Notation** is the standard way to describe the efficiency of an algorithm in the **worst-case scenario**. It describes the limiting behavior of a function when the argument tends towards infinity. In simple terms, it tells us how the runtime of an algorithm scales as the input size (`n`) gets very large.

**Diagram: Common Big O Complexities**
```
      | O(n!) - Factorial (e.g., traveling salesman) - Extremely Slow
      | O(2^n) - Exponential
Runtime | O(n^2) - Quadratic (e.g., bubble sort)
      | O(n log n) - Linearithmic (e.g., merge sort)
      | O(n) - Linear (e.g., linear search)
      | O(log n) - Logarithmic (e.g., binary search)
      | O(1) - Constant
      +-------------------------------------------------->
                         Input Size (n)
```

*   **O(1) - Constant Time:** The algorithm takes the same amount of time regardless of the input size. (e.g., accessing an array element by its index).
*   **O(n) - Linear Time:** The runtime is directly proportional to the input size. (e.g., finding an item in an unsorted list).
*   **O(log n) - Logarithmic Time:** The runtime grows very slowly as the input size increases. These algorithms are very efficient. (e.g., binary search).
*   **O(n log n) - Linearithmic Time:** A very common complexity for efficient sorting algorithms.
*   **O(n^2) - Quadratic Time:** The runtime is proportional to the square of the input size. These algorithms become slow very quickly. (e.g., simple sorting algorithms like bubble sort).

---
---

## Learning Outcome 04: IMPLEMENT ALGORITHMS FOR SORTING AND SEARCHING

---

### 4.1 Develop searching algorithms

*   **Linear Search:**
    *   **How it works:** Start from the first element and check each element one by one until the target is found or the end of the list is reached.
    *   **Complexity:** **O(n)**.
    *   **Requirement:** Works on any list, sorted or unsorted.
*   **Binary Search:**
    *   **How it works:** Compare the target value to the middle element of the list. If they are not equal, the half in which the target cannot lie is eliminated and the search continues on the remaining half, again taking the middle element to compare to the target value, and repeating this until the target value is found.
    *   **Complexity:** **O(log n)**.
    *   **Requirement:** The list must be sorted.

---

### 4.2 Develop sorting algorithms

*   **Bubble Sort, Selection Sort, Insertion Sort:**
    *   **How they work:** These are simple, intuitive sorting algorithms. They generally work by iterating through the list and repeatedly comparing and swapping adjacent elements.
    *   **Complexity:** **O(n^2)** on average and in the worst case. They are not efficient for large datasets.
*   **Merge Sort:**
    *   **How it works:** A "Divide and Conquer" algorithm. It recursively divides the list into two halves until it has a series of single-element lists. It then repeatedly merges these sublists back together in sorted order.
    *   **Complexity:** **O(n log n)** in all cases. It is very efficient and stable.
*   **Heap Sort:**
    *   **How it works:** Uses a data structure called a binary heap. It first builds a max-heap from the input data. Then, the largest item is at the root of the heap. It is swapped with the last item of the heap and the heap size is reduced by one. Finally, the heap is repaired. This is repeated until the heap is empty.
    *   **Complexity:** **O(n log n)**.

---
---

## Learning Outcome 05: IMPLEMENT STACK AND QUEUE DATA STRUCTURES

---

### 5.1 Write algorithms to implement stacks

A **stack** is a LIFO (Last-In, First-Out) data structure. Think of a stack of plates.
*   **Operations:**
    *   `push(item)`: Adds an item to the top of the stack.
    *   `pop()`: Removes and returns the item from the top of the stack.
    *   `peek()`: Returns the top item without removing it.
*   **Applications:** Function calls (the "call stack"), undo/redo features, parsing expressions.

---

### 5.2 Write algorithms to implement queues

A **queue** is a FIFO (First-In, First-Out) data structure. Think of a queue of people waiting for a bus.
*   **Operations:**
    *   `enqueue(item)`: Adds an item to the end (rear) of the queue.
    *   `dequeue()`: Removes and returns the item from the front of the queue.
*   **Applications:** Print job scheduling, task scheduling in an OS, breadth-first search in graphs.

---
---

## Learning Outcome 06: IMPLEMENT LINKED LIST DATA STRUCTURES

A **linked list** is a linear data structure consisting of a sequence of **nodes**. Each node contains data and a reference (a "pointer") to the next node in the sequence.
*   **Singly Linked List:** Each node points only to the next node.
*   **Doubly Linked List:** Each node points to both the next and the previous node.
*   **Circular Linked List:** The last node points back to the first node.
*   **Advantages over Arrays:** Dynamic size, easy insertion/deletion in the middle of the list.
*   **Disadvantages:** No random access (you must traverse the list from the beginning to get to an element), requires more memory for pointers.

---
---

## Learning Outcome 07: APPLY TREE DATA STRUCTURE IN PROBLEM SOLVING

A **tree** is a widely used non-linear data structure that simulates a hierarchical tree structure, with a root value and subtrees of children with a parent node.
*   **Binary Tree:** A tree in which each node has at most two children, referred to as the left child and the right child.
*   **Binary Search Tree (BST):** A special type of binary tree that has the following properties for every node:
    1.  The value of the left child is less than the value of the parent node.
    2.  The value of the right child is greater than the value of the parent node.
    3.  Both the left and right subtrees are also binary search trees.
    *   This property makes searching for an element very efficient (**O(log n)** on average).

---
---

## Learning Outcome 08: APPLY GRAPH DATA STRUCTURE IN PROBLEM SOLVING

A **graph** is a non-linear data structure consisting of a set of **vertices** (or nodes) and a set of **edges** which connect pairs of vertices.
*   **Applications:** Social networks, computer networks, mapping (e.g., Google Maps).

**Graph Traversal Algorithms:**
*   **Breadth-First Search (BFS):** Starts at a selected node and explores the neighbor nodes first, before moving to the next level neighbors. It uses a queue.
*   **Depth-First Search (DFS):** Starts at a selected node and explores as far as possible along each branch before backtracking. It uses a stack.

**Shortest Path Algorithm:**
*   **Dijkstra's Algorithm:** An algorithm for finding the shortest paths between nodes in a weighted graph. It works by visiting vertices in the graph starting from the object's start-point and then extending outwards to its neighbours, until it reaches the final point.
