<!-- starting point : 79.01% -->
<!-- Starting Point: 79.01% -->

<!-- Boundary Note:
Overall compliance is 79.01% when delivery_minutes <= 10
and 57.75% when delivery_minutes < 10.
Orders delivered in exactly 10 minutes are included
in the first calculation but excluded from the second.
-->
# Blinkit Delivery SLA Analysis

## Part A — Requirements and KPI Definition

### Project Overview

Blinkit's regional operations director has noticed that the percentage of orders delivered within the 10-minute promise is declining in Mumbai and Bengaluru.

The objective of this project is to identify which dark-store clusters, hour bands and product categories are contributing to low delivery compliance.

This analysis will help the regional operations team make better decisions about rider allocation and customer promotions.

### Project Objective

To achieve at least 80% delivery compliance in every cluster and every hour band by the end of the next quarter.

### Project Scope

- Analyse four weeks of simulated order data.
- Identify low-performing clusters and hour bands.
- Analyse compliance by product category.
- Provide weekly performance insights.
- Support rider allocation decisions.


# Blinkit Delivery SLA Diagnostic

## Project Overview

The purpose of this project is to identify where
Blinkit's 10-minute delivery promise is slipping
in Mumbai and Bengaluru.

The analysis will focus on dark-store clusters,
hour bands and product categories.

The data used in this project is simulated.

---

## Task 1: Stakeholder Grid

| Stakeholder | Interest | Influence | Quadrant | Action |
|---|---|---|---|---|
| Regional Operations Director | High | High | Manage Closely | Weekly review |
| Dark Store Managers | High | High | Manage Closely | Share cluster findings |
| Rider Fleet Lead | High | High | Manage Closely | Identify staffing needs |
| Finance Team | Low | High | Keep Satisfied | Share cost implications |
| Data Team | High | High | Manage Closely | Validate KPI and analysis |
| Category Team | Low | Low | Monitor | Share category-level findings |
| Customer Support Team | High | Low | Keep Informed | Share recurring delay patterns |

Official KPI number owner:
Regional Operations Director.

---

## Task 2: Questions and Playback

### Rewritten Questions

1. Which dark-store clusters and hour bands
have the lowest delivery compliance?

Reason:
A chart preference does not explain the
business problem.

2. How frequently should delivery performance
be reviewed to support staffing decisions?

Reason:
The question should focus on decision needs,
not assume real-time reporting.

3. Which level of order detail is necessary
to identify recurring delivery delays?

Reason:
Listing every late order may not help
identify the root cause.

### Playback

The director wants to understand why the
10-minute delivery promise is slipping in
Mumbai and Bengaluru. She needs a weekly
view of delivery compliance by dark-store
cluster, hour band and product category.
I will build a segmented SQL analysis,
a spreadsheet with statistical evidence,
and a dashboard specification with a
one-page decision report.

---

## Task 3: Ask → Need → Build

| Asked | Actual Need | What I Will Build |
|---|---|---|
| Real-time dashboard | Weekly actionable information | Weekly performance analysis |
| Every late order | Identify problem clusters | Cluster and hour-band segmentation |
| Add more riders everywhere | Identify where riders are needed | Ranking of worst-performing segments |
| City-wide average | Understand local performance | City, cluster and category breakdown |

### Need Statement

The Regional Operations Director needs
a weekly delivery compliance analysis
by cluster and hour band so that she
can identify where operational action
is required.

---

## Task 4: KPI Definition

Name:
Sub-10-Minute Compliance

Definition:
Percentage of delivered orders completed
within 10 minutes or less.

Question Answered:
Are at least 80% of delivered orders
completed within 10 minutes in every
cluster and hour band?

Formula:
(Number of delivered orders where
delivery_minutes <= 10
/ Total delivered orders) * 100

Counted On:
Delivered orders only.

Date Used:
order_date

Cut By:
City, dark-store cluster, hour band
and product category.

Target:
At least 80% in every cluster and
hour band.

Deadline:
End of the next quarter.

Starting Point:
[FILL AFTER PART B TASK 3]

Owner:
Regional Operations Director.

Source:
orders table in blinkit_sla.db.

### Boundary Note

An order delivered in exactly 10 minutes
is counted as on time because the rule
is delivery_minutes <= 10.

An order delivered in less than 10 minutes
uses delivery_minutes < 10.

Both overall figures must be calculated
in Part B Task 3 and compared here.
This boundary decision affects the KPI
and must remain consistent throughout
the project.

---

## Task 5: Decision Log and Scope

### Decision Log

| Date | Decision | Roles Agreed | Why It Matters |
|---|---|---|---|
| [DATE] | Use delivery_minutes <= 10 as the on-time rule | [ROLES] | Keeps KPI calculation consistent |
| [DATE] | Review performance weekly by cluster and hour band | [ROLES] | Helps identify operational problems |

### Out of Scope

