# 🚗 Parking Strategy Toolkit (Python)

> A small, easy-to-use utility for managing a two-lane parking scenario in Python.
>
> **Includes:** lane capacity checks, bulk parking, retrieval, membership checks, and a swap-to-front routine using a "bubble" placeholder.

[![Made with Python](https://img.shields.io/badge/Made%20with-Python-blue.svg)](#-prerequisites)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen)](#-features)

---

## 📖 Table of Contents

- [Description](#-description)
- [Features](#-features)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Build](#-build)
- [How to Use](#-how-to-use)
  - [Quickstart](#quickstart)
  - [Full API Reference](#full-api-reference)
- [Sample Session](#-sample-session)
- [Limits & Known Constraints](#-limits--known-constraints)
- [FAQ](#-faq)

---

## 📝 Description

**Parking Strategy Toolkit** provides a handful of list-based functions to simulate and manage parking flows across a main `parking_lane` and a `service_lane` (a helper lane).

---

## ✨ Features

- Check whether a lane is **empty**, **full**, or **neither**.
- **Park** multiple cars while respecting a maximum **capacity**.
- **Retrieve** (remove) specific cars from a lane.
- **Check** if all cars of interest appear in a lane in the **same order**.
- **Swap a target car to the front** using a “bubble” placeholder approach across two lanes (see constraints).

---

## 🧰 Prerequisites

| Component        | Version (tested) | Notes                            |
|------------------|------------------|----------------------------------|
| Python           | 3.9 – 3.12       | Pure Python; no external deps    |
| OS               | Win / macOS / Linux | Any OS that runs Python       |

> **Tip:** Use Python 3.10+ if possible.

---

## 📦 Installation

1) **Download/Copy** the Python file that contains the functions (for example `parking_strategy.py`).  
2) (Optional) Create and activate a virtual environment:
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```
3) No packages to install-**it's just Python** ✅

---

## 🏗️ Build

No build step is required. This is a plain Python module you can **import** or **run** in any interpreter or script.

---

## ▶️ How to Use

### Quickstart

Save your functions to `parking_strategy.py` and use like this:

```python
from parking_strategy import (
    empty_or_full,
    park_cars,
    retrieve_cars,
    check_cars,
    swap_to_front,
)

# Initial state
parking_lane = ["A", "B", "C"]
service_lane = [""]  # ⚠️ bubble placeholder (empty string) — see limits
capacity = 5

# 1) Capacity check
print(empty_or_full(parking_lane, capacity))  # "neither"

# 2) Park cars up to capacity
parking_lane = park_cars(parking_lane, capacity, ["D", "E", "F"])
print(parking_lane)  # ["A","B","C","D","E"] (stops at capacity)

# 3) Retrieve specific cars
parking_lane = retrieve_cars(parking_lane, ["B", "E"])
print(parking_lane)  # ["A","C","D"]

# 4) Check if a sequence of cars appears in order
print(check_cars(parking_lane, ["A", "D"]))   # True (A then D, order preserved)

# 5) Swap a car to the very front using the bubble placeholder
moves = swap_to_front(parking_lane, service_lane, "D")
print(moves)  # e.g., sequence of 'L', 'H', 'O' moves (see function docs)
```

> **Note:** The swap routine records lane operations using letters:
> - `L`: move bubble leftwards (toward index 0) within a lane  
> - `H`: move bubble rightwards (toward the lane's end)  
> - `O`: swap lanes with the bubble

---

### Full API Reference

#### `empty_or_full(parking_lane: list, capacity: int) -> str`
- **Returns**: `"empty"`, `"full"`, or `"neither"` depending on current lane size vs `capacity`.
- **Notes**: No validation of negative capacities.

#### `park_cars(parking_lane: list, capacity: int, cars_to_park: list) -> list`
- **Behavior**: Appends cars from `cars_to_park` until `capacity` is reached. **Mutates** `parking_lane` in-place and returns it.
- **Edge cases**: If the lane already meets/exceeds `capacity`, nothing is added.

#### `retrieve_cars(parking_lane: list, cars_to_retrieve: list) -> list`
- **Behavior**: Returns a **new list** with all items **not** in `cars_to_retrieve`. Original list is **not** mutated.
- **Duplicate handling**: All matching occurrences are removed.

#### `check_cars(parking_lane: list, cars_to_check: list) -> bool`
- **Behavior**: Collects the subsequence of items in `parking_lane` that are present in `cars_to_check` (in order). Returns `True` if that subsequence matches `cars_to_check` exactly.
- **Implication**: This checks **order**, not contiguity.

#### `swap_to_front(parking_lane: list, service_lane: list, car) -> list[str]`
- **Behavior**: Simulates moving `car` to front (index `0`) using a cross-lane **bubble placeholder**. Returns a list of movement tokens: `L`, `H`, `O`.
- **Important Constraint**: The implementation assumes a sentinel **empty string `""` is present in the opposite lane** at the start to act as the bubble. See **Limits** below.

---

## 🧪 Sample Session

```
>>> parking = ["A","B","C"]
>>> service  = [""]
>>> capacity = 4

>>> empty_or_full(parking, capacity)
'neither'

>>> park_cars(parking, capacity, ["D","E"])
['A', 'B', 'C', 'D']

>>> retrieve_cars(parking, ["B"])
['A', 'C', 'D']

>>> check_cars(["A","C","D"], ["A","D"])
True

>>> swap_to_front(["A","C","D"], [""], "D")
['L', 'O', 'H', 'O', 'H', ...]  # movement log (exact steps depend on state)
```

---

## ⛔ Limits & Known Constraints

1. **No input validation**: Negative capacities, non-list inputs, or mixed types may cause unexpected behavior.
2. **In-place mutation**: `park_cars` **mutates** `parking_lane`. If you need immutability, copy the list first (`parking_lane.copy()`).
3. **Swap routine depends on a sentinel bubble**: `swap_to_front` expects that the **opposing lane contains an empty string `""`** as a "bubble." If that sentinel isn't present, the function's initial condition won't trigger and no movement occurs (returns `None`).  
   - Practically, start with `service_lane = [""]` if you're swapping from `parking_lane`, or vice versa.
4. **No bounds checks beyond capacity**: If `parking_lane` already exceeds `capacity`, functions won't shrink it.
5. **Order-only membership check**: `check_cars` verifies order, not adjacency. If you need contiguous checks, you'll have to extend the logic.
6. **No concurrency or persistence**: This is a pure in-memory, single-process simulation (no files, DB, or multi-user support).

---

## ❓ FAQ

- **Do I need to install anything?**  
  No. It's just Python. Drop the file into your project and import it.

- **Can I use custom car objects?**  
  Yes, as long as equality / membership checks behave as you expect. Most examples use strings.

- **Can I make `swap_to_front` work without a sentinel?**  
  Not with the current implementation. You'd need to refactor the logic to create/manage the bubble internally.

---