# Team Contributions

**Project:** Personal Expense and Budget Analyzer  
**Course:** Computational Thinking and Programming (`2026CSAE100`)  
**Institution:** School of Computer Science Engineering and Technology (SCSET), Bennett University  
**Batch / Section:** B.Tech CSE — Section 57 | **Academic Year:** 2026–27

---

## Team Overview & Responsibility Matrix

| Student Name | Enrollment No. | Role | Python Functions Owned | Integrated EL Activities & Deliverables |
| :--- | :--- | :--- | :--- | :--- |
| **Swayam** | `S26CSEU3364` | Team Leader | `main()`, `budget_alerts()`, `get_status()` | Overall architecture, module integration, **EL Activity 5 (Decision Tree Design)**, Milestone 1 & 2 report compilation, presentation deck, and GitHub repository management (`@Swayam2276`). |
| **Rajiv Ranjan** | `S26CSEU3340` | Team Member 2 | `add_expense()`, `is_valid_date()`, `get_valid_date()`, `get_valid_category()`, `get_valid_amount()` | Input validation framework, duplicate-ID guard, monthly budget summary checks, **EL Activity 3 (Problem Decomposition)**, and **EL Activity 4 (Card Sorting Activity)**. |
| **Sourav Balhara** | `S26CSEU3354` | Team Member 3 | `display_expenses()`, `search_by_category()`, `category_ranking()` | Formatted transaction display, category filtering with subtotals, descending spend ranking (`sort(reverse=True)`), and **EL Activity 7 (Data Interpretation Challenge & charts)**. |
| **Abhav Thapar** | `S26CSEU3356` | Team Member 4 | `load_expenses()`, `save_expenses()`, `delete_expense()` | CSV persistence (`expenses.csv` via `csv` & `os` modules), record deletion, main program flowchart, 7-case verification suite, and **EL Activity 6 (Object Modeling with Paper Cards)**. |

---

## Detailed Member-Wise Breakdown

### 1. Swayam — `S26CSEU3364` (Team Leader)
- **Code Modules (`expense_analyzer.py`):**
  - Defined global budget constants (`FILE_NAME`, `MONTHLY_BUDGET`, `CATEGORIES`, `CATEGORY_BUDGETS`, `SAMPLE_DATA`).
  - Implemented `get_status(used_percent)` for consistent 4-tier classification (`Over-Budget`, `Warning`, `Moderate`, `Safe`) reused across display, search, ranking, and alerts.
  - Implemented `budget_alerts(expenses)` to compare each category against its limit and generate `[ALERT]` and `[WATCH]` recommendations with exact excess/remaining rupee figures.
  - Built the main interactive menu controller `main()` and integrated all teammate modules.
- **EL Activity & Documentation:**
  - Led **EL Activity 5 (Decision Tree Design)** modeling nested `if/elif/else` alert thresholds and guard workflows.
  - Compiled the Milestone 1 Report, Milestone 2 Final Report, and 12-slide Evaluation Presentation, and organized the GitHub repository.

### 2. Rajiv Ranjan — `S26CSEU3340`
- **Code Modules (`expense_analyzer.py`):**
  - Implemented `add_expense(expenses)` with positive integer ID verification, duplicate-ID rejection, and non-empty description checks.
  - Built four reusable input validation helpers: `is_valid_date()`, `get_valid_date()`, `get_valid_category()` (with `.strip().title()` normalization), and `get_valid_amount()` (with `try/except ValueError` and `> 0` check).
- **EL Activities & Documentation:**
  - Led **EL Activity 3 (Problem Decomposition Workshop)** breaking the problem into 5 sub-problems and 14 isolated functions.
  - Led **EL Activity 4 (Card Sorting Activity)** organizing 18 raw system cards into 4 architectural clusters and justifying algorithmic/storage trade-offs.

### 3. Sourav Balhara — `S26CSEU3354`
- **Code Modules (`expense_analyzer.py`):**
  - Implemented `display_expenses(expenses)` to print all stored transactions and compute total spend, percentage of monthly budget used, remaining savings, and overall status.
  - Implemented `search_by_category(expenses)` with `found` flag handling and category-level budget status reporting.
  - Implemented `category_ranking(expenses)` to aggregate category totals, sort `[amount, category]` pairs highest to lowest using `ranking.sort(reverse=True)`, and display spend share %, highest spending category, and average category spend.
- **EL Activity & Documentation:**
  - Led **EL Activity 7 (Data Interpretation Challenge)**, analyzing the 8-record dataset (`Rs. 11,519.0` spent, `63.81%` Food + Shopping concentration, `23.21%` savings rate) with statistical summary tables and visual performance charts.

### 4. Abhav Thapar — `S26CSEU3356`
- **Code Modules (`expense_analyzer.py`):**
  - Implemented `save_expenses(expenses)` and `load_expenses()` using `with open(..., newline="")`, `csv.writer`, `csv.reader`, `next(reader)`, and `os.path.exists()` for automatic sample bootstrapping and persistent storage in `expenses.csv`.
  - Implemented `delete_expense(expenses)` with safe `ValueError` handling, index-based removal (`expenses.pop(i)`), and immediate CSV synchronization.
- **EL Activity, Design & Quality Assurance:**
  - Designed the main program execution flowchart (Choices `1–7` loop with CSV sync).
  - Executed and verified all 7 test cases (Normal, Boundary at `80.0%`, Invalid amounts/menu, Duplicate ID, Not-Found deletion).
  - Led **EL Activity 6 (Object Modeling with Paper Cards)** defining 5 CRC/UML domain cards (`FinancialRecord`, `Expense`, `BudgetCategory`, `ExpenseRepository`, `BudgetAnalyzer`) illustrating encapsulation, inheritance, composition, and association.

---

## Collaborative Workflow & Declaration

1. **Modular Design:** Every teammate owned independent functions with clean inputs/outputs so modules could be tested individually before integration into `expense_analyzer.py`.
2. **Full-Team Understanding:** Although responsibilities were divided for development, all four members reviewed the complete codebase, flowchart, testing results, and EL Activities 3–7 in preparation for the individual viva voce.

*Declaration: We confirm that all four team members contributed meaningfully to this project, understand the submitted Python implementation and documentation, and have properly acknowledged all external resources.*
