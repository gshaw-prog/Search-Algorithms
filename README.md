
***

# Search Algorithms Repository: Linear and Binary Search

This repository contains essential implementations and explanations of fundamental programming algorithms for data retrieval, directly addressing the syllabus understanding **B2.4.2: Construct and trace algorithms to implement a linear search and a binary search for data retrieval**

## 💡 Context and Importance

Search algorithms are essential tools in programming, used to find data within a dataset. When dealing with data structures, the **efficiency of the search algorithm** is a crucial consideration, especially for large datasets 

The efficiency of these algorithms is commonly measured using **Big O notation**.

## 🔍 1. Linear Search Algorithm

The linear search is the most straightforward search method.

### Concept and Mechanism

The linear search algorithm examines **each item sequentially** in the data set until the required information is found. It starts at the beginning of the list and checks every single element.

### Prerequisites

A key feature of the linear search is that the data set **does not need to be sorted** for the algorithm to function.

### Efficiency (Big O Notation)

The efficiency of the linear search algorithm is **O(n)** (Linear complexity).

*   **Meaning:** The number of operations required increases directly and linearly with the size of the input data set ($n$).
*   **Suitability:** Due to its efficiency profile, linear search is better suited for **smaller data sets**.

### Python Implementation (Reference)

```python
# Code implements sequential search through a list 
# (or set, as per source example) until the item is found.
# Found at: linear_search.py
```

## 🎯 2. Binary Search Algorithm

The binary search is significantly more efficient than the linear search, relying on a "divide and conquer" methodology.

### Concept and Mechanism

The algorithm finds the target data quickly by continually **halving the data set** (splitting the search space) with every comparison made. It functions by determining the midpoint of the search space, comparing the value there to the search term, and then eliminating the half of the data that cannot contain the target.

### Prerequisites (Critical Step)

For a binary search to operate correctly, the data set **must be sorted**.

### Efficiency (Big O Notation)

The efficiency of the binary search algorithm is **O(log n)** (Logarithmic time).

*   **Meaning:** Adding more elements does not increase the number of operations linearly, because half of the data set is lost with each comparison.
*   **Suitability:** This logarithmic time complexity makes the binary search highly efficient for **larger data sets**.

### Python Implementation (Reference)

```python
# Code implements iterative binary search utilizing left, right, and midPoint boundaries.
# Found at: binary_search.py 
```
