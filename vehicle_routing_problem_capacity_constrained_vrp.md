# 🚚 Vehicle Routing Problem (VRP) — Capacity-Constrained Route Balancing

## 📌 Project Overview
This project presents a practical and data-driven approach to solving a **Vehicle Routing Problem (VRP)** with a **single depot** and **capacity constraints**, using Python and heuristic-based methods. The focus is on building a **clear, interpretable, and operationally viable solution**, rather than relying on black-box optimizers.

The workflow follows industry-style reasoning: starting from raw data, validating assumptions, generating an initial routing solution, enforcing operational constraints, and evaluating trade-offs using Python and heuristic-based methods.

---

## 🎯 Objectives
- Construct delivery routes from a time (distance) matrix
- Handle a single depot with multiple customers
- Incorporate vehicle capacity constraints based on demand data
- Analyze the trade-off between efficiency and feasibility
- Evaluate route balance across vehicles

---

## 🗂️ Data Description

### Orders Table
Contains customer-level operational data:
- `NODE_ID`: Unique identifier for each customer (node)
- `WEIGHT`: Demand used as vehicle load
- `VOLUME`: Additional demand metric (not enforced in this model)
- `SERVICE_TIME`: Service duration at customer location

### Time Matrix
- Square matrix representing travel time between all nodes
- Node `0` represents the **depot**
- Rows and columns are fully aligned with node IDs

---

## 🧠 Methodology

### 1️⃣ Data Validation & Index Alignment
- Verified consistency between the orders table and the time matrix
- Ensured a single depot (`node 0`) with zero demand
- Built a demand dictionary aligned with matrix indices

### 2️⃣ Initial Route Construction (Baseline)
- Applied the **Nearest Neighbor heuristic** to generate an initial route
- This solution minimizes local travel time but ignores capacity
- Resulted in a single, infeasible route (expected behavior)

### 3️⃣ Capacity Estimation
- Vehicle capacity was heuristically estimated directly from data:
  - Average demand × average number of customers per route
- Avoided arbitrary assumptions, improving realism

### 4️⃣ Route Splitting by Capacity
- Applied a **route-first, split-second** strategy
- Sequentially split the baseline route whenever capacity was exceeded
- Generated **6 feasible routes**, all respecting vehicle capacity

### 5️⃣ Impact Analysis
- Compared total travel time before and after capacity enforcement
- Observed a **~56% increase in total travel time**, reflecting the classic trade-off between efficiency and feasibility

### 6️⃣ Vehicle Balance Analysis
- Analyzed load and travel time per vehicle
- Calculated coefficient of variation (CV) for time and load
- Identified a residual route with low load, a known artifact of route-first split heuristics
- Remaining routes showed good balance and high capacity utilization

---

## 📊 Key Results

- **Number of vehicles:** 6
- **All routes feasible under capacity constraints**
- **High vehicle utilization** (most routes near capacity)
- **Time increase after constraints:** ~56%
- **Residual route identified and explained analytically**

---

## 🛣️ Generated Routes (Detailed Output)

After applying the route-first, split-second strategy, the initial infeasible route was decomposed into **6 capacity-feasible routes**. Each route starts and ends at the depot (`node 0`).

Below is an example of the tabular summary used for validation and analysis:

```text
route_id | num_clients | total_load | total_time
-----------------------------------------------
0        | 6           | 350.22     | 118
1        | 2           | 117.25     |  62
2        | 7           | 352.24     | 131
3        | 7           | 356.86     | 125
4        | 6           | 344.49     | 122
5        | 7           | 359.44     | 142
```

The full node sequence for each route (including depot) can be generated programmatically:

```python
for i, route in enumerate(split_routes):
    print(f"Route {i}: {route}")
```

This representation was used to validate feasibility, analyze balance, and support interpretability of the solution.

---

## 💡 Insights
- Purely time-based routing is insufficient for real operations
- Capacity constraints significantly impact total cost
- Simple heuristics can produce realistic and defensible solutions
- Route imbalance may stem from structural effects, not poor modeling

---

## ⚠️ Limitations & Future Improvements
- No time windows enforced
- Single-depot assumption
- No optimization refinement (e.g., 2-opt or swap heuristics)

Possible extensions:
- Local search optimization (2-opt)
- Route rebalancing to mitigate residual routes
- Multi-depot or heterogeneous fleet modeling

---

## 🛠️ Tools & Technologies
- Python
- Pandas
- NumPy
- Heuristic optimization techniques
- Power BI (post-analysis visualization)

---

## 📎 Conclusion
This project demonstrates how structured heuristics and careful analysis can solve realistic routing problems without complex solvers. The approach emphasizes **interpretability, operational realism, and analytical rigor**, making it well-suited for applied data analytics and operations-focused roles.

---

## 📄 Data Source

The dataset used in this project was obtained from a publicly available research dataset published on ScienceDirect and hosted on Zenodo.

- Article: https://www.sciencedirect.com/science/article/pii/S2352340925004895  
- Dataset (Zenodo): https://zenodo.org/records/15310106  

The data contains anonymized operational information and is used exclusively for educational and portfolio purposes.