1. Real-time dashboard refresh:
The project focuses on weekly analysis.

2. Individual rider performance tracking:
The project focuses on cluster-level
and hour-band performance.

3. Actual customer-level personal information:
Not required for this diagnostic.

---

## Project Scope

In Scope:
- Delivery compliance analysis
- SQL segmentation
- Spreadsheet statistics
- Dashboard specification
- One-page decision report

Out of Scope:
- Real-time operational monitoring
- Individual rider tracking
- Live Blinkit system integration

## 1. Stakeholder Grid

| Stakeholder | Interest | Influence | Quadrant | Action |
|---|---|---|---|---|
| Regional Operations Director | High | High | Manage Closely | Share weekly compliance reports and recommendations. |
| Dark-Store Managers | High | Medium | Keep Informed | Share cluster-level performance and improvement areas. |
| Rider-Fleet Lead | High | High | Manage Closely | Coordinate rider allocation based on low-performing clusters. |
| Finance Team | Medium | High | Keep Satisfied | Share resource and operational cost insights. |
| Data Analytics Team | High | High | Manage Closely | Maintain accurate data, SQL analysis and KPI calculations. |
| Category Team | Medium | Medium | Keep Informed | Review product-category performance and order patterns. |

### Official KPI Ownership

The Regional Operations Director owns the Sub-10-Minute Compliance KPI. The KPI must match the official delivery performance figures used by the regional operations team.

2. Questions and Playback

Rewritten Questions

Question 1: Original — "Do you want a bar chart or a line chart?"

Rewritten: Which type of visualisation would help you identify underperforming clusters and hour bands and make better operational decisions?

Why the original question was poor: It focuses on chart preferences instead of the actual business problem.

Question 2: Original — "Should it be real-time?"

Rewritten: How frequently do you need updated performance information to make effective operational decisions?

Why the original question was poor: It assumes real-time data is necessary without understanding the director's decision-making frequency.

Question 3: Original — "Do you need every late order listed?"

Rewritten: What level of order detail would help you identify the clusters, hours and product categories responsible for poor delivery compliance?

Why the original question was poor: It focuses on listing individual orders instead of identifying patterns and actionable insights.

Playback

The regional operations director initially requested a real-time dashboard showing every late order across all stores. After understanding her actual requirements, the main need is to identify which dark-store clusters and hour bands have low delivery compliance in Mumbai and Bengaluru. She needs a weekly performance review because daily action is not possible. I will build a structured analysis using SQL and a spreadsheet, showing compliance by cluster, hour band and product category. The final dashboard specification and report will help her decide where additional riders or staff are required and where new-customer promotions should be controlled.

3. Ask → Need → Build

Director's Ask| Actual Business Need| What I Will Build
Show every late order| Identify recurring delivery delay patterns| SQL analysis of late orders by cluster and hour band
Create a real-time dashboard| Review performance regularly and take action| Weekly delivery compliance dashboard specification
Add more riders everywhere| Identify where additional rider capacity is required| Cluster-wise performance ranking
Show city-wide delivery performance| Understand differences between locations| City, dark-store cluster and hour-band analysis
Track product categories| Identify categories associated with delivery delays| Product-category compliance analysis

Business Need Statement

The Regional Operations Director needs a weekly, data-driven view of Sub-10-Minute Compliance across Mumbai and Bengaluru. The analysis should identify underperforming dark-store clusters, hour bands and product categories so that operational resources can be allocated effectively.

## 4. KPI Definition

### KPI Name
Sub-10-Minute Compliance

### 1. Definition
The percentage of delivered orders that reach customers within 10 minutes or less.

### 2. Question Answered
Are at least 80% of delivered orders reaching customers within 10 minutes in every dark-store cluster and every hour band?

### 3. Formula

Sub-10-Minute Compliance (%) =

(Number of delivered orders where delivery_minutes <= 10
/ Total number of delivered orders) * 100

Cancelled orders are excluded from the calculation.

### 4. Counted On
Delivered orders only.

### 5. Date Used
order_date

### 6. Cut By
- City (Mumbai and Bengaluru)
- Dark-store cluster
- Hour band
- Product category

### 7. Target
At least 80% compliance in every cluster and every hour band.

### 8. Deadline
End of the next quarter (31 March 2027).

### 9. Starting Point
To be filled after calculating the overall compliance percentage in Part B, Task 3.

### 10. Owner
Regional Operations Director.

### 11. Source
orders table in blinkit_sla.db, created in Part B.

### 12. Boundary Note

The SLA rule uses delivery_minutes <= 10, meaning orders delivered in exactly 10 minutes are considered on time.

If we use delivery_minutes < 10, orders taking exactly 10 minutes would be incorrectly classified as late.

Therefore, the <= 10 rule is used consistently throughout the project.

The overall compliance figures using both <= 10 and < 10 will be calculated in Part B, Task 3, to demonstrate the impact of this decision.


