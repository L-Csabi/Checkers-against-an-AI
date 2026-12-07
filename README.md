# Checkers against an AI

A Python checkers game featuring a computer opponent built using a clean layered architecture.

## 📐 Project Structure

```text
src/
├── domain/      # Game entities & data models
├── repository/  # State & data management
├── service/     # Game logic, rules, & AI decision-making
└── ui/          # User interface & unit tests
```

## 🚀 Quick Start

### Prerequisites
- **Python 3.10+**

### Run the Game
```bash
python -m src.ui.UI
```

### Run Tests
```bash
python -m unittest src/ui/Tests.py
```

## 🛠️ Tech Stack
- **Language:** Python 3
- **Architecture:** Layered Architecture