"""SDD document generator - produces Markdown from interview data."""
from datetime import datetime


def generate_sdd(data: dict) -> str:
    """Generate complete SDD document from interview data."""
    arch = data.get("architecture", {})
    comp = data.get("components", {})
    cls = data.get("class_design", {})
    dd = data.get("data_design", {})
    api = data.get("api_design", {})
    seq = data.get("sequence_flows", {})
    err = data.get("error_handling", {})
    dep = data.get("deployment", {})

    now = datetime.now().strftime("%Y-%m-%d")
    arch_pattern = arch.get("arch_pattern", "N/A")

    # Build dynamic TOC (numbers match body section headers)
    toc_entries = [("1", "Architecture Overview"), ("2", "Component Design")]
    if cls and cls.get("classes"):
        toc_entries.append(("3", "Class Design"))
    toc_entries.append(("4", "Data Design"))
    if api and any(api.values()):
        toc_entries.append(("5", "API / Interface Design"))
    if seq and seq.get("flows"):
        toc_entries.append(("6", "Sequence Flows"))
    if err and any(err.values()):
        toc_entries.append(("7", "Error Handling & Logging"))
    if dep and any(dep.values()):
        toc_entries.append(("8", "Deployment Architecture"))
    toc_entries.append(("9", "Appendix"))

    toc_md = "\n".join(
        f"- [{num}. {title}](#{num}-{title.lower().replace(' ', '-').replace('&', '')})"
        for num, title in toc_entries
    )

    doc = f"""# Software Design Document (SDD)

| Field | Value |
|-------|-------|
| **Document Version** | 1.0 |
| **Date** | {now} |
| **Architecture Pattern** | {arch_pattern} |
| **Status** | Draft |

---

## Table of Contents

{toc_md}

---

## 1. Architecture Overview

### 1.1 Architecture Pattern

**{arch_pattern}**

### 1.2 Architecture Description

{arch.get("arch_description", "N/A")}

"""

    if arch.get("tech_decisions"):
        doc += f"""### 1.3 Technology Decisions & Rationale

{arch["tech_decisions"]}

"""

    # Architecture diagram
    if arch.get("arch_diagram_description"):
        doc += "### 1.4 System Architecture Diagram\n\n"
        doc += _generate_architecture_diagram(arch)

    # Component Design
    doc += """---

## 2. Component Design

### 2.1 Component Overview

"""
    components = comp.get("components", [])
    if components:
        doc += "| Component | Responsibility | Dependencies |\n"
        doc += "|-----------|---------------|-------------|\n"
        for c in components:
            if c.get("name"):
                doc += f"| **{c['name']}** | {c.get('responsibility', 'N/A')[:80]}{'...' if len(c.get('responsibility', '')) > 80 else ''} | {c.get('dependencies', 'N/A')} |\n"
        doc += "\n"

        # Component interaction diagram
        doc += "### 2.2 Component Interaction Diagram\n\n"
        doc += _generate_component_diagram(components)

        # Detailed component descriptions
        doc += "### 2.3 Component Details\n\n"
        for i, c in enumerate(components):
            if c.get("name"):
                doc += f"#### 2.3.{i+1} {c['name']}\n\n"
                doc += f"**Responsibility:** {c.get('responsibility', 'N/A')}\n\n"
                if c.get("interfaces_provided"):
                    doc += f"**Interfaces Provided:**\n\n{c['interfaces_provided']}\n\n"
                if c.get("dependencies"):
                    doc += f"**Dependencies:** {c['dependencies']}\n\n"

    # Class Design (only if data exists)
    if cls and cls.get("classes"):
        doc += """---

## 3. Class Design

### 3.1 Class Overview

"""
        classes = cls.get("classes", [])
        if classes:
            doc += "### 3.2 Class Diagram\n\n"
            doc += _generate_class_diagram(classes)

            doc += "### 3.3 Class Details\n\n"
            for i, c in enumerate(classes):
                if c.get("name"):
                    doc += f"#### 3.3.{i+1} {c['name']}\n\n"
                    if c.get("attributes"):
                        doc += f"**Attributes:**\n\n```\n{c['attributes']}\n```\n\n"
                    if c.get("methods"):
                        doc += f"**Methods:**\n\n```\n{c['methods']}\n```\n\n"
                    if c.get("relationships"):
                        doc += f"**Relationships:**\n\n{c['relationships']}\n\n"

        if cls.get("class_diagram_notes"):
            doc += f"### 3.4 Design Pattern Notes\n\n{cls['class_diagram_notes']}\n\n"

    # Data Design
    doc += """---

## 4. Data Design

"""
    doc += f"### 4.1 Database: {dd.get('db_type', 'N/A')}\n\n"

    if dd.get("schema_definition"):
        doc += f"### 4.2 Schema Definition\n\n```sql\n{dd['schema_definition']}\n```\n\n"

        # ER Diagram
        doc += "### 4.3 Entity Relationship Diagram\n\n"
        doc += _generate_er_diagram_from_schema(dd)

    if dd.get("indexes_constraints"):
        doc += f"### 4.4 Indexes & Constraints\n\n{dd['indexes_constraints']}\n\n"

    if dd.get("data_access_patterns"):
        doc += f"### 4.5 Data Access Patterns\n\n{dd['data_access_patterns']}\n\n"

    if dd.get("caching_strategy"):
        doc += f"### 4.6 Caching Strategy\n\n{dd['caching_strategy']}\n\n"

    # API Design
    doc += """---

## 5. API / Interface Design

"""
    doc += f"### 5.1 API Style: {api.get('api_style', 'N/A')}\n\n"

    if api.get("api_endpoints"):
        doc += f"### 5.2 API Endpoints\n\n{api['api_endpoints']}\n\n"

    if api.get("auth_mechanism"):
        doc += f"### 5.3 Authentication & Authorization\n\n{api['auth_mechanism']}\n\n"

    if api.get("response_format"):
        doc += f"### 5.4 Response Format & Error Handling\n\n{api['response_format']}\n\n"

    # Sequence Flows (only if data exists)
    if seq and seq.get("flows"):
        doc += """---

## 6. Sequence Flows

"""
        flows = seq.get("flows", [])
        for i, flow in enumerate(flows):
            if flow.get("name"):
                doc += f"### 6.{i+1} {flow['name']}\n\n"
                if flow.get("actors"):
                    doc += f"**Participants:** {flow['actors']}\n\n"

                doc += _generate_sequence_diagram(flow)

                if flow.get("steps"):
                    doc += f"**Detailed Steps:**\n\n{flow['steps']}\n\n"

                if flow.get("alt"):
                    doc += f"**Alternative/Error Paths:**\n\n{flow['alt']}\n\n"

    # Error Handling (only if data exists)
    if err and any(err.values()):
        doc += """---

## 7. Error Handling & Logging

"""
        if err.get("error_strategy"):
            doc += f"### 7.1 Error Handling Strategy\n\n{err['error_strategy']}\n\n"

        if err.get("logging_strategy"):
            doc += f"### 7.2 Logging Strategy\n\n{err['logging_strategy']}\n\n"

        if err.get("monitoring"):
            doc += f"### 7.3 Monitoring & Alerting\n\n{err['monitoring']}\n\n"

    # Deployment (only if data exists)
    if dep and any(dep.values()):
        doc += """---

## 8. Deployment Architecture

"""
        if dep.get("deploy_environment"):
            doc += f"### 8.1 Deployment Environment\n\n{dep['deploy_environment']}\n\n"

        if dep.get("infrastructure"):
            doc += f"### 8.2 Infrastructure Components\n\n{dep['infrastructure']}\n\n"

            doc += "### 8.3 Deployment Diagram\n\n"
            doc += _generate_deployment_diagram(dep)

        if dep.get("cicd"):
            doc += f"### 8.4 CI/CD Pipeline\n\n{dep['cicd']}\n\n"

        if dep.get("scaling_strategy"):
            doc += f"### 8.5 Scaling Strategy\n\n{dep['scaling_strategy']}\n\n"

    # Appendix
    doc += f"""---

## 9. Appendix

### 9.1 Glossary

| Term | Definition |
|------|-----------|
| SDD | Software Design Document |
| API | Application Programming Interface |
| REST | Representational State Transfer |
| JWT | JSON Web Token |
| CRUD | Create, Read, Update, Delete |
| CI/CD | Continuous Integration / Continuous Deployment |

### 9.2 Revision History

| Version | Date | Author | Description |
|---------|------|--------|-------------|
| 1.0 | {now} | Document Generator | Initial version |

---

*This document was generated by SW Document Genie.*
"""
    return doc


