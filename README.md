# Straw Hat Treasure Scheduler

A Python implementation of a configurable heap and a treasure-processing scheduler. It was developed for the COL106 data structures course and demonstrates heap operations, priority queues, and assignment across crew members.

## Features

- `Heap`: generic min/max-style heap controlled by a comparison function.
- `CrewMate`: tracks a crew member's load and assigned treasures.
- `Treasure`: stores treasure metadata, remaining size, and completion time.
- `StrawHatTreasury`: assigns treasures to crew members and calculates completion results.
- Text-file parsers for heap commands and treasury queries.

## Project Files

- `main.py` - text parsers and the main test runner
- `heap.py` - generic heap implementation
- `treasure.py` - treasure data model
- `crewmate.py` - crew member data model
- `straw_hat.py` - treasury and scheduling logic
- `tc_heap1.txt` / `tc_treasury*.txt` - sample command inputs
- `expected_output.txt` - reference output for the sample cases
- `ani-1.py` - additional randomized heap and scheduler tests

## Requirements

Python 3. No third-party packages are required.

## Running

Run the included heap and treasury test cases:

```bash
python3 main.py
```

To run the additional randomized test suite:

```bash
python3 ani-1.py
```
