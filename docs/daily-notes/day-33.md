# Day 33 — Frontend Dashboard Development

## Objective
Build the frontend structure of the Incident Management System using HTML, CSS and JavaScript.

## 1. Frontend Technologies

### HTML — Structure
HTML defines the elements displayed on a webpage.

Examples:
- Headings
- Paragraphs
- Tables
- Buttons
- Sections

### CSS — Styling
CSS controls how HTML elements look.

Examples:
- Colors
- Fonts
- Spacing
- Layout
- Borders

### JavaScript — Functionality
JavaScript makes webpages interactive.

Examples:
- Calculating incident counts
- Filtering incidents
- Updating webpage content
- Communicating with APIs

## 2. HTML Concepts

### ID
An ID uniquely identifies a particular HTML element.

Example:
`<p id="total-incidents">0</p>`

### Class
A class groups elements so that the same styling can be applied to multiple elements.

Example:
`<div class="card">`

## 3. CSS Concepts

### Flexbox
`display: flex;` arranges elements in a flexible layout.

By default, elements are arranged horizontally.

### Box Shadow
`box-shadow` adds a shadow around an element.

### Border Radius
`border-radius` creates rounded corners.

### Box Sizing
`box-sizing: border-box;` makes element dimensions easier to manage.

## 4. JavaScript Concepts

### Arrays
An array stores multiple values or objects.

### .length
Returns the number of elements in an array or characters in a string.

### .filter()
Filters an array according to a condition.

Example:
`incidents.filter(incident => incident.status === "OPEN")`

### document.getElementById()
Finds an HTML element using its ID.

### textContent
Changes the text displayed inside an HTML element.

### forEach()
Executes a function for every element in an array.

### document.createElement()
Creates a new HTML element using JavaScript.

### appendChild()
Adds an element inside another HTML element.

## 5. Dashboard Structure

Created three files:

- `dashboard/index.html`
- `dashboard/style.css`
- `dashboard/script.js`

The dashboard contains:
- Total Incidents
- Open Incidents
- Critical Incidents
- Incident table

## 6. Important Architecture

The frontend is responsible for displaying information.

The backend processes requests and manages incident data.

The incident manager handles incident operations, while `incidents.json` stores persistent incident information.

## 7. Important Learning

The dashboard currently uses sample data stored inside JavaScript.

This is temporary.

In Day 34, JavaScript will retrieve actual incident information from the FastAPI backend using the `fetch()` function.

## Interview Questions

**Q1. What is the difference between HTML, CSS and JavaScript?**

HTML provides structure, CSS provides styling, and JavaScript provides functionality.

**Q2. What is the difference between ID and class?**

An ID uniquely identifies one element, whereas a class can be reused across multiple elements.

**Q3. What does `filter()` do?**

It creates a new array containing elements that satisfy a specified condition.

**Q4. What is DOM?**

DOM stands for Document Object Model. It represents an HTML document as a structure that JavaScript can access and modify.

**Q5. Why did we initially use sample data?**

To build and test the frontend independently before connecting it to the backend.

## Day 33 Status

Completed:
- HTML dashboard structure
- CSS styling
- JavaScript functionality
- Incident summary cards
- Incident table
- Frontend knowledge check