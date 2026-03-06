# DSA-ASSIGNMENT-2

Unit 2 – Linear Data Structures

Introduction

This section focuses on fundamental linear data structures such as arrays, linked lists, stacks, and queues.
These structures store data sequentially and allow efficient insertion, deletion, and traversal operations depending on the implementation.

Each experiment demonstrates how these structures behave in memory and analyzes their time–space complexity.

⸻

7. Arrays 1D

Operations + Shifting Cost Insight

A one-dimensional array stores elements in contiguous memory locations.

Common operations include:
	•	Traversal
	•	Insertion
	•	Deletion
	•	Searching

Insertion or deletion in the middle requires shifting elements, which increases computational cost.

Complexity
	•	Traversal: O(n)
	•	Insertion (end): O(1)
	•	Insertion (middle): O(n)
	•	Deletion: O(n)

⸻

8. Arrays 2D

Matrix Traversal + Basic Operations

A two-dimensional array represents data in matrix form (rows × columns).

Matrix traversal involves visiting each element row by row or column by column.

Typical operations include:
	•	Accessing elements
	•	Updating elements
	•	Traversing the matrix

Complexity
	•	Traversal: O(rows × columns)
	•	Access element: O(1)
	•	Update element: O(1)

⸻

9. Dynamic Array Simulation

Resize + Amortized Append

Dynamic arrays automatically resize when the current capacity is exceeded.

When resizing occurs:
	1.	A new array with larger capacity is created
	2.	Existing elements are copied into the new array

Although resizing takes O(n) time, it occurs infrequently.

Therefore, the amortized cost of append remains constant.

Complexity
	•	Append: O(1) amortized
	•	Resize: O(n)
	•	Access: O(1)

⸻

10. Singly Linked List

Insert / Traverse / Delete by Value

A singly linked list consists of nodes where each node contains:
	•	Data
	•	Pointer to the next node

Operations include:
	•	Inserting nodes
	•	Traversing the list
	•	Deleting a node by value

Linked lists allow dynamic memory allocation and efficient insertion.

Complexity
	•	Traversal: O(n)
	•	Insertion (head): O(1)
	•	Insertion (end): O(n)
	•	Deletion: O(n)

⸻

11. Doubly Linked List

Insert After Node + Delete at Position

A doubly linked list extends a singly linked list by adding a previous pointer.

Each node contains:
	•	Data
	•	Pointer to next node
	•	Pointer to previous node

This allows traversal in both directions.

Complexity
	•	Traversal: O(n)
	•	Insertion: O(1) (given node reference)
	•	Deletion: O(1) (given node reference)

⸻

12. Stack via Singly Linked List

Balanced Parentheses Checker

A stack follows the Last In First Out (LIFO) principle.

Stack operations include:
	•	Push
	•	Pop
	•	Peek

One important application of stacks is checking balanced parentheses in expressions.

The algorithm pushes opening brackets onto the stack and pops them when matching closing brackets appear.

Complexity
	•	Push: O(1)
	•	Pop: O(1)
	•	Parentheses checking: O(n)

⸻

13. Queue via Singly Linked List

Enqueue / Dequeue / Front + Complexity Notes

A queue follows the First In First Out (FIFO) principle.

Operations include:
	•	Enqueue → insert element at rear
	•	Dequeue → remove element from front
	•	Front → access first element

Queues are commonly used in scheduling, buffering, and task management systems.

Complexity
	•	Enqueue: O(1)
	•	Dequeue: O(1)
	•	Front: O(1)

⸻

Conclusion

Unit 2 focused on implementing and analyzing fundamental linear data structures.

Through these experiments, we explored:
	•	Arrays and matrix traversal
	•	Dynamic array resizing
	•	Linked list implementations
	•	Stack applications
	•	Queue operations

Understanding these structures is essential for designing efficient algorithms and solving real-world computational problems.

