# Solution: Grade Counter (ANIEI 2021 - C)

## Problem Summary

We need to count how many grades of each type (A through F) each professor gave to their students, and then provide a total count across all professors.

**Key Constraints:**
- Number of professors: 1 ≤ P ≤ 3000
- Number of students per professor: 1 ≤ C ≤ 10⁴
- Possible grades: Only A, B, C, D, E, F

---

## Solution Approach

### **Human Logic Behind the Solution:**

1. **Read the number of professors** - This tells us how many times we need to loop
2. **For each professor:**
   - Read the number of students (though we don't strictly need it, it's part of the input format)
   - Read the string of grades and count each letter (A-F)
   - Print the counts in the required format
   - Add these counts to our running total

3. **After processing all professors:**
   - Print the TOTAL line with all accumulated counts

### **Why This Approach?**

- **Simple and straightforward**: We just count characters in a string
- **O(n) time complexity**: We process each grade exactly once
- **O(1) space complexity**: We only store 6 counters (one per grade)
- **Maintainable**: Clear separation of concerns with helper functions

---

## Code Explanation

### `count_grades(grades_string)`
This function counts occurrences of each grade:
- Initializes a dictionary with all grades set to 0
- Loops through the input string and increments the counter for each valid grade
- Returns the count dictionary

**Example:** 
- Input: `"A F F"`
- Output: `{'A': 1, 'B': 0, 'C': 0, 'D': 0, 'E': 0, 'F': 2}`

### `format_output(grade_count)`
This function formats the grade counts into the required output format:
- Takes the count dictionary
- Joins all grade:count pairs with spaces
- Returns formatted string like `"A:1 B:0 C:0 D:0 E:0 F:2"`

### `main()`
The main orchestration:
1. Reads the number of professors
2. Initializes a total counter dictionary
3. For each professor:
   - Reads their student count and grades
   - Counts their grades
   - Outputs their grade line
   - Accumulates the counts to total
4. Outputs the TOTAL line

---

## Test Example

**Input:**
```
4
3
A F F
5
A B B E C
4
C C F F
5
A A A A A
```

**Expected Output:**
```
A:1 B:0 C:0 D:0 E:0 F:2
A:1 B:2 C:1 D:0 E:1 F:0
A:0 B:0 C:2 D:0 E:0 F:2
A:5 B:0 C:0 D:0 E:0 F:0
TOTAL: A:7 B:2 C:3 D:0 E:1 F:4
```

**Verification:**
- Prof 1: A=1, F=2 ✓
- Prof 2: A=1, B=2, C=1, E=1 ✓
- Prof 3: C=2, F=2 ✓
- Prof 4: A=5 ✓
- Total: A=1+1+0+5=7, B=2, C=3, D=0, E=1, F=4 ✓

---

## Why This Solution is "Human-Friendly"

1. **Clear naming conventions**: Functions and variables have descriptive names
2. **Proper documentation**: Docstrings explain what each function does
3. **Logical flow**: Main function reads like plain English steps
4. **Reusable functions**: `count_grades()` and `format_output()` are separated for clarity
5. **No magic numbers**: Grade list is explicit, not hardcoded
6. **Comments where helpful**: Explains the overall logic
7. **Efficient**: Runs in linear time with minimal space usage