def _generate_architecture_diagram(arch: dict) -> str:
    """Generate Mermaid architecture/flowchart diagram."""
    desc = arch.get("arch_diagram_description", "")
    if not desc:
        return ""

    mermaid = "```mermaid\ngraph TB\n"
    mermaid += "    subgraph System Architecture\n"

    # Parse the description to create nodes and edges
    nodes = set()
    edges = []

    for line in desc.strip().splitlines():
        line = line.strip().lstrip("-* ")
        if not line:
            continue
        if "->" in line:
            parts = line.split("->")
            for j in range(len(parts) - 1):
                src = parts[j].strip().split(",")
                dst = parts[j+1].strip().split(",")
                for s in src:
                    s = s.strip().replace(" ", "_").replace("(", "").replace(")", "")
                    if not s:
                        continue
                    for d in dst:
                        d = d.strip().replace(" ", "_").replace("(", "").replace(")", "")
                        if not d:
                            continue
                        label_s = s.replace("_", " ")
                        label_d = d.replace("_", " ")
                        if s not in nodes:
                            mermaid += f'        {s}["{label_s}"]\n'
                            nodes.add(s)
                        if d not in nodes:
                            mermaid += f'        {d}["{label_d}"]\n'
                            nodes.add(d)
                        edges.append((s, d))

    for s, d in edges:
        mermaid += f"        {s} --> {d}\n"

    mermaid += "    end\n"
    mermaid += "```\n\n"
    return mermaid


