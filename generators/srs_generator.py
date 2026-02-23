"""SRS document generator - produces Markdown from interview data."""
from datetime import datetime


def _parse_requirements(text: str, category_name: str, start_id: int) -> tuple:
    """Parse requirement text lines into structured format."""
    lines = []
    req_id = start_id
    for line in text.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        priority = "Medium"
        desc = line
        if line.startswith("["):
            end = line.find("]")
            if end > 0:
                priority = line[1:end].strip()
                desc = line[end+1:].strip()
        if desc.startswith("- "):
            desc = desc[2:]
        lines.append(f"| FR-{req_id:03d} | {desc} | {priority} |")
        req_id += 1
    return lines, req_id


def generate_srs(data: dict) -> str:
    """Generate complete SRS document from interview data."""
    overview = data.get("project_overview", {})
    stakeholders = data.get("stakeholders", {})
    func_reqs = data.get("functional_requirements", {})
    nfr = data.get("nonfunctional_requirements", {})
    ext = data.get("external_interfaces", {})
    data_req = data.get("data_requirements", {})
    use_cases = data.get("use_cases", {})
    constraints = data.get("constraints", {})

    now = datetime.now().strftime("%Y-%m-%d")
    project_name = overview.get("project_name", "Project")

    # Build dynamic TOC (numbers match body section headers)
    toc_entries = [("1", "Introduction")]
    if stakeholders and stakeholders.get("user_types"):
        toc_entries.append(("2", "Overall Description"))
        toc_entries.append(("3", "Stakeholders & Users"))
    toc_entries.append(("4", "Functional Requirements"))
    if nfr and any(nfr.values()):
        toc_entries.append(("5", "Non-Functional Requirements"))
    if ext and any(ext.values()):
        toc_entries.append(("6", "External Interfaces"))
    if data_req and any(data_req.values()):
        toc_entries.append(("7", "Data Requirements"))
    if use_cases and use_cases.get("use_cases"):
        toc_entries.append(("8", "Use Cases"))
    toc_entries.append(("9", "Constraints & Assumptions"))
    toc_entries.append(("10", "Appendix"))

    toc_md = "\n".join(
        f"- [{num}. {title}](#{num}-{title.lower().replace(' ', '-').replace('&', '')})"
        for num, title in toc_entries
    )

    doc = f"""# Software Requirements Specification (SRS)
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

## 1. Introduction

### 1.1 Purpose

{overview.get("project_purpose", "N/A")}

### 1.2 Scope

{overview.get("project_scope", "N/A")}

### 1.3 Project Description

{overview.get("project_description", "N/A")}

"""

    if overview.get("tech_stack"):
        doc += f"""### 1.4 Technology Stack

{overview["tech_stack"]}

"""

    # Stakeholders (only if data exists)
    if stakeholders and stakeholders.get("user_types"):
        doc += """---

## 2. Overall Description

This section provides a high-level overview of the system context and user characteristics.

---

## 3. Stakeholders & Users

### 3.1 User Types

| User Type | Technical Level | Description |
|-----------|----------------|-------------|
"""
        for ut in stakeholders.get("user_types", []):
            if ut.get("name"):
                doc += f"| {ut['name']} | {ut.get('tech_level', 'N/A')} | {ut.get('description', 'N/A')} |\n"

        if stakeholders.get("stakeholders"):
            doc += f"""
### 3.2 Key Stakeholders

{stakeholders["stakeholders"]}

"""

    # Functional Requirements
    doc += """---

## 4. Functional Requirements

"""
    req_id = 1
    for cat in func_reqs.get("categories", []):
        if cat.get("name"):
            doc += f"### 4.{func_reqs.get('categories', []).index(cat) + 1} {cat['name']}\n\n"
            doc += "| ID | Requirement | Priority |\n"
            doc += "|----|------------|----------|\n"
            if cat.get("requirements"):
                lines, req_id = _parse_requirements(cat["requirements"], cat["name"], req_id)
                doc += "\n".join(lines) + "\n"
            doc += "\n"

    # Non-Functional Requirements (only if data exists)
    if nfr and any(nfr.values()):
        doc += """---

## 5. Non-Functional Requirements

"""
        nfr_sections = [
            ("performance", "5.1 Performance"),
            ("security", "5.2 Security"),
            ("availability", "5.3 Availability & Reliability"),
            ("scalability", "5.4 Scalability"),
            ("usability", "5.5 Usability"),
            ("compatibility", "5.6 Compatibility"),
        ]
        for key, title in nfr_sections:
            val = nfr.get(key, "")
            if val:
                doc += f"### {title}\n\n{val}\n\n"

    # External Interfaces (only if data exists)
    if ext and any(ext.values()):
        doc += """---

## 6. External Interfaces

"""
        ext_sections = [
            ("user_interfaces", "6.1 User Interfaces"),
            ("software_interfaces", "6.2 Software Interfaces"),
            ("hardware_interfaces", "6.3 Hardware Interfaces"),
            ("communication_interfaces", "6.4 Communication Interfaces"),
        ]
        for key, title in ext_sections:
            val = ext.get(key, "")
            if val:
                doc += f"### {title}\n\n{val}\n\n"

    # Data Requirements (only if data exists)
    if data_req and any(data_req.values()):
        doc += """---

## 7. Data Requirements

"""
        if data_req.get("data_entities"):
            doc += f"### 7.1 Data Entities\n\n```\n{data_req['data_entities']}\n```\n\n"

        if data_req.get("data_relationships"):
            doc += f"### 7.2 Data Relationships\n\n{data_req['data_relationships']}\n\n"

            # Generate ER diagram in Mermaid
            doc += "### 7.3 Entity Relationship Diagram\n\n"
            doc += _generate_er_diagram(data_req)

        if data_req.get("data_storage"):
            doc += f"### 7.4 Data Storage & Retention\n\n{data_req['data_storage']}\n\n"

        if data_req.get("data_migration"):
            doc += f"### 7.5 Data Migration\n\n{data_req['data_migration']}\n\n"

    # Use Cases (only if data exists)
    if use_cases and use_cases.get("use_cases"):
        doc += """---

## 8. Use Cases

"""
        for i, uc in enumerate(use_cases.get("use_cases", [])):
            if uc.get("title"):
                doc += f"### 8.{i+1} UC-{i+1:03d}: {uc['title']}\n\n"
                doc += f"| Field | Description |\n"
                doc += f"|-------|-------------|\n"
                doc += f"| **Actor** | {uc.get('actor', 'N/A')} |\n"
                doc += f"| **Precondition** | {uc.get('precondition', 'N/A')} |\n"
                doc += f"| **Postcondition** | {uc.get('postcondition', 'N/A')} |\n\n"

                if uc.get("main_flow"):
                    doc += f"**Main Flow:**\n\n{uc['main_flow']}\n\n"

                if uc.get("alt_flow"):
                    doc += f"**Alternative Flow:**\n\n{uc['alt_flow']}\n\n"

                if uc.get("exception_flow"):
                    doc += f"**Exception Flow:**\n\n{uc['exception_flow']}\n\n"

                # Generate use case sequence diagram
                if uc.get("main_flow") and uc.get("actor"):
                    doc += _generate_use_case_diagram(uc, i)

    # Constraints
    doc += """---

## 9. Constraints & Assumptions

"""
    if constraints.get("constraints"):
        doc += f"### 9.1 Constraints\n\n{constraints['constraints']}\n\n"
    if constraints.get("assumptions"):
        doc += f"### 9.2 Assumptions\n\n{constraints['assumptions']}\n\n"
    if constraints.get("dependencies"):
        doc += f"### 9.3 Dependencies\n\n{constraints['dependencies']}\n\n"
    if constraints.get("risks"):
        doc += f"### 9.4 Known Risks\n\n{constraints['risks']}\n\n"

    # Appendix
    doc += """---

## 10. Appendix

### 10.1 Glossary

| Term | Definition |
|------|-----------|
| SRS | Software Requirements Specification |
| FR | Functional Requirement |
| NFR | Non-Functional Requirement |
| UC | Use Case |
| API | Application Programming Interface |

### 10.2 Revision History

| Version | Date | Author | Description |
|---------|------|--------|-------------|
| 1.0 | """ + now + """ | Document Generator | Initial version |

---

*This document was generated by SW Document Genie.*
"""
    return doc


