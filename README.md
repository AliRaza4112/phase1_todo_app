# In-Memory Console-Based Todo Application

This project implements a scalable Todo application that evolves through multiple phases, starting from an in-memory Python console app and progressing to a cloud-deployed, AI-powered system.

## Project Overview

This project follows a phased approach to build a comprehensive Todo application:

- **Phase I**: In-Memory Python Console Application (Current)
- **Phase II**: Full-Stack Web Application (Next.js, FastAPI, SQLModel, Neon DB)
- **Phase III**: AI-Powered Todo Chatbot (OpenAI ChatKit, Agents SDK, MCP SDK)
- **Phase IV**: Local Kubernetes Deployment (Docker, Minikube, Helm, kagent)
- **Phase V**: Advanced Cloud Deployment (Kafka, Dapr, DigitalOcean DOKS)

## Phase I: In-Memory Console Application

This is the first phase of the project - a console-based todo application that runs entirely in memory. The application allows users to manage tasks through a simple text interface without any external storage dependencies.

### Features
- Create, read, update, and delete tasks (CRUD operations)
- Mark tasks as completed or pending
- Search tasks by keyword
- Filter tasks by status (completed/pending)
- Console-based menu interface
- Input validation and error handling

### System Requirements
- Python 3.8 or higher
- No external dependencies (uses only Python Standard Library)

### Installation and Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. Navigate to the todo_app directory:
   ```bash
   cd todo_app
   ```

3. Run the application:
   ```bash
   python main.py
   ```

### Usage Instructions

Once you run the application, you'll see a menu with the following options:

1. **View All Tasks** - Display all tasks with their details
2. **Add New Task** - Create a new task with title and description
3. **Update Task** - Modify an existing task's title or description
4. **Delete Task** - Remove a task (with confirmation)
5. **Mark Task as Completed** - Toggle task completion status
6. **Search Tasks** - Find tasks by keyword in title or description
7. **Filter Tasks** - View tasks by status (completed/pending/all)
8. **Exit** - Close the application

### Example Workflow

1. Run `python main.py`
2. Choose "Add New Task" to create a task
3. Enter a title and optional description
4. Choose "View All Tasks" to see your task
5. Choose "Mark Task as Completed" to update its status
6. Choose "Exit" to close the application

### Project Structure

```
todo_app/
├── main.py                 # Entry point and main application loop
├── models/
│   └── task.py            # Task class definition
├── managers/
│   └── task_manager.py    # Task operations and storage
├── ui/
│   └── user_interface.py  # Console interface and menu system
└── utils/
    └── validators.py      # Input validation functions
```

### Core Classes

- **Task**: Represents individual todo items with id, title, description, status, and creation timestamp
- **TaskManager**: Handles all data operations (CRUD) using in-memory storage
- **UserInterface**: Manages console interaction and menu navigation
- **Validators**: Provides input validation utilities

### Core Principles

The project adheres to the following core principles:

- **In-Memory First**: Uses only in-memory data structures for Phase I
- **Progressive Enhancement**: Establishes foundation for future phases
- **Modular Architecture**: Separate modules for data, UI, and utilities
- **Clean Code Standards**: Follows PEP 8, clear naming, proper documentation
- **Security & Validation**: Comprehensive input validation and error handling
- **Documentation & Usability**: Clear UI and comprehensive documentation

## Getting Started

For Phase I development, ensure you have Python installed. The console application will be developed as a standalone Python application with in-memory data structures.

## Project Structure

- `.specify/memory/constitution.md` — Project principles
- `specs/<feature-name>/spec.md` — Feature requirements
- `specs/<feature-name>/plan.md` — Architecture decisions
- `specs/<feature-name>/tasks.md` — Testable tasks with cases
- `history/prompts/` — Prompt History Records
- `history/adr/` — Architecture Decision Records

## Success Criteria

- Phase I runs without errors and supports full CRUD operations
- Phase II supports multi-user authentication and persistent storage
- Phase III enables intelligent task interaction via chatbot
- Phase IV deploys successfully on local Kubernetes cluster
- Phase V runs reliably on cloud infrastructure
- All phases pass functional and performance testing