def _generate_component_diagram(components: list) -> str:
    """Generate Mermaid component interaction diagram."""
    if not components:
        return ""

    mermaid = "```mermaid\ngraph LR\n"

    valid = [c for c in components if c.get("name")]
    for c in valid:
        name = c["name"].replace(" ", "_")
        label = c["name"]
        mermaid += f'    {name}["{label}"]\n'

    # Add dependency edges
    for c in valid:
        src = c["name"].replace(" ", "_")
        deps = c.get("dependencies", "")
        if deps:
            for dep in deps.split(","):
                dep = dep.strip().replace(" ", "_")
                # Check if this dependency matches a component name
                for other in valid:
                    other_name = other["name"].replace(" ", "_")
                    if dep.lower() == other_name.lower() or dep.lower() in other_name.lower():
                        mermaid += f"    {src} --> {other_name}\n"

    mermaid += "```\n\n"
    return mermaid


def _generate_class_diagram(classes: list) -> str:
    """Generate Mermaid class diagram."""
    if not classes:
        return ""

    mermaid = "```mermaid\nclassDiagram\n"

    for c in classes:
        if not c.get("name"):
            continue
        cls_name = c["name"].replace(" ", "")
        mermaid += f"    class {cls_name} {{\n"

        # Parse attributes
        for line in c.get("attributes", "").splitlines():
            line = line.strip().lstrip("-+#* ")
            if line and ":" in line:
                parts = line.split(":", 1)
                attr_name = parts[0].strip()
                attr_type = parts[1].strip().split()[0] if parts[1].strip() else "string"
                attr_type = attr_type.replace("(", "").replace(")", "").replace(",", "")
                mermaid += f"        +{attr_type} {attr_name}\n"
            elif line:
                mermaid += f"        +string {line.split()[0]}\n"

        # Parse methods
        for line in c.get("methods", "").splitlines():
            line = line.strip().lstrip("-+#* ")
            if line:
                if "(" in line:
                    mermaid += f"        +{line}\n"
                elif ":" in line:
                    parts = line.split(":", 1)
                    mermaid += f"        +{parts[0].strip()}()\n"
                else:
                    mermaid += f"        +{line}()\n"

        mermaid += "    }\n"

    # Parse relationships
    for c in classes:
        if not c.get("name") or not c.get("relationships"):
            continue
        cls_name = c["name"].replace(" ", "")
        for line in c.get("relationships", "").splitlines():
            line = line.strip().lstrip("-* ")
            if "1:N" in line or "1:n" in line or "one-to-many" in line.lower():
                # Find the related class
                for other in classes:
                    if other.get("name") and other["name"] != c["name"]:
                        other_name = other["name"].replace(" ", "")
                        if other_name.lower() in line.lower():
                            mermaid += f'    {cls_name} "1" --> "*" {other_name}\n'
                            break
            elif "1:1" in line or "one-to-one" in line.lower():
                for other in classes:
                    if other.get("name") and other["name"] != c["name"]:
                        other_name = other["name"].replace(" ", "")
                        if other_name.lower() in line.lower():
                            mermaid += f'    {cls_name} "1" --> "1" {other_name}\n'
                            break
            elif "inherit" in line.lower() or "extends" in line.lower():
                for other in classes:
                    if other.get("name") and other["name"] != c["name"]:
                        other_name = other["name"].replace(" ", "")
                        if other_name.lower() in line.lower():
                            mermaid += f"    {other_name} <|-- {cls_name}\n"
                            break

    mermaid += "```\n\n"
    return mermaid


