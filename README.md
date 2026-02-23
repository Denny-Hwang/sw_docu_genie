# SW Document Genie

Interactive Streamlit web application that generates professional software design documents through guided interview-based workflows.

Supports three document types based on IEEE standards:

- **SRS** (Software Requirements Specification) - Define *what* the software must do
- **SDD** (Software Design Document) - Define *how* the software will be built
- **TDD** (Test Design Document) - Define *how* the software will be tested

## Features

- **Step-by-step guided interviews** with progress tracking, examples, and field validation
- **Automatic UML diagram generation** using Mermaid (ER, class, sequence, component, architecture diagrams)
- **Multiple view modes** for generated documents (rendered preview, raw Markdown, split view)
- **Export options** - Download as Markdown (.md), copy to clipboard (full document or per-section)
- **Document history** - Previously generated documents are saved in session for reference
- **No external AI APIs** - All interview logic, question banks, and templates are built-in

## Getting Started

### Prerequisites

- Python 3.9+

### Installation

```bash
git clone <repository-url>
cd sw_docu_genie
pip install -r requirements.txt
```

### Run

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

## How It Works

1. **Select a document type** (SRS / SDD / TDD) from the home page
2. **Complete the interview** - Fill in each step of the questionnaire (8-9 steps depending on type)
3. **Review your answers** - The final step shows a summary of all responses
4. **Generate the document** - Click "Generate" to produce a professional Markdown document with embedded Mermaid diagrams
5. **Export** - Download, copy, or review the generated document

## Project Structure

```
sw_docu_genie/
├── app.py                     # Streamlit entry point (page routing, UI, styling)
├── requirements.txt           # Python dependencies
│
├── interviews/                # Interview step definitions & UI rendering
│   ├── srs_interview.py       # SRS: 9-step questionnaire (IEEE 830)
│   ├── sdd_interview.py       # SDD: 9-step questionnaire (IEEE 1016)
│   └── tdd_interview.py       # TDD: 8-step questionnaire (IEEE 829)
│
├── generators/                # Interview data → Markdown document conversion
│   ├── srs_generator.py       # SRS document generation + ER/sequence diagrams
│   ├── sdd_generator.py       # SDD document generation + architecture/class diagrams
│   └── tdd_generator.py       # TDD document generation + test pyramid diagram
│
└── utils/
    ├── state.py               # Session state management (init, save, navigate)
    └── export.py              # Copy-to-clipboard, download, Mermaid rendering
```

## Interview Breakdown

### SRS (9 Steps)

| Step | Section | Description |
|------|---------|-------------|
| 1 | Project Overview | Name, description, purpose, scope, tech stack |
| 2 | Stakeholders & Users | User types, technical levels, stakeholder interests |
| 3 | Functional Requirements | Requirements organized by category with priority levels |
| 4 | Non-Functional Requirements | Performance, security, availability, scalability, usability |
| 5 | External Interfaces | User, software/API, hardware, communication interfaces |
| 6 | Data Requirements | Entities, relationships, storage policies, migration needs |
| 7 | Use Cases | Detailed flows with preconditions and postconditions |
| 8 | Constraints & Assumptions | Constraints, assumptions, dependencies, known risks |
| 9 | Review & Generate | Review all answers and generate the document |

### SDD (9 Steps)

| Step | Section | Description |
|------|---------|-------------|
| 1 | Architecture Overview | Architectural pattern, technology decisions, diagrams |
| 2 | Component Design | Components, responsibilities, interfaces, dependencies |
| 3 | Class Design | Classes, attributes, methods, relationships |
| 4 | Data Design | Database schema, indexes, constraints, caching strategy |
| 5 | API / Interface Design | API style, endpoints, authentication, response formats |
| 6 | Sequence Flows | Key interaction sequences with participants and steps |
| 7 | Error Handling & Logging | Error strategy, logging, monitoring, alerting |
| 8 | Deployment Architecture | Environments, infrastructure, CI/CD, scaling |
| 9 | Review & Generate | Review all answers and generate the document |

### TDD (8 Steps)

| Step | Section | Description |
|------|---------|-------------|
| 1 | Test Strategy Overview | Approach, frameworks, coverage goals, scope |
| 2 | Unit Test Plan | Modules to test, mocking strategy, edge cases |
| 3 | Integration Test Plan | API tests, database tests, external service tests |
| 4 | E2E / System Test Plan | Critical user flows, performance tests, security tests |
| 5 | Test Cases | Detailed specs with preconditions, inputs, expected results |
| 6 | Test Data & Environment | Data strategy, environment setup, configuration |
| 7 | Acceptance Criteria | Given-When-Then scenarios, release criteria |
| 8 | Review & Generate | Review all answers and generate the document |

## Generated Diagrams

Documents include auto-generated Mermaid diagrams based on your interview answers:

- **ER Diagrams** - Data entity relationships (SRS)
- **Sequence Diagrams** - Use case and API interaction flows (SRS, SDD)
- **Architecture Diagrams** - System component layout (SDD)
- **Class Diagrams** - Object relationships and structure (SDD)
- **Component Diagrams** - Module dependencies and interactions (SDD)
- **Test Pyramid** - Test strategy visualization (TDD)

## Tech Stack

- **[Streamlit](https://streamlit.io/)** - Web application framework
- **[Markdown](https://python-markdown.github.io/)** - Markdown processing
- **[Mermaid.js](https://mermaid.js.org/)** - Diagram rendering (loaded via CDN)

## License

This project is provided as-is for educational and professional use.
