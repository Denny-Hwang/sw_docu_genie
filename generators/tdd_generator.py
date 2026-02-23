"""TDD document generator - produces Markdown from interview data."""
from datetime import datetime


def generate_tdd(data: dict) -> str:
    """Generate complete TDD document from interview data."""
    ts = data.get("test_strategy", {})
    ut = data.get("unit_test", {})
    it = data.get("integration_test", {})
    e2e = data.get("e2e_test", {})
    tc = data.get("test_cases", {})
    td = data.get("test_data", {})
    ac = data.get("acceptance_criteria", {})

    now = datetime.now().strftime("%Y-%m-%d")
    project_name = ts.get("project_name", "Project")

    # Build dynamic TOC (numbers match body section headers)
    toc_entries = [("1", "Test Strategy Overview")]
    if ut and any(ut.values()):
        toc_entries.append(("2", "Unit Test Plan"))
    if it and any(it.values()):
        toc_entries.append(("3", "Integration Test Plan"))
    if e2e and any(e2e.values()):
        toc_entries.append(("4", "E2E / System Test Plan"))
    toc_entries.append(("5", "Test Cases"))
    if td and any(td.values()):
        toc_entries.append(("6", "Test Data & Environment"))
    toc_entries.append(("7", "Acceptance Criteria"))
    toc_entries.append(("8", "Test Execution Plan"))
    toc_entries.append(("9", "Appendix"))

    toc_md = "\n".join(
        f"- [{num}. {title}](#{num}-{title.lower().replace(' ', '-').replace('&', '')})"
        for num, title in toc_entries
    )

    doc = f"""# Test Design Document (TDD)
## {project_name}

| Field | Value |
|-------|-------|
| **Document Version** | 1.0 |
| **Date** | {now} |
| **Project Name** | {project_name} |
| **Status** | Draft |

---

## Table of Contents

{toc_md}

---

## 1. Test Strategy Overview

### 1.1 Testing Approach

{', '.join(ts.get('test_approach', ['N/A']))}

### 1.2 Test Pyramid

"""

    # Generate test pyramid diagram
    doc += """```mermaid
graph TB
    subgraph Test Pyramid
        E2E["E2E Tests<br/>(Few, Critical Paths)"]
        INT["Integration Tests<br/>(API, DB, Services)"]
        UNIT["Unit Tests<br/>(Many, Fast, Isolated)"]
    end
    UNIT --> INT --> E2E
    style UNIT fill:#4CAF50,color:#fff
    style INT fill:#FF9800,color:#fff
    style E2E fill:#F44336,color:#fff
```

"""

    if ts.get("test_frameworks"):
        doc += f"### 1.3 Testing Frameworks & Tools\n\n{ts['test_frameworks']}\n\n"

    if ts.get("coverage_goals"):
        doc += f"### 1.4 Coverage Goals\n\n{ts['coverage_goals']}\n\n"

    if ts.get("test_scope"):
        doc += f"### 1.5 Test Scope\n\n{ts['test_scope']}\n\n"

    # Unit Test Plan (only if data exists)
    if ut and any(ut.values()):
        doc += """---

## 2. Unit Test Plan

"""
        if ut.get("modules_to_test"):
            doc += f"### 2.1 Modules Under Test\n\n{ut['modules_to_test']}\n\n"

        if ut.get("mocking_strategy"):
            doc += f"### 2.2 Mocking Strategy\n\n{ut['mocking_strategy']}\n\n"

        if ut.get("test_organization"):
            doc += f"### 2.3 Test Organization\n\n```\n{ut['test_organization']}\n```\n\n"

        if ut.get("edge_cases"):
            doc += f"### 2.4 Edge Cases to Cover\n\n{ut['edge_cases']}\n\n"

    # Integration Test Plan (only if data exists)
    if it and any(it.values()):
        doc += """---

## 3. Integration Test Plan

"""
        if it.get("api_tests"):
            doc += f"### 3.1 API Integration Tests\n\n{it['api_tests']}\n\n"

        if it.get("db_tests"):
            doc += f"### 3.2 Database Integration Tests\n\n{it['db_tests']}\n\n"

        if it.get("external_tests"):
            doc += f"### 3.3 External Service Integration Tests\n\n{it['external_tests']}\n\n"

        if it.get("test_db_setup"):
            doc += f"### 3.4 Test Database Setup\n\n{it['test_db_setup']}\n\n"

        doc += "### 3.5 Integration Test Flow\n\n"
        doc += """```mermaid
graph LR
    subgraph Integration Test Pipeline
        SETUP["Setup<br/>Test DB + Services"] --> SEED["Seed<br/>Test Data"]
        SEED --> RUN["Run<br/>Integration Tests"]
        RUN --> VERIFY["Verify<br/>Results"]
        VERIFY --> CLEANUP["Cleanup<br/>Reset State"]
    end
    style SETUP fill:#2196F3,color:#fff
    style SEED fill:#4CAF50,color:#fff
    style RUN fill:#FF9800,color:#fff
    style VERIFY fill:#9C27B0,color:#fff
    style CLEANUP fill:#607D8B,color:#fff
```

"""

    # E2E Test Plan (only if data exists)
    if e2e and any(e2e.values()):
        doc += """---

## 4. E2E / System Test Plan

"""
        doc += f"### 4.1 E2E Testing Tool: {e2e.get('e2e_tool', 'N/A')}\n\n"

        if e2e.get("critical_flows"):
            doc += f"### 4.2 Critical User Flows\n\n{e2e['critical_flows']}\n\n"

        if e2e.get("performance_tests"):
            doc += f"### 4.3 Performance / Load Tests\n\n{e2e['performance_tests']}\n\n"

        if e2e.get("security_tests"):
            doc += f"### 4.4 Security Tests\n\n{e2e['security_tests']}\n\n"

    # Test Cases
    doc += """---

## 5. Test Cases

"""
    test_cases = tc.get("test_cases", [])
    if test_cases:
        # Summary table
        doc += "### 5.1 Test Case Summary\n\n"
        doc += "| TC-ID | Title | Category | Priority |\n"
        doc += "|-------|-------|----------|----------|\n"
        for i, case in enumerate(test_cases):
            if case.get("title"):
                doc += f"| TC-{i+1:03d} | {case['title']} | {case.get('category', 'N/A')} | {case.get('priority', 'N/A')} |\n"
        doc += "\n"

        # Generate test distribution chart
        categories = {}
        priorities = {}
        for case in test_cases:
            if case.get("title"):
                cat = case.get("category", "Other")
                pri = case.get("priority", "Medium")
                categories[cat] = categories.get(cat, 0) + 1
                priorities[pri] = priorities.get(pri, 0) + 1

        doc += "### 5.2 Test Distribution\n\n"
        doc += "```mermaid\npie title Test Cases by Category\n"
        for cat, count in categories.items():
            doc += f'    "{cat}" : {count}\n'
        doc += "```\n\n"

        doc += "```mermaid\npie title Test Cases by Priority\n"
        for pri, count in priorities.items():
            doc += f'    "{pri}" : {count}\n'
        doc += "```\n\n"

        # Detailed test cases
        doc += "### 5.3 Detailed Test Cases\n\n"
        for i, case in enumerate(test_cases):
            if case.get("title"):
                doc += f"#### TC-{i+1:03d}: {case['title']}\n\n"
                doc += f"| Field | Value |\n"
                doc += f"|-------|-------|\n"
                doc += f"| **Category** | {case.get('category', 'N/A')} |\n"
                doc += f"| **Priority** | {case.get('priority', 'N/A')} |\n"
                doc += f"| **Precondition** | {case.get('precondition', 'N/A')} |\n\n"

                if case.get("input"):
                    doc += f"**Input / Steps:**\n\n```\n{case['input']}\n```\n\n"

                if case.get("expected"):
                    doc += f"**Expected Result:**\n\n```\n{case['expected']}\n```\n\n"

    # Test Data & Environment (only if data exists)
    if td and any(td.values()):
        doc += """---

## 6. Test Data & Environment

"""
        if td.get("test_data_strategy"):
            doc += f"### 6.1 Test Data Strategy\n\n{td['test_data_strategy']}\n\n"

        if td.get("test_environment"):
            doc += f"### 6.2 Test Environment\n\n{td['test_environment']}\n\n"

            doc += "### 6.3 Test Environment Diagram\n\n"
            doc += """```mermaid
graph LR
    subgraph Test Environment
        DEV["Developer<br/>Machine"]
        CI["CI/CD<br/>Pipeline"]
        STAGING["Staging<br/>Environment"]
    end
    subgraph Test Services
        DB["Test<br/>Database"]
        CACHE["Test<br/>Cache"]
        MOCK["Mock<br/>Services"]
    end
    DEV --> DB
    DEV --> CACHE
    CI --> DB
    CI --> CACHE
    CI --> MOCK
    STAGING --> DB
    STAGING --> MOCK
    style DEV fill:#2196F3,color:#fff
    style CI fill:#4CAF50,color:#fff
    style STAGING fill:#FF9800,color:#fff
```

"""

        if td.get("test_config"):
            doc += f"### 6.4 Test Configuration\n\n{td['test_config']}\n\n"

    # Acceptance Criteria
    doc += """---

## 7. Acceptance Criteria

"""
    if ac.get("acceptance_scenarios"):
        doc += f"### 7.1 Acceptance Scenarios\n\n{ac['acceptance_scenarios']}\n\n"

    if ac.get("release_criteria"):
        doc += f"### 7.2 Release Criteria (Go/No-Go)\n\n{ac['release_criteria']}\n\n"

    if ac.get("defect_management"):
        doc += f"### 7.3 Defect Management\n\n{ac['defect_management']}\n\n"

    # Test Execution Plan
    doc += """---

## 8. Test Execution Plan

### 8.1 Test Execution Flow

```mermaid
graph TB
    subgraph Test Execution Pipeline
        A["Code Change"] --> B["Run Unit Tests"]
        B --> C{"All Pass?"}
        C -->|Yes| D["Run Integration Tests"]
        C -->|No| E["Fix & Retry"]
        E --> B
        D --> F{"All Pass?"}
        F -->|Yes| G["Run E2E Tests"]
        F -->|No| H["Fix & Retry"]
        H --> D
        G --> I{"All Pass?"}
        I -->|Yes| J["Generate Coverage Report"]
        I -->|No| K["Fix & Retry"]
        K --> G
        J --> L{"Coverage >= Target?"}
        L -->|Yes| M["Deploy to Staging"]
        L -->|No| N["Add More Tests"]
        N --> B
        M --> O["Acceptance Testing"]
        O --> P{"Accepted?"}
        P -->|Yes| Q["Release"]
        P -->|No| R["Fix Issues"]
        R --> B
    end
    style A fill:#2196F3,color:#fff
    style Q fill:#4CAF50,color:#fff
    style E fill:#F44336,color:#fff
    style H fill:#F44336,color:#fff
    style K fill:#F44336,color:#fff
```

### 8.2 Execution Order

| Phase | Tests | Trigger | Environment |
|-------|-------|---------|-------------|
| 1 | Unit Tests | Every commit | Local / CI |
| 2 | Integration Tests | Every PR | CI |
| 3 | E2E Tests | Merge to main | CI / Staging |
| 4 | Performance Tests | Pre-release | Staging |
| 5 | Security Tests | Pre-release | Staging |
| 6 | Acceptance Tests | Release candidate | Staging |

"""

    # Appendix
    doc += f"""---

## 9. Appendix

### 9.1 Glossary

| Term | Definition |
|------|-----------|
| TDD | Test Design Document / Test-Driven Development |
| SUT | System Under Test |
| E2E | End-to-End |
| UAT | User Acceptance Testing |
| CI/CD | Continuous Integration / Continuous Deployment |
| Mock | Test double that simulates behavior |
| Fixture | Pre-configured test data |
| Coverage | Percentage of code executed by tests |

### 9.2 Revision History

| Version | Date | Author | Description |
|---------|------|--------|-------------|
| 1.0 | {now} | Document Generator | Initial version |

---

*This document was generated by SW Document Genie.*
"""
    return doc
