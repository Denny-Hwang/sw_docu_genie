"""SDD (Software Design Document) interview flow."""
import streamlit as st
from utils.state import save_step_data, get_step_data, next_step, prev_step

SDD_STEPS = [
    "Architecture Overview",
    "Component Design",
    "Class Design",
    "Data Design",
    "API/Interface Design",
    "Sequence Flows",
    "Error Handling & Logging",
    "Deployment Architecture",
    "Review & Generate",
]


def render_progress():
    """Render interview progress bar."""
    current = st.session_state.current_step
    total = len(SDD_STEPS)
    st.progress(current / (total - 1) if total > 1 else 0)

    cols = st.columns(total)
    for i, (col, step_name) in enumerate(zip(cols, SDD_STEPS)):
        with col:
            if i < current:
                st.markdown(f"<div style='text-align:center;font-size:11px;color:#4CAF50;'>&#10003;</div>", unsafe_allow_html=True)
            elif i == current:
                st.markdown(f"<div style='text-align:center;font-size:11px;color:#1976D2;font-weight:bold;'>&#9679;</div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div style='text-align:center;font-size:11px;color:#ccc;'>&#9675;</div>", unsafe_allow_html=True)


def step_architecture():
    """Step 1: Architecture overview."""
    st.subheader("1. Architecture Overview")
    st.info(
        "**What we need:** The high-level architecture pattern and technology decisions "
        "for your system."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Common Architecture Patterns:**

| Pattern | Best For | Example |
|---------|----------|---------|
| **Monolithic** | Small-medium apps, MVPs | Single Django/Rails app |
| **Microservices** | Large-scale, independent teams | Netflix, Uber |
| **Layered (N-Tier)** | Enterprise applications | 3-tier: Presentation, Business, Data |
| **Event-Driven** | Real-time, async processing | Order processing, IoT |
| **Serverless** | Variable workloads, cost optimization | AWS Lambda functions |
| **MVC/MVVM** | Web/mobile applications | React + Express |
| **Hexagonal** | Domain-driven, testable | Clean Architecture |

**Example Architecture Description:**
> The system follows a 3-tier layered architecture with a React SPA frontend,
> FastAPI backend, and PostgreSQL database. The backend is structured using
> Clean Architecture principles with separate layers for API routes, business
> logic (services), and data access (repositories).
        """)

    saved = get_step_data("architecture")

    arch_pattern = st.selectbox(
        "Primary Architecture Pattern *",
        options=[
            "-- Select --",
            "Monolithic",
            "Microservices",
            "Layered (N-Tier)",
            "Event-Driven",
            "Serverless",
            "MVC / MVVM",
            "Hexagonal / Clean Architecture",
            "CQRS + Event Sourcing",
            "Other (describe below)",
        ],
        index=["-- Select --", "Monolithic", "Microservices", "Layered (N-Tier)",
               "Event-Driven", "Serverless", "MVC / MVVM",
               "Hexagonal / Clean Architecture", "CQRS + Event Sourcing",
               "Other (describe below)"].index(saved.get("arch_pattern", "-- Select --")),
    )

    arch_description = st.text_area(
        "Architecture Description *",
        value=saved.get("arch_description", ""),
        placeholder="Describe the overall architecture of your system.\n\ne.g., The system uses a microservices architecture with 4 main services:\n1. API Gateway (Node.js) - Request routing, authentication\n2. User Service (Python/FastAPI) - User management, auth\n3. Product Service (Python/FastAPI) - Product CRUD, search\n4. Order Service (Java/Spring) - Order processing, payments",
        height=150,
    )

    tech_decisions = st.text_area(
        "Key Technology Decisions & Rationale",
        value=saved.get("tech_decisions", ""),
        placeholder="e.g.,\n- Python/FastAPI: High performance async, automatic OpenAPI docs\n- PostgreSQL: ACID compliance, JSON support, mature ecosystem\n- Redis: In-memory caching for session data and frequent queries\n- Docker + Kubernetes: Container orchestration for scalability\n- React + TypeScript: Type safety, component reusability",
        height=120,
    )

    arch_diagram_description = st.text_area(
        "System Architecture Diagram Description",
        value=saved.get("arch_diagram_description", ""),
        placeholder="Describe the components and their connections for the architecture diagram.\n\ne.g.,\n- Client (Browser) -> Nginx (Reverse Proxy) -> API Gateway\n- API Gateway -> User Service, Product Service, Order Service\n- All Services -> PostgreSQL Database\n- All Services -> Redis Cache\n- Order Service -> Stripe Payment API\n- User Service -> SendGrid Email API",
        height=130,
    )

    col1, col2 = st.columns([1, 1])
    with col2:
        if st.button("Next  \u2192", key="arch_next", use_container_width=True):
            if arch_pattern == "-- Select --" or not arch_description:
                st.error("Please select an architecture pattern and provide a description.")
            else:
                save_step_data("architecture", {
                    "arch_pattern": arch_pattern,
                    "arch_description": arch_description,
                    "tech_decisions": tech_decisions,
                    "arch_diagram_description": arch_diagram_description,
                })
                next_step()
                st.rerun()


def step_component_design():
    """Step 2: Component/module design."""
    st.subheader("2. Component Design")
    st.info(
        "**What we need:** Break down the system into major components/modules "
        "and define their responsibilities."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Example Component Breakdown:**

| Component | Responsibility | Dependencies |
|-----------|---------------|-------------|
| `AuthModule` | User authentication, session management | Database, Redis |
| `UserModule` | User CRUD, profile management | Database, AuthModule |
| `ProductModule` | Product management, search, filtering | Database, FileStorage |
| `OrderModule` | Order processing, payment integration | Database, ProductModule, PaymentGateway |
| `NotificationModule` | Email/SMS notifications | EmailService, SMSService |
| `ReportModule` | Report generation, data analytics | Database |

**Component Interaction Pattern:**
```
AuthModule <-> UserModule
UserModule <-> OrderModule
ProductModule <-> OrderModule
OrderModule -> NotificationModule
OrderModule -> PaymentGateway
```
        """)

    saved = get_step_data("components")

    num_components = st.number_input(
        "How many major components/modules?",
        min_value=1, max_value=20,
        value=saved.get("num_components", 4),
        key="sdd_num_comp",
    )

    components = []
    for i in range(int(num_components)):
        with st.expander(f"Component {i+1}", expanded=(i == 0)):
            existing = saved.get("components", [{}] * 20)
            existing_item = existing[i] if i < len(existing) else {}

            name = st.text_input(
                "Component Name *",
                value=existing_item.get("name", ""),
                placeholder="e.g., AuthModule, UserService, PaymentGateway",
                key=f"comp_name_{i}",
            )
            responsibility = st.text_area(
                "Responsibility *",
                value=existing_item.get("responsibility", ""),
                placeholder="e.g., Handles user authentication, token generation/validation, session management, and role-based access control.",
                height=80,
                key=f"comp_resp_{i}",
            )
            interfaces_provided = st.text_area(
                "Interfaces Provided (APIs/Functions exposed)",
                value=existing_item.get("interfaces_provided", ""),
                placeholder="e.g.,\n- login(email, password) -> JWT token\n- register(userData) -> User\n- validateToken(token) -> UserInfo\n- refreshToken(refreshToken) -> JWT token",
                height=80,
                key=f"comp_intf_{i}",
            )
            dependencies = st.text_input(
                "Dependencies",
                value=existing_item.get("dependencies", ""),
                placeholder="e.g., Database, Redis, EmailService",
                key=f"comp_deps_{i}",
            )
            components.append({
                "name": name, "responsibility": responsibility,
                "interfaces_provided": interfaces_provided,
                "dependencies": dependencies,
            })

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="comp_prev", use_container_width=True):
            save_step_data("components", {
                "num_components": int(num_components), "components": components
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="comp_next", use_container_width=True):
            if not components[0].get("name"):
                st.error("Please define at least one component.")
            else:
                save_step_data("components", {
                    "num_components": int(num_components), "components": components
                })
                next_step()
                st.rerun()


def step_class_design():
    """Step 3: Class/object design."""
    st.subheader("3. Class Design")
    st.info(
        "**What we need:** Key classes, their attributes, methods, and relationships. "
        "This defines the object-oriented structure of the system."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Example Class Design:**

```
Class: User
  Attributes:
    - id: UUID
    - email: string
    - password_hash: string
    - role: UserRole (enum: ADMIN, USER, GUEST)
    - is_active: boolean
  Methods:
    + register(email, password, name): User
    + authenticate(email, password): AuthToken
    + update_profile(data): User
    + deactivate(): void
  Relationships:
    - User 1:N Order
    - User 1:1 Profile

Class: Order
  Attributes:
    - id: UUID
    - user_id: UUID
    - items: List<OrderItem>
    - status: OrderStatus (enum: PENDING, CONFIRMED, SHIPPED, DELIVERED)
    - total_amount: Decimal
  Methods:
    + create(userId, items): Order
    + addItem(product, quantity): void
    + calculateTotal(): Decimal
    + updateStatus(status): void
```

**Class Relationships:**
- **Inheritance:** Admin extends User
- **Composition:** Order contains OrderItems
- **Association:** User has many Orders
- **Dependency:** OrderService depends on PaymentGateway
        """)

    saved = get_step_data("class_design")

    num_classes = st.number_input(
        "How many key classes to define?",
        min_value=1, max_value=20,
        value=saved.get("num_classes", 4),
        key="sdd_num_cls",
    )

    classes = []
    for i in range(int(num_classes)):
        with st.expander(f"Class {i+1}", expanded=(i == 0)):
            existing = saved.get("classes", [{}] * 20)
            existing_item = existing[i] if i < len(existing) else {}

            cls_name = st.text_input(
                "Class Name *",
                value=existing_item.get("name", ""),
                placeholder="e.g., User, Order, Product",
                key=f"cls_name_{i}",
            )
            cls_attrs = st.text_area(
                "Attributes *",
                value=existing_item.get("attributes", ""),
                placeholder="e.g.,\n- id: UUID (primary key)\n- email: string (unique)\n- name: string\n- role: UserRole enum\n- created_at: datetime",
                height=100,
                key=f"cls_attrs_{i}",
            )
            cls_methods = st.text_area(
                "Methods *",
                value=existing_item.get("methods", ""),
                placeholder="e.g.,\n+ create(data): Self\n+ update(data): Self\n+ delete(): void\n+ find_by_id(id): Self\n+ list_all(filters): List[Self]",
                height=100,
                key=f"cls_methods_{i}",
            )
            cls_relationships = st.text_area(
                "Relationships",
                value=existing_item.get("relationships", ""),
                placeholder="e.g.,\n- User 1:N Order (one user has many orders)\n- Inherits from BaseModel\n- Depends on DatabaseSession",
                height=70,
                key=f"cls_rels_{i}",
            )
            classes.append({
                "name": cls_name, "attributes": cls_attrs,
                "methods": cls_methods, "relationships": cls_relationships,
            })

    class_diagram_notes = st.text_area(
        "Additional Class Diagram Notes",
        value=saved.get("class_diagram_notes", ""),
        placeholder="Any additional notes about the class hierarchy, design patterns used (Factory, Singleton, Repository, etc.)",
        height=80,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="cls_prev", use_container_width=True):
            save_step_data("class_design", {
                "num_classes": int(num_classes), "classes": classes,
                "class_diagram_notes": class_diagram_notes,
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="cls_next", use_container_width=True):
            save_step_data("class_design", {
                "num_classes": int(num_classes), "classes": classes,
                "class_diagram_notes": class_diagram_notes,
            })
            next_step()
            st.rerun()


def step_data_design():
    """Step 4: Database/data design."""
    st.subheader("4. Data Design")
    st.info(
        "**What we need:** Database schema, table definitions, indexes, "
        "and data access patterns."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Example Schema Definition:**

```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    name VARCHAR(100) NOT NULL,
    role VARCHAR(20) DEFAULT 'user',
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE orders (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    status VARCHAR(20) DEFAULT 'pending',
    total_amount DECIMAL(10,2) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_orders_user_id ON orders(user_id);
CREATE INDEX idx_orders_status ON orders(status);
```

**ER Diagram Notation:**
- PK = Primary Key
- FK = Foreign Key
- UK = Unique Key
- 1:N = One-to-Many
- M:N = Many-to-Many (junction table)
        """)

    saved = get_step_data("data_design")

    db_type = st.selectbox(
        "Primary Database Type",
        options=["PostgreSQL", "MySQL", "MongoDB", "SQLite", "DynamoDB", "Other"],
        index=["PostgreSQL", "MySQL", "MongoDB", "SQLite", "DynamoDB", "Other"].index(
            saved.get("db_type", "PostgreSQL")
        ),
    )

    schema_definition = st.text_area(
        "Schema / Table Definitions *",
        value=saved.get("schema_definition", ""),
        placeholder="Define your tables/collections:\n\nusers:\n  - id: UUID PK\n  - email: VARCHAR(255) UNIQUE\n  - password_hash: VARCHAR(255)\n  - name: VARCHAR(100)\n  - role: ENUM('admin','user')\n  - created_at: TIMESTAMP\n\norders:\n  - id: UUID PK\n  - user_id: UUID FK->users\n  - status: ENUM('pending','confirmed','shipped')\n  - total: DECIMAL(10,2)\n  - created_at: TIMESTAMP",
        height=200,
    )

    indexes_constraints = st.text_area(
        "Indexes & Constraints",
        value=saved.get("indexes_constraints", ""),
        placeholder="e.g.,\n- UNIQUE index on users.email\n- INDEX on orders.user_id (FK queries)\n- INDEX on orders.status (filtering)\n- INDEX on orders.created_at (date range queries)\n- CHECK constraint: orders.total >= 0",
        height=100,
    )

    data_access_patterns = st.text_area(
        "Key Data Access Patterns",
        value=saved.get("data_access_patterns", ""),
        placeholder="e.g.,\n- Get user by email (login): SELECT * FROM users WHERE email = ?\n- Get user's orders: SELECT * FROM orders WHERE user_id = ? ORDER BY created_at DESC\n- Search products: Full-text search on name, description\n- Dashboard aggregation: COUNT orders by status, SUM revenue by month",
        height=100,
    )

    caching_strategy = st.text_area(
        "Caching Strategy",
        value=saved.get("caching_strategy", ""),
        placeholder="e.g.,\n- User session: Redis with 1-hour TTL\n- Product listing: Redis cache, invalidate on update\n- Dashboard stats: 5-minute cache refresh\n- API response: HTTP cache headers for static content",
        height=80,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="dd_prev", use_container_width=True):
            save_step_data("data_design", {
                "db_type": db_type, "schema_definition": schema_definition,
                "indexes_constraints": indexes_constraints,
                "data_access_patterns": data_access_patterns,
                "caching_strategy": caching_strategy,
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="dd_next", use_container_width=True):
            save_step_data("data_design", {
                "db_type": db_type, "schema_definition": schema_definition,
                "indexes_constraints": indexes_constraints,
                "data_access_patterns": data_access_patterns,
                "caching_strategy": caching_strategy,
            })
            next_step()
            st.rerun()


def step_api_design():
    """Step 5: API and interface design."""
    st.subheader("5. API / Interface Design")
    st.info(
        "**What we need:** Define the APIs and interfaces between components. "
        "This is the contract that developers code against."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**REST API Example:**

| Method | Endpoint | Description | Request Body | Response |
|--------|----------|-------------|-------------|----------|
| POST | `/api/v1/auth/register` | Register user | `{email, password, name}` | `{user, token}` |
| POST | `/api/v1/auth/login` | Login | `{email, password}` | `{token, refresh_token}` |
| GET | `/api/v1/users/me` | Get current user | - | `{user}` |
| GET | `/api/v1/products` | List products | - | `{items[], total, page}` |
| POST | `/api/v1/orders` | Create order | `{items[]}` | `{order}` |
| GET | `/api/v1/orders/:id` | Get order detail | - | `{order}` |

**Response Format Example:**
```json
{
  "success": true,
  "data": { ... },
  "meta": {
    "page": 1,
    "per_page": 20,
    "total": 150
  }
}
```

**Error Response:**
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Email is required",
    "details": [...]
  }
}
```
        """)

    saved = get_step_data("api_design")

    api_style = st.selectbox(
        "API Style",
        options=["REST", "GraphQL", "gRPC", "WebSocket", "Mixed"],
        index=["REST", "GraphQL", "gRPC", "WebSocket", "Mixed"].index(
            saved.get("api_style", "REST")
        ),
    )

    api_endpoints = st.text_area(
        "API Endpoints / Operations *",
        value=saved.get("api_endpoints", ""),
        placeholder="Define your API endpoints:\n\nAuth:\n  POST /api/v1/auth/register - Register new user\n  POST /api/v1/auth/login - User login\n  POST /api/v1/auth/refresh - Refresh token\n\nUsers:\n  GET /api/v1/users/me - Get current user profile\n  PUT /api/v1/users/me - Update profile\n\nProducts:\n  GET /api/v1/products - List products (paginated)\n  POST /api/v1/products - Create product (admin)\n  GET /api/v1/products/:id - Get product detail\n  PUT /api/v1/products/:id - Update product (admin)\n  DELETE /api/v1/products/:id - Delete product (admin)",
        height=200,
    )

    auth_mechanism = st.text_area(
        "Authentication / Authorization Mechanism",
        value=saved.get("auth_mechanism", ""),
        placeholder="e.g.,\n- JWT Bearer token in Authorization header\n- Access token: 1 hour expiry\n- Refresh token: 7 days expiry, httpOnly cookie\n- Role-based access: ADMIN can CRUD all, USER can read + own CRUD\n- API key for external integrations",
        height=100,
    )

    response_format = st.text_area(
        "Response Format & Error Handling",
        value=saved.get("response_format", ""),
        placeholder='e.g.,\nSuccess: {"success": true, "data": {...}, "meta": {"page": 1}}\nError: {"success": false, "error": {"code": "NOT_FOUND", "message": "..."}}\n\nHTTP Status Codes:\n- 200: Success\n- 201: Created\n- 400: Validation Error\n- 401: Unauthorized\n- 403: Forbidden\n- 404: Not Found\n- 500: Internal Server Error',
        height=120,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="api_prev", use_container_width=True):
            save_step_data("api_design", {
                "api_style": api_style, "api_endpoints": api_endpoints,
                "auth_mechanism": auth_mechanism, "response_format": response_format,
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="api_next", use_container_width=True):
            save_step_data("api_design", {
                "api_style": api_style, "api_endpoints": api_endpoints,
                "auth_mechanism": auth_mechanism, "response_format": response_format,
            })
            next_step()
            st.rerun()


def step_sequence_flows():
    """Step 6: Define key sequence/interaction flows."""
    st.subheader("6. Sequence Flows")
    st.info(
        "**What we need:** Key interaction sequences between components. "
        "These show the runtime behavior of the system."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Example Sequence Flow - User Login:**

```
1. Client -> API Gateway: POST /auth/login {email, password}
2. API Gateway -> AuthService: authenticate(email, password)
3. AuthService -> Database: SELECT user WHERE email = ?
4. Database -> AuthService: User record
5. AuthService -> AuthService: Verify password hash
6. AuthService -> Redis: Store session data
7. AuthService -> API Gateway: JWT token
8. API Gateway -> Client: 200 OK {token, user}
```

**Example Sequence Flow - Order Creation:**

```
1. Client -> API Gateway: POST /orders {items[]}
2. API Gateway -> AuthMiddleware: Validate JWT
3. AuthMiddleware -> OrderService: createOrder(userId, items)
4. OrderService -> ProductService: checkStock(items)
5. ProductService -> Database: SELECT stock WHERE id IN (...)
6. ProductService -> OrderService: StockAvailability
7. OrderService -> PaymentService: processPayment(amount)
8. PaymentService -> Stripe: Create charge
9. Stripe -> PaymentService: Charge result
10. OrderService -> Database: INSERT order
11. OrderService -> NotificationService: sendConfirmation(orderId)
12. OrderService -> Client: 201 Created {order}
```
        """)

    saved = get_step_data("sequence_flows")

    num_flows = st.number_input(
        "How many key sequence flows to define?",
        min_value=1, max_value=10,
        value=saved.get("num_flows", 3),
        key="sdd_num_flows",
    )

    flows = []
    for i in range(int(num_flows)):
        with st.expander(f"Sequence Flow {i+1}", expanded=(i == 0)):
            existing = saved.get("flows", [{}] * 10)
            existing_item = existing[i] if i < len(existing) else {}

            flow_name = st.text_input(
                "Flow Name *",
                value=existing_item.get("name", ""),
                placeholder="e.g., User Login, Order Creation, Payment Processing",
                key=f"flow_name_{i}",
            )
            flow_actors = st.text_input(
                "Participants (comma-separated) *",
                value=existing_item.get("actors", ""),
                placeholder="e.g., Client, API Gateway, AuthService, Database, Redis",
                key=f"flow_actors_{i}",
            )
            flow_steps = st.text_area(
                "Sequence Steps *",
                value=existing_item.get("steps", ""),
                placeholder="e.g.,\n1. Client -> API Gateway: POST /auth/login\n2. API Gateway -> AuthService: authenticate(email, password)\n3. AuthService -> Database: Query user by email\n4. Database -> AuthService: User record\n5. AuthService -> AuthService: Verify password\n6. AuthService -> API Gateway: JWT token\n7. API Gateway -> Client: 200 OK {token}",
                height=150,
                key=f"flow_steps_{i}",
            )
            flow_alt = st.text_area(
                "Alternative/Error Paths",
                value=existing_item.get("alt", ""),
                placeholder="e.g.,\n- Step 4: User not found -> Return 401\n- Step 5: Password mismatch -> Increment fail count, return 401\n- Step 5: Account locked -> Return 423",
                height=80,
                key=f"flow_alt_{i}",
            )
            flows.append({
                "name": flow_name, "actors": flow_actors,
                "steps": flow_steps, "alt": flow_alt,
            })

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="seq_prev", use_container_width=True):
            save_step_data("sequence_flows", {
                "num_flows": int(num_flows), "flows": flows
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="seq_next", use_container_width=True):
            save_step_data("sequence_flows", {
                "num_flows": int(num_flows), "flows": flows
            })
            next_step()
            st.rerun()


def step_error_handling():
    """Step 7: Error handling and logging design."""
    st.subheader("7. Error Handling & Logging")
    st.info(
        "**What we need:** Define how the system handles errors, logs events, "
        "and monitors health."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Error Handling Strategy:**

| Layer | Strategy | Example |
|-------|----------|---------|
| Controller/API | Try-catch, return appropriate HTTP codes | 400 for validation, 500 for server |
| Service | Business logic exceptions | InsufficientStockError, DuplicateEmailError |
| Repository | Database error wrapping | ConnectionError -> ServiceUnavailable |
| Global | Unhandled exception middleware | Log + 500 response |

**Logging Levels:**
- `ERROR`: System failures requiring immediate attention
- `WARN`: Recoverable issues (retry succeeded, deprecated usage)
- `INFO`: Business events (user registered, order placed)
- `DEBUG`: Detailed technical information (SQL queries, request/response)

**Monitoring:**
- Health check endpoint: GET /health
- Metrics: response time, error rate, active users
- Alerting: PagerDuty/Slack for error rate > 1%
        """)

    saved = get_step_data("error_handling")

    error_strategy = st.text_area(
        "Error Handling Strategy *",
        value=saved.get("error_strategy", ""),
        placeholder="e.g.,\n- Global exception handler middleware catches all unhandled errors\n- Custom exception classes: ValidationError, NotFoundError, AuthorizationError\n- All errors return consistent JSON format with error code and message\n- Database errors are caught and wrapped with user-friendly messages\n- External API failures trigger retry with exponential backoff (3 attempts)",
        height=120,
    )

    logging_strategy = st.text_area(
        "Logging Strategy",
        value=saved.get("logging_strategy", ""),
        placeholder="e.g.,\n- Structured JSON logging (timestamp, level, service, message, context)\n- Log aggregation: ELK Stack (Elasticsearch + Logstash + Kibana)\n- Log levels: ERROR, WARN, INFO, DEBUG\n- Sensitive data masking (passwords, tokens, PII)\n- Request/response logging with correlation IDs\n- Log retention: 90 days production, 30 days staging",
        height=120,
    )

    monitoring = st.text_area(
        "Monitoring & Alerting",
        value=saved.get("monitoring", ""),
        placeholder="e.g.,\n- Health check: GET /health (returns service status + dependencies)\n- Metrics: Prometheus + Grafana (response time, error rate, CPU, memory)\n- Alerting: Slack notification for error rate > 1% or p99 > 5s\n- Uptime monitoring: External ping every 30 seconds\n- APM: Datadog or New Relic for distributed tracing",
        height=100,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="err_prev", use_container_width=True):
            save_step_data("error_handling", {
                "error_strategy": error_strategy,
                "logging_strategy": logging_strategy,
                "monitoring": monitoring,
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="err_next", use_container_width=True):
            save_step_data("error_handling", {
                "error_strategy": error_strategy,
                "logging_strategy": logging_strategy,
                "monitoring": monitoring,
            })
            next_step()
            st.rerun()


def step_deployment():
    """Step 8: Deployment architecture."""
    st.subheader("8. Deployment Architecture")
    st.info(
        "**What we need:** How the system will be deployed, scaled, "
        "and maintained in production."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Example Deployment Architecture:**

```
Production Environment:
├── Load Balancer (AWS ALB)
│   ├── Web Server 1 (EC2 / ECS)
│   ├── Web Server 2 (EC2 / ECS)
│   └── Web Server 3 (EC2 / ECS)
├── Database
│   ├── Primary (RDS PostgreSQL)
│   └── Read Replica (RDS PostgreSQL)
├── Cache
│   └── Redis Cluster (ElastiCache)
├── Storage
│   └── S3 Bucket (file uploads)
└── CDN
    └── CloudFront (static assets)
```

**CI/CD Pipeline:**
1. Developer pushes to feature branch
2. GitHub Actions runs tests + linting
3. PR review and merge to main
4. Auto-deploy to staging
5. Manual approval for production
6. Blue-green deployment with rollback
        """)

    saved = get_step_data("deployment")

    deploy_environment = st.text_area(
        "Deployment Environment *",
        value=saved.get("deploy_environment", ""),
        placeholder="e.g.,\n- Cloud Provider: AWS\n- Containerization: Docker\n- Orchestration: ECS Fargate (or Kubernetes)\n- Environments: Development, Staging, Production\n- Region: ap-northeast-2 (Seoul)",
        height=100,
    )

    infrastructure = st.text_area(
        "Infrastructure Components",
        value=saved.get("infrastructure", ""),
        placeholder="e.g.,\n- Load Balancer: AWS ALB\n- Compute: ECS Fargate (auto-scaling 2-10 instances)\n- Database: RDS PostgreSQL (db.r5.large) with read replica\n- Cache: ElastiCache Redis (cache.r5.large)\n- Storage: S3 Standard\n- CDN: CloudFront for static assets\n- DNS: Route53",
        height=120,
    )

    cicd = st.text_area(
        "CI/CD Pipeline",
        value=saved.get("cicd", ""),
        placeholder="e.g.,\n1. GitHub Actions: lint + test on PR\n2. Docker build + push to ECR on merge to main\n3. Auto-deploy to staging environment\n4. Integration tests on staging\n5. Manual approval gate for production\n6. Blue-green deployment to production\n7. Automatic rollback on health check failure",
        height=120,
    )

    scaling_strategy = st.text_area(
        "Scaling Strategy",
        value=saved.get("scaling_strategy", ""),
        placeholder="e.g.,\n- Horizontal auto-scaling: CPU > 70% -> scale out\n- Database: Read replicas for read-heavy workloads\n- Cache: Redis cluster for session/query caching\n- CDN: Static assets served via CloudFront\n- Queue: SQS for async job processing",
        height=100,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="dep_prev", use_container_width=True):
            save_step_data("deployment", {
                "deploy_environment": deploy_environment,
                "infrastructure": infrastructure,
                "cicd": cicd,
                "scaling_strategy": scaling_strategy,
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192  Review", key="dep_next", use_container_width=True):
            save_step_data("deployment", {
                "deploy_environment": deploy_environment,
                "infrastructure": infrastructure,
                "cicd": cicd,
                "scaling_strategy": scaling_strategy,
            })
            next_step()
            st.rerun()


def step_review():
    """Step 9: Review all SDD data."""
    st.subheader("9. Review & Generate")
    st.success("You've completed all SDD interview steps! Review below.")

    data = st.session_state.interview_data

    arch = data.get("architecture", {})
    with st.expander("1. Architecture Overview", expanded=True):
        st.markdown(f"**Pattern:** {arch.get('arch_pattern', 'N/A')}")
        st.markdown(f"**Description:** {arch.get('arch_description', 'N/A')}")
        if arch.get("tech_decisions"):
            st.markdown(f"**Tech Decisions:**\n{arch['tech_decisions']}")

    comp = data.get("components", {})
    with st.expander("2. Component Design"):
        for c in comp.get("components", []):
            if c.get("name"):
                st.markdown(f"**{c['name']}:** {c.get('responsibility', '')}")

    cls = data.get("class_design", {})
    with st.expander("3. Class Design"):
        for c in cls.get("classes", []):
            if c.get("name"):
                st.markdown(f"**{c['name']}** - Attributes: {len(c.get('attributes', '').splitlines())} | Methods: {len(c.get('methods', '').splitlines())}")

    dd = data.get("data_design", {})
    with st.expander("4. Data Design"):
        st.markdown(f"**Database:** {dd.get('db_type', 'N/A')}")
        if dd.get("schema_definition"):
            st.code(dd["schema_definition"])

    api = data.get("api_design", {})
    with st.expander("5. API Design"):
        st.markdown(f"**Style:** {api.get('api_style', 'N/A')}")
        if api.get("api_endpoints"):
            st.markdown(api["api_endpoints"])

    seq = data.get("sequence_flows", {})
    with st.expander("6. Sequence Flows"):
        for f in seq.get("flows", []):
            if f.get("name"):
                st.markdown(f"- **{f['name']}**: {f.get('actors', '')}")

    err = data.get("error_handling", {})
    with st.expander("7. Error Handling & Logging"):
        if err.get("error_strategy"):
            st.markdown(err["error_strategy"])

    dep = data.get("deployment", {})
    with st.expander("8. Deployment"):
        if dep.get("deploy_environment"):
            st.markdown(dep["deploy_environment"])

    st.divider()

    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("\u2190  Previous", key="sdd_review_prev", use_container_width=True):
            prev_step()
            st.rerun()
    with col2:
        edit_step = st.selectbox(
            "Jump to step:",
            options=list(range(len(SDD_STEPS) - 1)),
            format_func=lambda x: SDD_STEPS[x],
            key="sdd_review_jump",
        )
        if st.button("Go to Step", key="sdd_review_goto", use_container_width=True):
            from utils.state import go_to_step
            go_to_step(edit_step)
            st.rerun()
    with col3:
        if st.button("Generate SDD Document", key="sdd_review_gen", type="primary", use_container_width=True):
            st.session_state.interview_complete = True
            st.rerun()


SDD_STEP_FUNCTIONS = [
    step_architecture,
    step_component_design,
    step_class_design,
    step_data_design,
    step_api_design,
    step_sequence_flows,
    step_error_handling,
    step_deployment,
    step_review,
]


def render_sdd_interview():
    """Main entry point for SDD interview."""
    render_progress()
    st.divider()

    current = st.session_state.current_step
    if current < len(SDD_STEP_FUNCTIONS):
        SDD_STEP_FUNCTIONS[current]()
    else:
        st.session_state.interview_complete = True
        st.rerun()