def _generate_er_diagram(data_req: dict) -> str:
    """Generate Mermaid ER diagram from data requirements."""
    entities_text = data_req.get("data_entities", "")
    relationships_text = data_req.get("data_relationships", "")

    if not entities_text:
        return ""

    mermaid = "```mermaid\nerDiagram\n"

    # Parse entities
    current_entity = None
    for line in entities_text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        if ":" in line and not line.startswith("-") and not line.startswith("*"):
            parts = line.split(":", 1)
            entity_name = parts[0].strip().replace(" ", "_")
            attrs = parts[1].strip()
            if attrs and not any(c in attrs for c in ["(", ")", "{", "}"]):
                # Single-line entity: "User: id, email, name"
                mermaid += f"    {entity_name} {{\n"
                for attr in attrs.split(","):
                    attr = attr.strip().split()[0] if attr.strip() else ""
                    if attr:
                        mermaid += f"        string {attr}\n"
                mermaid += f"    }}\n"
                current_entity = None
            else:
                current_entity = entity_name
                mermaid += f"    {entity_name} {{\n"
        elif current_entity and (line.startswith("-") or line.startswith("*")):
            attr_text = line.lstrip("-* ").strip()
            attr_name = attr_text.split(":")[0].strip().split()[0] if ":" in attr_text else attr_text.split()[0] if attr_text else ""
            attr_type = "string"
            if ":" in attr_text:
                type_part = attr_text.split(":")[1].strip().split()[0].lower()
                if "int" in type_part:
                    attr_type = "int"
                elif "uuid" in type_part:
                    attr_type = "uuid"
                elif "bool" in type_part:
                    attr_type = "boolean"
                elif "date" in type_part or "time" in type_part:
                    attr_type = "datetime"
                elif "decimal" in type_part or "float" in type_part:
                    attr_type = "decimal"
            if attr_name:
                mermaid += f"        {attr_type} {attr_name}\n"
        elif not line.startswith("-") and not line.startswith("*") and current_entity:
            mermaid += f"    }}\n"
            current_entity = None

    if current_entity:
        mermaid += f"    }}\n"

    # Parse relationships
    for line in relationships_text.splitlines():
        line = line.strip().lstrip("-* ")
        if not line:
            continue
        # Try to parse "Entity1 1:N Entity2" or "Entity1 -> Entity2"
        parts = line.replace("(", "").replace(")", "")
        if "1:N" in parts or "1:n" in parts or "one-to-many" in parts.lower():
            entities = [p.strip().replace(" ", "_") for p in parts.replace("1:N", "||").replace("1:n", "||").split("||")]
            if len(entities) >= 2:
                e1 = entities[0].split()[-1] if entities[0] else ""
                e2 = entities[1].split()[0] if entities[1] else ""
                if e1 and e2:
                    mermaid += f"    {e1} ||--o{{ {e2} : has\n"
        elif "M:N" in parts or "m:n" in parts or "many-to-many" in parts.lower():
            entities = [p.strip().replace(" ", "_") for p in parts.replace("M:N", "||").replace("m:n", "||").split("||")]
            if len(entities) >= 2:
                e1 = entities[0].split()[-1] if entities[0] else ""
                e2 = entities[1].split()[0] if entities[1] else ""
                if e1 and e2:
                    mermaid += f"    {e1} }}o--o{{ {e2} : has\n"
        elif "1:1" in parts or "one-to-one" in parts.lower():
            entities = [p.strip().replace(" ", "_") for p in parts.replace("1:1", "||").split("||")]
            if len(entities) >= 2:
                e1 = entities[0].split()[-1] if entities[0] else ""
                e2 = entities[1].split()[0] if entities[1] else ""
                if e1 and e2:
                    mermaid += f"    {e1} ||--|| {e2} : has\n"

    mermaid += "```\n\n"
    return mermaid


def _generate_use_case_diagram(uc: dict, index: int) -> str:
    """Generate a simple sequence diagram for a use case."""
    main_flow = uc.get("main_flow", "")
    actor = uc.get("actor", "User").replace(" ", "_")

    if not main_flow.strip():
        return ""

    mermaid = f"```mermaid\nsequenceDiagram\n"
    mermaid += f"    actor {actor}\n"
    mermaid += f"    participant System\n\n"

    for line in main_flow.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        # Remove numbering
        text = line.lstrip("0123456789.)-] ").strip()
        if not text:
            continue

        text_clean = text.replace('"', "'")

        if any(kw in text.lower() for kw in ["user", "actor", "click", "enter", "submit", "select", "navigate", "visit"]):
            mermaid += f"    {actor}->>System: {text_clean}\n"
        elif any(kw in text.lower() for kw in ["system", "server", "display", "return", "show", "send", "create", "validate", "redirect", "generate"]):
            mermaid += f"    System->>{actor}: {text_clean}\n"
        else:
            mermaid += f"    {actor}->>System: {text_clean}\n"

    mermaid += "```\n\n"
    return mermaid
