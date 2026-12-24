# Day 37 — Dashboard UI Enhancement

## 1. Objective

The objective of Day 37 was to improve the appearance and usability of the Incident Management Dashboard.

The dashboard was enhanced with:
- Severity badges.
- Status badges.
- Improved table styling.
- Better dashboard cards.
- Responsive design.
- Success and error notifications.

The existing functionality, including API integration, searching, filtering, status updates and assignment, was preserved.

## 2. User Interface (UI)

UI stands for User Interface.

It refers to the visual elements through which users interact with an application.

Examples:
- Buttons
- Tables
- Colours
- Cards
- Input fields
- Navigation elements

## 3. User Experience (UX)

UX stands for User Experience.

It refers to how easy, useful and convenient an application is for users.

Example:

A dashboard that allows users to identify critical incidents quickly provides a better user experience.

## 4. Visual Hierarchy

Visual hierarchy is the arrangement of information according to its importance.

It helps users identify important information quickly.

In our project:
- CRITICAL incidents use red.
- HIGH incidents use orange.
- WARNING incidents use yellow.
- INFO incidents use green.

This makes important incidents easier to notice.

## 5. CSS Classes

A CSS class is a label assigned to an HTML element to apply specific styling.

Example:

HTML:
```html
<p class="important">Hello</p>
```

CSS:
```css
.important {
    color: red;
}
```

The browser applies the CSS styling to elements having that class.

## 6. className in JavaScript

`className` is a JavaScript property used to read or modify the class attribute of an HTML element.

Example:
```javascript
element.className = "severity-critical";
```

It assigns the CSS class `severity-critical` to the element.

In our project, classes are assigned dynamically according to incident severity and status.

## 7. toLowerCase()

The `toLowerCase()` method converts a string into lowercase.

Example:
```javascript
"CRITICAL".toLowerCase();
```

Output:
```text
critical
```

We use it to match the lowercase CSS class names.

## 8. DOM Manipulation

DOM stands for Document Object Model.

It represents an HTML document as a structure of objects that JavaScript can access and modify.

DOM manipulation includes:
- Creating HTML elements.
- Accessing existing elements.
- Modifying elements.
- Removing elements.

Examples:
```javascript
document.createElement("div");
document.getElementById("message");
element.textContent = "Updated";
element.remove();
```

## 9. Responsive Design

Responsive design allows a website to adjust its layout according to the device's screen size.

For example:
- Desktop: Cards appear side by side.
- Mobile: Cards appear vertically.

## 10. Media Queries

Media queries apply CSS rules depending on screen conditions.

Example:
```css
@media (max-width: 768px) {
    .cards {
        flex-direction: column;
    }
}
```

This styling applies when the screen width is 768 pixels or less.

## 11. Dashboard Notifications

We improved the notification system to display success and error messages.

Example:
```javascript
showMessage("Incident updated successfully.", "success");
```

The CSS classes determine how success and error messages appear.

## 12. Important Technical Concepts

| Concept | Explanation |
|---|---|
| UI | Visual interface of an application |
| UX | Overall user experience |
| Visual Hierarchy | Organising information by importance |
| CSS Class | Label used to apply styling |
| className | JavaScript property for changing classes |
| DOM | Object representation of an HTML document |
| DOM Manipulation | Accessing and modifying HTML using JavaScript |
| Responsive Design | Layout adapts to screen size |
| Media Query | CSS rules based on screen conditions |
| toLowerCase() | Converts strings into lowercase |

## 13. Day 37 Outcome

The dashboard was enhanced to look more professional and user-friendly.

The application now uses visual indicators to communicate incident severity and status, making incident monitoring easier.