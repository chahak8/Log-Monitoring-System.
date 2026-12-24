# Day 32: API Pagination and Sorting

## 1. Objective

Implement pagination and sorting in the Incident Management API.

The objective was to make the API more efficient by allowing users to:
- Control how many incidents are returned.
- Skip previously displayed incidents.
- Sort incidents by selected fields.
- Combine filtering, sorting and pagination.

## 2. Pagination

Pagination is the process of dividing a large collection of records into smaller portions.

It prevents an API from returning hundreds or thousands of records at once.

### Parameters

**skip:** Number of records to skip.

**limit:** Maximum number of records to return.

Example:

`GET /incidents?skip=10&limit=5`

This skips the first 10 incidents and returns the next 5.

## 3. Query Validation Using FastAPI

```python
skip: int = Query(default=0, ge=0)
limit: int = Query(default=10, ge=1, le=100)
```

- `default=0`: Default skip value.
- `ge=0`: Greater than or equal to zero.
- `default=10`: Default limit.
- `ge=1`: Minimum limit is 1.
- `le=100`: Maximum limit is 100.

FastAPI automatically validates these parameters.

## 4. Sorting

Sorting arranges incidents according to a selected field.

We implemented sorting using:

```python
if sort_by:
    incidents = sorted(
        incidents,
        key=lambda incident: str(
            incident.get(sort_by) or ""
        ).lower(),
        reverse=(order == "desc")
    )
```

### Important concepts

- `sorted()` creates a new sorted list.
- `key` specifies what value should be used for sorting.
- `lambda` creates a small anonymous function.
- `reverse=True` sorts in descending order.
- `reverse=False` sorts in ascending order.
- `.lower()` makes string sorting case-insensitive.

Supported sorting fields:
- created_at
- severity
- status

Note: Severity sorting is alphabetical, not based on operational priority.

## 5. Pagination Logic

```python
total_incidents = len(incidents)

paginated_incidents = incidents[skip:skip + limit]
```

The first line calculates the total number of matching incidents before pagination.

The second line extracts only the requested portion.

Example:

```python
incidents[10:15]
```

Returns records at indexes 10, 11, 12, 13 and 14.

## 6. API Response Structure

```python
return {
    "total": total_incidents,
    "skip": skip,
    "limit": limit,
    "incidents": paginated_incidents
}
```

The response contains:
- Total matching records.
- Number of skipped records.
- Maximum number of records requested.
- Actual incidents returned.

## 7. Correct Processing Order

Our API follows:

**FILTER → SORT → PAGINATE**

Why?

1. Filtering selects matching incidents.
2. Sorting arranges those matching incidents.
3. Pagination returns the requested portion.

Changing this order can produce incorrect or incomplete results.

## 8. Practical Testing

Tested successfully through Swagger UI:

1. Default pagination.
2. Custom limit.
3. Custom skip and limit.
4. Sorting by creation date.
5. Sorting by severity.
6. Sorting in ascending and descending order.
7. Combined filtering, sorting and pagination.
8. Invalid skip and limit values.

All tests completed without errors.

## 9. Interview Questions

**Q1. What is pagination?**

Pagination divides a large collection of records into smaller portions.

**Q2. Difference between skip and limit?**

Skip determines how many records to bypass, while limit determines the maximum number returned.

**Q3. Difference between sorted() and sort()?**

`sorted()` creates a new sorted list, while `.sort()` modifies the original list.

**Q4. Why filter before pagination?**

To ensure pagination operates on the matching records rather than the entire collection.

**Q5. What does ge=0 mean?**

The parameter must be greater than or equal to zero.

## 10. Day 32 Outcome

Successfully implemented pagination and sorting in the Incident Management API.

The GET /incidents endpoint now supports:

- Filtering by severity.
- Filtering by status.
- Filtering by assigned person.
- Pagination.
- Sorting.
- Combined query parameters.

**Day 32: COMPLETED.**