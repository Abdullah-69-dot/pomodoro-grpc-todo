# 🍅 Pomodoro Todo - gRPC Task Manager

A smart todo application with integrated Pomodoro timer built using Python and gRPC for productivity tracking.

## What is this?

A task management system that combines:
- **Todo List**: Create and track tasks
- **Pomodoro Timer**: 25-minute focus sessions
- **gRPC Communication**: Fast client-server architecture
- **Progress Tracking**: Visual progress bars for each task

## Quick Start

**Install dependencies:**
```bash
pip install grpcio grpcio-tools protobuf
```

**Generate Python files from proto:**
```bash
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. todo.proto
```

**Run server (terminal 1):**
```bash
python server.py
```

**Run client (terminal 2):**
```bash
python client.py
```

## Features

- ✅ Add/update/delete tasks
- 🍅 Pomodoro timer (25 min sessions)
- 📊 Progress tracking with visual bars
- 🎯 Set target pomodoros per task
- ⏱️ Live countdown timer
- 🔔 Completion notifications

## How to Use

### 1. Add a Task
```
Choose: 1
Title: Write report
Description: Quarterly project report
Pomodoros needed: 4
```

### 2. Start a Pomodoro Session
```
Choose: 6
Task ID: 1
Duration: 25 (or press Enter for default)
```

The timer counts down from 25:00 to 0:00, then marks the pomodoro as complete.

### 3. View Tasks
```
Choose: 2

📊 Task List (2 tasks):
==================================

⏳ Task #1: Write report
   📄 Quarterly project report
   🍅 Pomodoros: 2/4
   📈 Progress: [██████████░░░░░░░░░░] 50%

✅ Task #2: Read book
   📄 Read 50 pages
   🍅 Pomodoros: 3/3
   📈 Progress: [████████████████████] 100%
```

## What is Pomodoro?

A time management technique:
1. Work for 25 minutes (1 pomodoro)
2. Take a 5-minute break
3. After 4 pomodoros, take a 15-30 minute break

Benefits: Better focus, less burnout, measurable productivity.

## What is gRPC?

Fast, efficient communication framework:
- Uses Protocol Buffers (binary format)
- Faster than REST APIs
- Bidirectional streaming support
- Cross-platform (Python, Go, Java, etc.)

## Project Structure

```
├── todo.proto              # Service and message definitions
├── server.py               # gRPC server (manages tasks)
├── client.py               # Interactive client with timer
├── todo_pb2.py             # Generated: message classes
└── todo_pb2_grpc.py        # Generated: service classes
```

## Architecture

```
┌─────────────┐    gRPC     ┌─────────────┐
│   Client    │ ◄─────────► │   Server    │
│             │  Protobuf   │             │
│ - UI        │             │ - Tasks DB  │
│ - Timer     │             │ - Logic     │
└─────────────┘             └─────────────┘
```

## Troubleshooting

**Error: "No module named 'grpc'"**
```bash
pip install grpcio grpcio-tools
```

**Error: "No module named 'todo_pb2'"**
```bash
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. todo.proto
```

**Error: "failed to connect"**
```bash
# Make sure server is running in another terminal
python server.py
```

## Customization

**Change timer duration:**
```python
# In client.py when starting pomodoro
Duration (minutes): 15  # Shorter sessions
Duration (minutes): 45  # Longer sessions
```

**Change server port:**
```python
# In both server.py and client.py
server.add_insecure_port('[::]:50051')  # Change 50051
```

## Future Ideas

- [ ] SQLite database for persistence
- [ ] Automatic break reminders
- [ ] Daily/weekly statistics
- [ ] Sound notifications
- [ ] GUI with PyQt/Tkinter
- [ ] Mobile app

---

**Stay focused, stay productive! 🍅✨**