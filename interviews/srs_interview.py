"""SRS (Software Requirements Specification) interview flow."""
import streamlit as st
from utils.state import save_step_data, get_step_data, next_step, prev_step

SRS_STEPS = [
    "Project Overview",
    "Stakeholders & Users",
    "Functional Requirements",
    "Non-Functional Requirements",
    "External Interfaces",
    "Data Requirements",
    "Use Cases",
    "Constraints & Assumptions",
    "Review & Generate",
]


def render_progress():
    """Render interview progress bar and step indicators."""
    current = st.session_state.current_step
    total = len(SRS_STEPS)
    st.progress(current / (total - 1) if total > 1 else 0)

    cols = st.columns(total)
    for i, (col, step_name) in enumerate(zip(cols, SRS_STEPS)):
        with col:
            if i < current:
                st.markdown(f"<div style='text-align:center;font-size:11px;color:#4CAF50;'>&#10003;</div>", unsafe_allow_html=True)
            elif i == current:
                st.markdown(f"<div style='text-align:center;font-size:11px;color:#1976D2;font-weight:bold;'>&#9679;</div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div style='text-align:center;font-size:11px;color:#ccc;'>&#9675;</div>", unsafe_allow_html=True)


def step_project_overview():
    """Step 1: Gather project overview information."""
    st.subheader("1. Project Overview")
    st.info(
        "**What we need:** Basic information about your software project. "
        "This forms the foundation of the entire SRS document."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Example Project Names:**
- `SmartInventory` - Inventory Management System
- `HealthTrack Pro` - Patient Health Monitoring Platform
- `EduConnect` - Online Learning Management System

**Tips for a good project description:**
- Be specific about what the software does
- Mention the core problem it solves
- Keep it to 2-3 sentences
        """)

    saved = get_step_data("project_overview")

    project_name = st.text_input(
        "Project Name *",
        value=saved.get("project_name", ""),
        placeholder="e.g., SmartInventory",
    )

    project_description = st.text_area(
        "Project Description *",
        value=saved.get("project_description", ""),
        placeholder="e.g., A web-based inventory management system that enables small businesses to track stock levels, manage orders, and generate reports in real-time.",
        height=100,
    )

    project_purpose = st.text_area(
        "Purpose & Goals *",
        value=saved.get("project_purpose", ""),
        placeholder="e.g., The purpose is to replace manual spreadsheet-based inventory tracking with an automated system that reduces human error by 90% and saves 5 hours of manual work per week.",
        height=100,
    )

    project_scope = st.text_area(
        "Project Scope *",
        value=saved.get("project_scope", ""),
        placeholder="e.g., The system will cover inventory tracking, order management, and reporting. It will NOT cover accounting, payroll, or CRM functionality.",
        height=100,
    )

    tech_stack = st.text_area(
        "Preferred Technology Stack (optional)",
        value=saved.get("tech_stack", ""),
        placeholder="e.g., Frontend: React + TypeScript, Backend: FastAPI (Python), Database: PostgreSQL, Deployment: Docker + AWS",
        height=80,
    )

    col1, col2 = st.columns([1, 1])
    with col2:
        if st.button("Next  \u2192", key="overview_next", use_container_width=True):
            if not project_name or not project_description or not project_purpose or not project_scope:
                st.error("Please fill in all required fields (marked with *).")
            else:
                save_step_data("project_overview", {
                    "project_name": project_name,
                    "project_description": project_description,
                    "project_purpose": project_purpose,
                    "project_scope": project_scope,
                    "tech_stack": tech_stack,
                })
                next_step()
                st.rerun()


def step_stakeholders():
    """Step 2: Identify stakeholders and users."""
    st.subheader("2. Stakeholders & Users")
    st.info(
        "**What we need:** Identify who will use, manage, and benefit from this software. "
        "Understanding users helps define the right features."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Common Stakeholder Types:**
| Type | Example | Role |
|------|---------|------|
| End User | Store clerk | Daily usage of the system |
| Admin | Store manager | System configuration, reports |
| System Admin | IT team | Deployment, maintenance |
| Business Owner | CEO/CTO | Strategic decisions |
| External System | Payment gateway | Integration partner |

**User Persona Example:**
- **Name:** Store Manager Kim
- **Role:** Admin user
- **Technical Level:** Intermediate
- **Primary Goal:** Generate weekly inventory reports
- **Pain Point:** Manually tracking 500+ items in spreadsheets
        """)

    saved = get_step_data("stakeholders")

    st.markdown("#### User Types")
    st.caption("Define each type of user who will interact with the system.")

    num_users = st.number_input(
        "How many user types?",
        min_value=1, max_value=10,
        value=saved.get("num_users", 2),
        key="srs_num_users",
    )

    user_types = []
    for i in range(int(num_users)):
        with st.expander(f"User Type {i+1}", expanded=(i == 0)):
            existing = saved.get("user_types", [{}] * 10)
            existing_item = existing[i] if i < len(existing) else {}

            name = st.text_input(
                f"User Type Name *",
                value=existing_item.get("name", ""),
                placeholder="e.g., Admin, End User, Guest",
                key=f"user_name_{i}",
            )
            description = st.text_area(
                f"Description & Responsibilities",
                value=existing_item.get("description", ""),
                placeholder="e.g., Manages all system settings, user accounts, and generates reports.",
                key=f"user_desc_{i}",
                height=70,
            )
            tech_level = st.select_slider(
                f"Technical Level",
                options=["Beginner", "Intermediate", "Advanced", "Expert"],
                value=existing_item.get("tech_level", "Intermediate"),
                key=f"user_tech_{i}",
            )
            user_types.append({
                "name": name,
                "description": description,
                "tech_level": tech_level,
            })

    st.markdown("#### Key Stakeholders")
    stakeholders = st.text_area(
        "List key stakeholders and their interests",
        value=saved.get("stakeholders", ""),
        placeholder="e.g.,\n- Product Owner: Defines feature priorities\n- Development Team: Implements the system\n- QA Team: Validates requirements are met\n- End Users: Provide feedback on usability",
        height=120,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="stake_prev", use_container_width=True):
            save_step_data("stakeholders", {
                "num_users": int(num_users), "user_types": user_types, "stakeholders": stakeholders
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="stake_next", use_container_width=True):
            if not user_types[0].get("name"):
                st.error("Please define at least one user type.")
            else:
                save_step_data("stakeholders", {
                    "num_users": int(num_users), "user_types": user_types, "stakeholders": stakeholders
                })
                next_step()
                st.rerun()


def step_functional_requirements():
    """Step 3: Define functional requirements."""
    st.subheader("3. Functional Requirements")
    st.info(
        "**What we need:** Specific features and functions the system must provide. "
        "Be as detailed as possible - these become the development specification."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**How to write good functional requirements:**
- Use the format: "The system **shall** [action] [object] [condition]"
- Each requirement should be testable
- Assign a unique ID and priority

**Example Requirements:**

| ID | Requirement | Priority |
|----|------------|----------|
| FR-001 | The system shall allow users to register with email and password | High |
| FR-002 | The system shall send email verification within 30 seconds of registration | High |
| FR-003 | The system shall display real-time inventory levels on the dashboard | High |
| FR-004 | The system shall generate PDF reports for selected date ranges | Medium |
| FR-005 | The system shall support bulk import of inventory data via CSV | Low |

**Feature Categories to consider:**
- Authentication & Authorization
- Core Business Logic
- Data Management (CRUD operations)
- Reporting & Analytics
- Notifications & Alerts
- Search & Filtering
- Import/Export
- Admin Functions
        """)

    saved = get_step_data("functional_requirements")

    st.markdown("#### Feature Categories")
    st.caption("Group your requirements by feature category for clarity.")

    num_categories = st.number_input(
        "How many feature categories?",
        min_value=1, max_value=15,
        value=saved.get("num_categories", 3),
        key="srs_num_categories",
    )

    categories = []
    for i in range(int(num_categories)):
        with st.expander(f"Category {i+1}", expanded=(i == 0)):
            existing = saved.get("categories", [{}] * 15)
            existing_item = existing[i] if i < len(existing) else {}

            cat_name = st.text_input(
                "Category Name *",
                value=existing_item.get("name", ""),
                placeholder="e.g., User Authentication, Inventory Management",
                key=f"cat_name_{i}",
            )

            requirements_text = st.text_area(
                "Requirements (one per line, use format: [Priority] Description) *",
                value=existing_item.get("requirements", ""),
                placeholder="e.g.,\n[High] The system shall allow users to log in with email/password\n[High] The system shall support password reset via email\n[Medium] The system shall support OAuth login (Google, GitHub)\n[Low] The system shall show login history",
                height=150,
                key=f"cat_reqs_{i}",
            )
            categories.append({
                "name": cat_name,
                "requirements": requirements_text,
            })

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="func_prev", use_container_width=True):
            save_step_data("functional_requirements", {
                "num_categories": int(num_categories), "categories": categories
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="func_next", use_container_width=True):
            if not categories[0].get("name") or not categories[0].get("requirements"):
                st.error("Please define at least one category with requirements.")
            else:
                save_step_data("functional_requirements", {
                    "num_categories": int(num_categories), "categories": categories
                })
                next_step()
                st.rerun()


def step_nonfunctional_requirements():
    """Step 4: Define non-functional requirements."""
    st.subheader("4. Non-Functional Requirements")
    st.info(
        "**What we need:** Quality attributes and constraints that define HOW the system "
        "should behave (not WHAT it does)."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Key NFR Categories:**

| Category | Example Requirement |
|----------|-------------------|
| Performance | Page load time < 2 seconds for 95% of requests |
| Scalability | Support 10,000 concurrent users |
| Availability | 99.9% uptime (8.76 hours downtime/year) |
| Security | All data encrypted at rest (AES-256) and in transit (TLS 1.3) |
| Usability | New users can complete core task within 5 minutes without training |
| Maintainability | Code coverage > 80%, documented APIs |
| Compatibility | Support Chrome, Firefox, Safari (latest 2 versions) |
| Localization | Support Korean and English languages |
        """)

    saved = get_step_data("nonfunctional_requirements")

    performance = st.text_area(
        "Performance Requirements",
        value=saved.get("performance", ""),
        placeholder="e.g.,\n- API response time < 500ms for 95th percentile\n- Page load time < 2 seconds\n- Support 1,000 concurrent users\n- Database queries < 100ms",
        height=100,
    )

    security = st.text_area(
        "Security Requirements",
        value=saved.get("security", ""),
        placeholder="e.g.,\n- All passwords hashed with bcrypt (min 12 rounds)\n- JWT token expiry: 1 hour (access), 7 days (refresh)\n- Rate limiting: 100 requests/minute per user\n- Input validation on all user inputs (XSS, SQL injection prevention)",
        height=100,
    )

    availability = st.text_area(
        "Availability & Reliability",
        value=saved.get("availability", ""),
        placeholder="e.g.,\n- 99.9% uptime SLA\n- Auto-recovery from crashes within 30 seconds\n- Daily automated backups with 30-day retention\n- Zero data loss guarantee (RPO = 0)",
        height=100,
    )

    scalability = st.text_area(
        "Scalability Requirements",
        value=saved.get("scalability", ""),
        placeholder="e.g.,\n- Horizontal scaling via container orchestration\n- Support growth from 100 to 100,000 users\n- Database sharding strategy for data > 1TB",
        height=80,
    )

    usability = st.text_area(
        "Usability Requirements",
        value=saved.get("usability", ""),
        placeholder="e.g.,\n- Responsive design (mobile, tablet, desktop)\n- WCAG 2.1 AA accessibility compliance\n- Support for screen readers\n- Maximum 3 clicks to reach any feature",
        height=80,
    )

    compatibility = st.text_area(
        "Compatibility & Other NFRs",
        value=saved.get("compatibility", ""),
        placeholder="e.g.,\n- Browser support: Chrome 90+, Firefox 88+, Safari 14+\n- API versioning for backward compatibility\n- Multi-language support (i18n)\n- GDPR compliance for EU users",
        height=80,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="nfr_prev", use_container_width=True):
            save_step_data("nonfunctional_requirements", {
                "performance": performance, "security": security,
                "availability": availability, "scalability": scalability,
                "usability": usability, "compatibility": compatibility,
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="nfr_next", use_container_width=True):
            save_step_data("nonfunctional_requirements", {
                "performance": performance, "security": security,
                "availability": availability, "scalability": scalability,
                "usability": usability, "compatibility": compatibility,
            })
            next_step()
            st.rerun()


def step_external_interfaces():
    """Step 5: Define external interfaces."""
    st.subheader("5. External Interfaces")
    st.info(
        "**What we need:** All external systems, APIs, and interfaces this software "
        "will interact with."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Interface Types:**

1. **User Interfaces (UI)**
   - Web dashboard (React SPA)
   - Mobile app (React Native)
   - Admin panel

2. **Hardware Interfaces**
   - Barcode scanner integration
   - Receipt printer

3. **Software Interfaces**
   - Payment gateway (Stripe API v3)
   - Email service (SendGrid)
   - Cloud storage (AWS S3)
   - Database (PostgreSQL 15)

4. **Communication Interfaces**
   - REST API (JSON over HTTPS)
   - WebSocket for real-time updates
   - SMTP for email notifications
        """)

    saved = get_step_data("external_interfaces")

    user_interfaces = st.text_area(
        "User Interfaces",
        value=saved.get("user_interfaces", ""),
        placeholder="e.g.,\n- Web application: Responsive SPA with dashboard, forms, reports\n- Admin panel: Separate admin interface for system management\n- Mobile: Progressive Web App (PWA) for mobile access",
        height=100,
    )

    software_interfaces = st.text_area(
        "Software / API Interfaces",
        value=saved.get("software_interfaces", ""),
        placeholder="e.g.,\n- Stripe API v3: Payment processing\n- SendGrid API: Transactional emails\n- AWS S3: File storage\n- Redis: Caching layer\n- PostgreSQL 15: Primary database",
        height=120,
    )

    hardware_interfaces = st.text_area(
        "Hardware Interfaces (if any)",
        value=saved.get("hardware_interfaces", ""),
        placeholder="e.g.,\n- Barcode scanner: USB HID interface\n- Thermal printer: ESC/POS protocol",
        height=80,
    )

    communication_interfaces = st.text_area(
        "Communication Interfaces",
        value=saved.get("communication_interfaces", ""),
        placeholder="e.g.,\n- REST API: JSON over HTTPS (TLS 1.3)\n- WebSocket: Real-time notifications\n- gRPC: Internal microservice communication\n- MQTT: IoT device communication",
        height=100,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="ext_prev", use_container_width=True):
            save_step_data("external_interfaces", {
                "user_interfaces": user_interfaces,
                "software_interfaces": software_interfaces,
                "hardware_interfaces": hardware_interfaces,
                "communication_interfaces": communication_interfaces,
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="ext_next", use_container_width=True):
            save_step_data("external_interfaces", {
                "user_interfaces": user_interfaces,
                "software_interfaces": software_interfaces,
                "hardware_interfaces": hardware_interfaces,
                "communication_interfaces": communication_interfaces,
            })
            next_step()
            st.rerun()


def step_data_requirements():
    """Step 6: Define data requirements."""
    st.subheader("6. Data Requirements")
    st.info(
        "**What we need:** Define the data your system will manage - entities, "
        "relationships, and storage requirements."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Example Data Entities:**

```
Entity: User
- id: UUID (PK)
- email: VARCHAR(255) UNIQUE NOT NULL
- password_hash: VARCHAR(255) NOT NULL
- name: VARCHAR(100) NOT NULL
- role: ENUM('admin', 'user', 'guest')
- created_at: TIMESTAMP
- updated_at: TIMESTAMP

Entity: Product
- id: UUID (PK)
- name: VARCHAR(200) NOT NULL
- sku: VARCHAR(50) UNIQUE
- price: DECIMAL(10,2)
- quantity: INTEGER DEFAULT 0
- category_id: UUID (FK -> Category)
```

**Relationships:**
- User (1) -> Orders (N)
- Order (1) -> OrderItems (N)
- Product (1) -> OrderItems (N)
- Category (1) -> Products (N)
        """)

    saved = get_step_data("data_requirements")

    data_entities = st.text_area(
        "Data Entities & Attributes *",
        value=saved.get("data_entities", ""),
        placeholder="Define your main data entities and their key attributes:\n\ne.g.,\nUser: id, email, password_hash, name, role, created_at\nProduct: id, name, sku, price, quantity, category_id\nOrder: id, user_id, status, total_amount, created_at\nOrderItem: id, order_id, product_id, quantity, unit_price",
        height=180,
    )

    data_relationships = st.text_area(
        "Data Relationships",
        value=saved.get("data_relationships", ""),
        placeholder="e.g.,\n- User 1:N Orders (one user has many orders)\n- Order 1:N OrderItems\n- Product 1:N OrderItems\n- Category 1:N Products",
        height=100,
    )

    data_storage = st.text_area(
        "Data Storage & Retention Policies",
        value=saved.get("data_storage", ""),
        placeholder="e.g.,\n- Primary storage: PostgreSQL (relational data)\n- Cache: Redis (session data, frequently accessed queries)\n- File storage: AWS S3 (uploaded files, images)\n- Log retention: 90 days\n- Backup: Daily full backup, hourly incremental",
        height=100,
    )

    data_migration = st.text_area(
        "Data Migration Requirements (if any)",
        value=saved.get("data_migration", ""),
        placeholder="e.g.,\n- Migrate existing data from Excel spreadsheets\n- Import legacy system data via CSV\n- Expected initial data volume: ~10,000 products, ~500 users",
        height=80,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="data_prev", use_container_width=True):
            save_step_data("data_requirements", {
                "data_entities": data_entities,
                "data_relationships": data_relationships,
                "data_storage": data_storage,
                "data_migration": data_migration,
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="data_next", use_container_width=True):
            save_step_data("data_requirements", {
                "data_entities": data_entities,
                "data_relationships": data_relationships,
                "data_storage": data_storage,
                "data_migration": data_migration,
            })
            next_step()
            st.rerun()


def step_use_cases():
    """Step 7: Define use cases."""
    st.subheader("7. Use Cases")
    st.info(
        "**What we need:** Detailed use case scenarios that describe how users "
        "interact with the system. These are critical for development."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Use Case Template:**

| Field | Description |
|-------|-------------|
| **UC-ID** | Unique identifier (e.g., UC-001) |
| **Title** | Short descriptive name |
| **Actor** | Who initiates the use case |
| **Precondition** | What must be true before |
| **Main Flow** | Step-by-step normal path |
| **Alternative Flow** | Variations from the main flow |
| **Exception Flow** | Error handling paths |
| **Postcondition** | What is true after success |

**Example Use Case:**

**UC-001: User Registration**
- **Actor:** New User
- **Precondition:** User has a valid email address
- **Main Flow:**
  1. User clicks "Sign Up" button
  2. System displays registration form
  3. User enters email, password, and name
  4. System validates input
  5. System creates account and sends verification email
  6. User clicks verification link
  7. System activates the account
- **Alternative Flow:**
  - 3a. User selects "Sign up with Google" -> OAuth flow
- **Exception Flow:**
  - 4a. Email already registered -> Show error message
  - 4b. Password too weak -> Show password requirements
- **Postcondition:** User account is created and verified
        """)

    saved = get_step_data("use_cases")

    num_use_cases = st.number_input(
        "How many use cases to define?",
        min_value=1, max_value=20,
        value=saved.get("num_use_cases", 3),
        key="srs_num_uc",
    )

    use_cases = []
    for i in range(int(num_use_cases)):
        with st.expander(f"Use Case {i+1} (UC-{i+1:03d})", expanded=(i == 0)):
            existing = saved.get("use_cases", [{}] * 20)
            existing_item = existing[i] if i < len(existing) else {}

            title = st.text_input(
                "Use Case Title *",
                value=existing_item.get("title", ""),
                placeholder="e.g., User Login",
                key=f"uc_title_{i}",
            )
            actor = st.text_input(
                "Primary Actor *",
                value=existing_item.get("actor", ""),
                placeholder="e.g., Registered User",
                key=f"uc_actor_{i}",
            )
            precondition = st.text_input(
                "Precondition",
                value=existing_item.get("precondition", ""),
                placeholder="e.g., User has a registered account",
                key=f"uc_pre_{i}",
            )
            main_flow = st.text_area(
                "Main Flow (step by step) *",
                value=existing_item.get("main_flow", ""),
                placeholder="1. User navigates to login page\n2. User enters email and password\n3. System validates credentials\n4. System creates session and redirects to dashboard",
                height=120,
                key=f"uc_main_{i}",
            )
            alt_flow = st.text_area(
                "Alternative Flow",
                value=existing_item.get("alt_flow", ""),
                placeholder="e.g.,\n2a. User clicks 'Login with Google'\n2b. System redirects to Google OAuth\n2c. System receives token and creates session",
                height=80,
                key=f"uc_alt_{i}",
            )
            exception_flow = st.text_area(
                "Exception Flow",
                value=existing_item.get("exception_flow", ""),
                placeholder="e.g.,\n3a. Invalid credentials -> Show error, increment failed count\n3b. Account locked (5 failed attempts) -> Show lockout message",
                height=80,
                key=f"uc_exc_{i}",
            )
            postcondition = st.text_input(
                "Postcondition",
                value=existing_item.get("postcondition", ""),
                placeholder="e.g., User is authenticated and redirected to dashboard",
                key=f"uc_post_{i}",
            )
            use_cases.append({
                "title": title, "actor": actor, "precondition": precondition,
                "main_flow": main_flow, "alt_flow": alt_flow,
                "exception_flow": exception_flow, "postcondition": postcondition,
            })

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="uc_prev", use_container_width=True):
            save_step_data("use_cases", {
                "num_use_cases": int(num_use_cases), "use_cases": use_cases
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="uc_next", use_container_width=True):
            save_step_data("use_cases", {
                "num_use_cases": int(num_use_cases), "use_cases": use_cases
            })
            next_step()
            st.rerun()


def step_constraints():
    """Step 8: Define constraints and assumptions."""
    st.subheader("8. Constraints & Assumptions")
    st.info(
        "**What we need:** Limitations, constraints, and assumptions that affect the project. "
        "Being explicit about these prevents misunderstandings."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Common Constraints:**
- **Budget:** Development budget limited to $50,000
- **Timeline:** MVP must be delivered within 3 months
- **Technology:** Must use company-approved tech stack
- **Regulatory:** Must comply with GDPR / HIPAA / PCI-DSS
- **Team:** 2 backend + 1 frontend developers available

**Common Assumptions:**
- Users have modern web browsers (Chrome 90+)
- Users have stable internet connection (>5 Mbps)
- Third-party APIs (Stripe, SendGrid) will maintain backward compatibility
- Maximum 10,000 concurrent users in the first year
- Server environment: Linux-based cloud infrastructure

**Dependencies:**
- Payment processing depends on Stripe API availability
- Email notifications depend on SendGrid service
- Authentication depends on OAuth provider uptime
        """)

    saved = get_step_data("constraints")

    constraints = st.text_area(
        "Constraints",
        value=saved.get("constraints", ""),
        placeholder="e.g.,\n- Must be deployed on AWS infrastructure\n- Must use PostgreSQL as the primary database\n- Must comply with GDPR regulations\n- Development team limited to 3 developers\n- MVP deadline: 3 months",
        height=120,
    )

    assumptions = st.text_area(
        "Assumptions",
        value=saved.get("assumptions", ""),
        placeholder="e.g.,\n- Users have modern browsers with JavaScript enabled\n- Users have stable internet connection\n- Third-party services (Stripe, AWS) maintain 99.9% uptime\n- Initial user base: < 1,000 users",
        height=120,
    )

    dependencies = st.text_area(
        "Dependencies",
        value=saved.get("dependencies", ""),
        placeholder="e.g.,\n- Stripe API for payment processing\n- SendGrid for email delivery\n- AWS S3 for file storage\n- Google OAuth for social login",
        height=100,
    )

    risks = st.text_area(
        "Known Risks",
        value=saved.get("risks", ""),
        placeholder="e.g.,\n- Third-party API rate limits may affect peak usage\n- Data migration from legacy system may encounter format issues\n- Browser compatibility issues with older versions",
        height=100,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="const_prev", use_container_width=True):
            save_step_data("constraints", {
                "constraints": constraints, "assumptions": assumptions,
                "dependencies": dependencies, "risks": risks,
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192  Review", key="const_next", use_container_width=True):
            save_step_data("constraints", {
                "constraints": constraints, "assumptions": assumptions,
                "dependencies": dependencies, "risks": risks,
            })
            next_step()
            st.rerun()


def step_review():
    """Step 9: Review all entered data before generation."""
    st.subheader("9. Review & Generate")
    st.success("You've completed all interview steps! Review your answers below.")

    data = st.session_state.interview_data

    # Project Overview
    overview = data.get("project_overview", {})
    with st.expander("1. Project Overview", expanded=True):
        st.markdown(f"**Project Name:** {overview.get('project_name', 'N/A')}")
        st.markdown(f"**Description:** {overview.get('project_description', 'N/A')}")
        st.markdown(f"**Purpose:** {overview.get('project_purpose', 'N/A')}")
        st.markdown(f"**Scope:** {overview.get('project_scope', 'N/A')}")
        if overview.get("tech_stack"):
            st.markdown(f"**Tech Stack:** {overview.get('tech_stack')}")

    # Stakeholders
    stake = data.get("stakeholders", {})
    with st.expander("2. Stakeholders & Users"):
        for ut in stake.get("user_types", []):
            if ut.get("name"):
                st.markdown(f"- **{ut['name']}** ({ut.get('tech_level', '')}) - {ut.get('description', '')}")
        if stake.get("stakeholders"):
            st.markdown(f"\n**Key Stakeholders:**\n{stake['stakeholders']}")

    # Functional Requirements
    func = data.get("functional_requirements", {})
    with st.expander("3. Functional Requirements"):
        for cat in func.get("categories", []):
            if cat.get("name"):
                st.markdown(f"**{cat['name']}:**")
                st.markdown(cat.get("requirements", ""))

    # Non-Functional Requirements
    nfr = data.get("nonfunctional_requirements", {})
    with st.expander("4. Non-Functional Requirements"):
        for key, label in [("performance", "Performance"), ("security", "Security"),
                           ("availability", "Availability"), ("scalability", "Scalability"),
                           ("usability", "Usability"), ("compatibility", "Compatibility")]:
            val = nfr.get(key, "")
            if val:
                st.markdown(f"**{label}:**\n{val}")

    # External Interfaces
    ext = data.get("external_interfaces", {})
    with st.expander("5. External Interfaces"):
        for key, label in [("user_interfaces", "User Interfaces"),
                           ("software_interfaces", "Software Interfaces"),
                           ("hardware_interfaces", "Hardware Interfaces"),
                           ("communication_interfaces", "Communication Interfaces")]:
            val = ext.get(key, "")
            if val:
                st.markdown(f"**{label}:**\n{val}")

    # Data Requirements
    dreq = data.get("data_requirements", {})
    with st.expander("6. Data Requirements"):
        if dreq.get("data_entities"):
            st.markdown(f"**Entities:**\n{dreq['data_entities']}")
        if dreq.get("data_relationships"):
            st.markdown(f"**Relationships:**\n{dreq['data_relationships']}")

    # Use Cases
    uc = data.get("use_cases", {})
    with st.expander("7. Use Cases"):
        for case in uc.get("use_cases", []):
            if case.get("title"):
                st.markdown(f"**{case['title']}** (Actor: {case.get('actor', 'N/A')})")

    # Constraints
    const = data.get("constraints", {})
    with st.expander("8. Constraints & Assumptions"):
        if const.get("constraints"):
            st.markdown(f"**Constraints:**\n{const['constraints']}")
        if const.get("assumptions"):
            st.markdown(f"**Assumptions:**\n{const['assumptions']}")

    st.divider()

    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("\u2190  Previous", key="review_prev", use_container_width=True):
            prev_step()
            st.rerun()
    with col2:
        edit_step = st.selectbox(
            "Jump to step:",
            options=list(range(len(SRS_STEPS) - 1)),
            format_func=lambda x: SRS_STEPS[x],
            key="review_jump",
        )
        if st.button("Go to Step", key="review_goto", use_container_width=True):
            from utils.state import go_to_step
            go_to_step(edit_step)
            st.rerun()
    with col3:
        if st.button("Generate SRS Document", key="review_gen", type="primary", use_container_width=True):
            st.session_state.interview_complete = True
            st.rerun()


# Step dispatcher
SRS_STEP_FUNCTIONS = [
    step_project_overview,
    step_stakeholders,
    step_functional_requirements,
    step_nonfunctional_requirements,
    step_external_interfaces,
    step_data_requirements,
    step_use_cases,
    step_constraints,
    step_review,
]


def render_srs_interview():
    """Main entry point for SRS interview."""
    render_progress()
    st.divider()

    current = st.session_state.current_step
    if current < len(SRS_STEP_FUNCTIONS):
        SRS_STEP_FUNCTIONS[current]()
    else:
        st.session_state.interview_complete = True
        st.rerun()