def _generate_er_diagram_from_schema(dd: dict) -> str:
    """Generate ER diagram from schema definition."""
    schema = dd.get("schema_definition", "")
    if not schema:
        return ""

    mermaid = "```mermaid\nerDiagram\n"

    # Simple parsing - look for table names and columns
    current_table = None
    tables = {}

    for line in schema.splitlines():
        line = line.strip()
        lower = line.lower()

        # Detect table/entity definitions
        if lower.startswith("create table") or lower.startswith("table:") or lower.startswith("table "):
            parts = line.split()
            for j, p in enumerate(parts):
                if p.lower() in ("table", "table:"):
                    if j + 1 < len(parts):
                        current_table = parts[j+1].strip("(;:").replace('"', '').replace("'", "")
                        tables[current_table] = []
                    break
        elif ":" in line and current_table and not line.startswith("-") and not line.startswith("CREATE"):
            # Might be an attribute line like "- id: UUID PK"
            attr_line = line.lstrip("-* ")
            if ":" in attr_line:
                attr_name = attr_line.split(":")[0].strip()
                attr_type = attr_line.split(":")[1].strip().split()[0] if attr_line.split(":")[1].strip() else "string"
                tables[current_table].append((attr_name, attr_type))
        elif current_table and (line.startswith("-") or line.startswith("*")):
            attr_line = line.lstrip("-* ").strip()
            if ":" in attr_line:
                attr_name = attr_line.split(":")[0].strip()
                attr_type = attr_line.split(":")[1].strip().split()[0] if attr_line.split(":")[1].strip() else "string"
                tables[current_table].append((attr_name, attr_type))
            elif attr_line and not attr_line.startswith("(") and not attr_line.startswith("INDEX"):
                tables[current_table].append((attr_line.split()[0], "string"))

    for table, attrs in tables.items():
        mermaid += f"    {table} {{\n"
        for attr_name, attr_type in attrs:
            clean_type = attr_type.replace("(", "").replace(")", "").replace(",", "").lower()
            if "uuid" in clean_type:
                clean_type = "uuid"
            elif "varchar" in clean_type or "text" in clean_type or "char" in clean_type:
                clean_type = "string"
            elif "int" in clean_type:
                clean_type = "int"
            elif "decimal" in clean_type or "float" in clean_type or "numeric" in clean_type:
                clean_type = "decimal"
            elif "bool" in clean_type:
                clean_type = "boolean"
            elif "timestamp" in clean_type or "date" in clean_type:
                clean_type = "datetime"
            elif "enum" in clean_type:
                clean_type = "enum"
            else:
                clean_type = "string"
            mermaid += f"        {clean_type} {attr_name}\n"
        mermaid += "    }\n"

    mermaid += "```\n\n"
    return mermaid


