# Day 35 — Dashboard Search and Filtering

## Objective
Implement search and filtering functionality in the Incident Management Dashboard.

## 1. Client-Side Filtering

Client-side filtering means filtering data inside the frontend using JavaScript.

The backend provides incident data, and JavaScript filters the data before displaying it.

## 2. Search Functionality

Added a search input to search incidents using:
- Incident ID
- Rule name
- Assigned person

## 3. Severity and Status Filters

Added dropdown menus to filter incidents based on:
- CRITICAL
- HIGH
- WARNING
- INFO
- OPEN
- IN_PROGRESS
- RESOLVED
- CLOSED

## 4. JavaScript Concepts

### let vs const

- `let` allows reassignment.
- `const` does not allow reassignment.

### toLowerCase()

Converts a string into lowercase.

Used to make searching case-insensitive.

### includes()

Checks whether a string contains another string.

### filter()

Returns a new array containing all elements that satisfy a condition.

### find()

Returns the first element satisfying a condition.

### AND (&&)

Both conditions must be true.

### OR (||)

At least one condition must be true.

### addEventListener()

Registers an event handler that executes when a specified event occurs.

Example:

```javascript
searchInput.addEventListener("input", filterIncidents);
```

### Input Event

Triggered when the user modifies an input value.

### Change Event

Triggered when a value is changed and committed.

## 5. Original Data Array

```javascript
let allIncidents = [];
```

Stores the original incident data retrieved from the backend.

A separate filtered array is created so the original data remains unchanged.

## 6. Empty Search Results

When no incident matches the selected conditions, the dashboard displays:

"No matching incidents found."

## 7. Important Architecture

FastAPI → JavaScript → Original Incident Array → Search and Filtering → HTML Table.

## Interview Questions

**Q1. What is client-side filtering?**

Filtering data in the frontend using JavaScript.

**Q2. Difference between filter() and find()?**

`filter()` returns all matching elements, whereas `find()` returns the first matching element.

**Q3. What is an event listener?**

It listens for a specified event and executes a function when that event occurs.

**Q4. Difference between AND and OR?**

AND requires both conditions to be true. OR requires at least one condition to be true.

**Q5. Why maintain a separate original array?**

To preserve the original data while performing different filtering operations.

## Day 35 Status

Completed:
- Search functionality
- Severity filtering
- Status filtering
- Combined filtering
- Empty result handling
- Practical testing
- Interview preparation