def _generate_sequence_diagram(flow: dict) -> str:
    """Generate Mermaid sequence diagram from flow data."""
    actors_str = flow.get("actors", "")
    steps = flow.get("steps", "")

    if not actors_str or not steps:
        return ""

    actors = [a.strip().replace(" ", "_") for a in actors_str.split(",")]

    mermaid = "```mermaid\nsequenceDiagram\n"

    for actor in actors:
        label = actor.replace("_", " ")
        if "client" in actor.lower() or "user" in actor.lower() or "browser" in actor.lower():
            mermaid += f"    actor {actor} as {label}\n"
        else:
            mermaid += f"    participant {actor} as {label}\n"

    mermaid += "\n"

    for line in steps.strip().splitlines():
        line = line.strip()
        if not line:
            continue

        # Remove numbering
        text = line.lstrip("0123456789.)-] ").strip()
        if not text:
            continue

        # Try to parse "Source -> Target: message" format
        if "->" in text:
            parts = text.split("->", 1)
            src = parts[0].strip().replace(" ", "_")
            rest = parts[1].strip()
            if ":" in rest:
                dst_parts = rest.split(":", 1)
                dst = dst_parts[0].strip().replace(" ", "_")
                msg = dst_parts[1].strip().replace('"', "'")
            else:
                dst = rest.replace(" ", "_")
                msg = ""

            # Find closest matching actor
            src_match = _find_actor(src, actors)
            dst_match = _find_actor(dst, actors)

            if src_match and dst_match:
                if msg:
                    mermaid += f"    {src_match}->>{dst_match}: {msg}\n"
                else:
                    mermaid += f"    {src_match}->>{dst_match}: {text}\n"
            else:
                mermaid += f"    Note over {actors[0]}: {text.replace(chr(34), chr(39))}\n"
        else:
            # Generic note
            if len(actors) >= 2:
                mermaid += f"    Note over {actors[0]},{actors[-1]}: {text.replace(chr(34), chr(39))}\n"

    mermaid += "```\n\n"
    return mermaid


def _find_actor(name: str, actors: list) -> str:
    """Find the best matching actor name."""
    name_lower = name.lower().replace("_", "")
    for actor in actors:
        actor_lower = actor.lower().replace("_", "")
        if name_lower == actor_lower or name_lower in actor_lower or actor_lower in name_lower:
            return actor
    return ""


def _generate_deployment_diagram(dep: dict) -> str:
    """Generate Mermaid deployment diagram."""
    infra = dep.get("infrastructure", "")
    if not infra:
        return ""

    mermaid = "```mermaid\ngraph TB\n"
    mermaid += "    subgraph Production Environment\n"

    nodes = []
    for line in infra.strip().splitlines():
        line = line.strip().lstrip("-* ")
        if not line or line.startswith("#"):
            continue
        if ":" in line:
            parts = line.split(":", 1)
            name = parts[0].strip().replace(" ", "_").replace("/", "_")
            desc = parts[1].strip()
            label = f"{parts[0].strip()}: {desc[:40]}"
            node_id = name.replace("-", "_").replace(".", "_")
            mermaid += f'        {node_id}["{label}"]\n'
            nodes.append(node_id)

    # Simple connections between consecutive infrastructure nodes
    for j in range(len(nodes) - 1):
        mermaid += f"        {nodes[j]} --> {nodes[j+1]}\n"

    mermaid += "    end\n"
    mermaid += "```\n\n"
    return mermaid
