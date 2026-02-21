"""TDD (Test Design Document) interview flow."""
import streamlit as st
from utils.state import save_step_data, get_step_data, next_step, prev_step

TDD_STEPS = [
    "Test Strategy Overview",
    "Unit Test Plan",
    "Integration Test Plan",
    "E2E / System Test Plan",
    "Test Cases",
    "Test Data & Environment",
    "Acceptance Criteria",
    "Review & Generate",
]


def render_progress():
    """Render interview progress bar."""
    current = st.session_state.current_step
    total = len(TDD_STEPS)
    st.progress(current / (total - 1) if total > 1 else 0)

    cols = st.columns(total)
    for i, (col, step_name) in enumerate(zip(cols, TDD_STEPS)):
        with col:
            if i < current:
                st.markdown(f"<div style='text-align:center;font-size:11px;color:#4CAF50;'>&#10003;</div>", unsafe_allow_html=True)
            elif i == current:
                st.markdown(f"<div style='text-align:center;font-size:11px;color:#1976D2;font-weight:bold;'>&#9679;</div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div style='text-align:center;font-size:11px;color:#ccc;'>&#9675;</div>", unsafe_allow_html=True)


def step_test_strategy():
    """Step 1: Test strategy overview."""
    st.subheader("1. Test Strategy Overview")
    st.info(
        "**What we need:** The overall testing approach, tools, frameworks, "
        "and coverage goals for the project."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Test Pyramid:**
```
        /  E2E Tests  \\        (Few, slow, expensive)
       / Integration   \\      (Medium amount)
      /  Unit Tests     \\    (Many, fast, cheap)
```

**Common Testing Frameworks:**

| Language | Unit Test | Integration | E2E |
|----------|-----------|-------------|-----|
| Python | pytest | pytest + testcontainers | Selenium, Playwright |
| JavaScript | Jest, Vitest | Supertest | Cypress, Playwright |
| Java | JUnit 5 | Spring Boot Test | Selenium |
| Go | testing | testcontainers-go | httptest |

**Coverage Targets:**
- Unit tests: > 80% line coverage
- Integration tests: All API endpoints covered
- E2E tests: Critical user flows covered
- Overall: > 70% code coverage

**Testing Approach:**
- TDD (Test-Driven Development): Write tests first
- BDD (Behavior-Driven Development): Given-When-Then
- Property-based testing: QuickCheck / Hypothesis
        """)

    saved = get_step_data("test_strategy")

    project_name = st.text_input(
        "Project Name *",
        value=saved.get("project_name", ""),
        placeholder="e.g., SmartInventory",
    )

    test_approach = st.multiselect(
        "Testing Approach *",
        options=["TDD (Test-Driven Development)", "BDD (Behavior-Driven Development)",
                 "Traditional (Code First, Test After)", "Property-Based Testing",
                 "Mutation Testing", "Contract Testing"],
        default=saved.get("test_approach", []),
    )

    test_frameworks = st.text_area(
        "Testing Frameworks & Tools *",
        value=saved.get("test_frameworks", ""),
        placeholder="e.g.,\n- Unit Testing: pytest (Python), Jest (JavaScript)\n- Integration Testing: pytest + httpx (API tests)\n- E2E Testing: Playwright\n- Mocking: pytest-mock, unittest.mock\n- Coverage: pytest-cov (target: 80%)\n- CI: GitHub Actions",
        height=120,
    )

    coverage_goals = st.text_area(
        "Coverage Goals",
        value=saved.get("coverage_goals", ""),
        placeholder="e.g.,\n- Unit test coverage: >= 80% line coverage\n- Integration test: All API endpoints\n- E2E test: All critical user journeys\n- Branch coverage: >= 70%\n- All edge cases for business logic covered",
        height=100,
    )

    test_scope = st.text_area(
        "Test Scope (What to Test / What NOT to Test)",
        value=saved.get("test_scope", ""),
        placeholder="e.g.,\nIn Scope:\n- All business logic functions\n- API endpoints (request/response validation)\n- Database CRUD operations\n- Authentication/Authorization flows\n- Error handling paths\n\nOut of Scope:\n- Third-party library internals\n- CSS/UI styling details\n- Infrastructure/DevOps scripts",
        height=130,
    )

    col1, col2 = st.columns([1, 1])
    with col2:
        if st.button("Next  \u2192", key="ts_next", use_container_width=True):
            if not project_name or not test_approach or not test_frameworks:
                st.error("Please fill in all required fields.")
            else:
                save_step_data("test_strategy", {
                    "project_name": project_name,
                    "test_approach": test_approach,
                    "test_frameworks": test_frameworks,
                    "coverage_goals": coverage_goals,
                    "test_scope": test_scope,
                })
                next_step()
                st.rerun()


def step_unit_test():
    """Step 2: Unit test plan."""
    st.subheader("2. Unit Test Plan")
    st.info(
        "**What we need:** Define unit test strategy - what modules/classes "
        "to test, mocking strategy, and test organization."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Unit Test Structure (Arrange-Act-Assert):**

```python
# test_user_service.py
class TestUserService:
    def test_register_user_success(self):
        # Arrange
        mock_repo = Mock(spec=UserRepository)
        mock_repo.find_by_email.return_value = None
        service = UserService(mock_repo)

        # Act
        user = service.register("test@email.com", "password123", "Test User")

        # Assert
        assert user.email == "test@email.com"
        assert user.name == "Test User"
        mock_repo.save.assert_called_once()

    def test_register_duplicate_email_raises_error(self):
        # Arrange
        mock_repo = Mock(spec=UserRepository)
        mock_repo.find_by_email.return_value = existing_user
        service = UserService(mock_repo)

        # Act & Assert
        with pytest.raises(DuplicateEmailError):
            service.register("existing@email.com", "password", "Name")
```

**What to Unit Test:**
- Business logic functions (calculations, validations)
- Service layer methods
- Data transformation utilities
- Error handling paths
- Edge cases (null, empty, boundary values)
        """)

    saved = get_step_data("unit_test")

    modules_to_test = st.text_area(
        "Modules / Classes to Unit Test *",
        value=saved.get("modules_to_test", ""),
        placeholder="e.g.,\n- UserService: register, login, updateProfile, deleteAccount\n- OrderService: createOrder, calculateTotal, updateStatus\n- ProductService: create, update, search, validateStock\n- AuthUtils: hashPassword, verifyPassword, generateToken, validateToken\n- Validators: validateEmail, validatePhoneNumber, validatePrice",
        height=140,
    )

    mocking_strategy = st.text_area(
        "Mocking Strategy",
        value=saved.get("mocking_strategy", ""),
        placeholder="e.g.,\n- Database: Mock repository interfaces (never hit real DB)\n- External APIs: Mock HTTP client (Stripe, SendGrid)\n- File system: Use tempfile / in-memory filesystem\n- Time: Freeze time for date-dependent tests\n- Random: Seed random for deterministic tests",
        height=100,
    )

    test_organization = st.text_area(
        "Test File Organization",
        value=saved.get("test_organization", ""),
        placeholder="e.g.,\ntests/\n  unit/\n    test_user_service.py\n    test_order_service.py\n    test_product_service.py\n    test_validators.py\n    test_auth_utils.py\n  conftest.py (shared fixtures)\n  factories.py (test data factories)",
        height=100,
    )

    edge_cases = st.text_area(
        "Key Edge Cases to Cover",
        value=saved.get("edge_cases", ""),
        placeholder="e.g.,\n- Empty input: null, empty string, empty list\n- Boundary values: max length, min/max numbers, zero\n- Invalid formats: malformed email, SQL injection attempt\n- Concurrent operations: simultaneous stock update\n- Unicode: international characters in names\n- Large data: 10,000 items in a list operation",
        height=100,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="ut_prev", use_container_width=True):
            save_step_data("unit_test", {
                "modules_to_test": modules_to_test, "mocking_strategy": mocking_strategy,
                "test_organization": test_organization, "edge_cases": edge_cases,
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="ut_next", use_container_width=True):
            save_step_data("unit_test", {
                "modules_to_test": modules_to_test, "mocking_strategy": mocking_strategy,
                "test_organization": test_organization, "edge_cases": edge_cases,
            })
            next_step()
            st.rerun()


def step_integration_test():
    """Step 3: Integration test plan."""
    st.subheader("3. Integration Test Plan")
    st.info(
        "**What we need:** Define integration tests that verify the interaction "
        "between components and with external systems."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Integration Test Examples:**

```python
# test_api_users.py
class TestUserAPI:
    @pytest.fixture
    def client(self, test_db):
        app = create_app(test_config)
        return TestClient(app)

    def test_register_and_login_flow(self, client):
        # Register
        response = client.post("/api/v1/auth/register", json={
            "email": "test@example.com",
            "password": "SecurePass123!",
            "name": "Test User"
        })
        assert response.status_code == 201

        # Login
        response = client.post("/api/v1/auth/login", json={
            "email": "test@example.com",
            "password": "SecurePass123!"
        })
        assert response.status_code == 200
        assert "token" in response.json()

    def test_create_order_with_real_db(self, client, auth_token, sample_products):
        response = client.post(
            "/api/v1/orders",
            json={"items": [{"product_id": sample_products[0].id, "qty": 2}]},
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        assert response.status_code == 201
        assert response.json()["data"]["total_amount"] > 0
```

**Integration Test Categories:**
- API endpoint tests (HTTP request/response)
- Database integration (actual DB with test data)
- Service-to-service communication
- External API integration (with sandbox/test environments)
- Message queue integration
        """)

    saved = get_step_data("integration_test")

    api_tests = st.text_area(
        "API / Endpoint Integration Tests *",
        value=saved.get("api_tests", ""),
        placeholder="e.g.,\nAuth API:\n- POST /auth/register: valid data -> 201, duplicate -> 409\n- POST /auth/login: valid -> 200 + token, invalid -> 401\n- POST /auth/refresh: valid refresh -> new token, expired -> 401\n\nUser API:\n- GET /users/me: authenticated -> 200, no token -> 401\n- PUT /users/me: valid update -> 200, invalid data -> 400\n\nProduct API:\n- GET /products: returns paginated list\n- POST /products: admin creates product -> 201\n- GET /products/:id: existing -> 200, not found -> 404",
        height=180,
    )

    db_tests = st.text_area(
        "Database Integration Tests",
        value=saved.get("db_tests", ""),
        placeholder="e.g.,\n- Test database migrations (up and down)\n- Test CRUD operations with real database\n- Test concurrent access / race conditions\n- Test data integrity constraints\n- Test transaction rollback on error\n- Use test containers (PostgreSQL in Docker)",
        height=100,
    )

    external_tests = st.text_area(
        "External Service Integration Tests",
        value=saved.get("external_tests", ""),
        placeholder="e.g.,\n- Stripe payment: Use Stripe test keys for payment flow\n- SendGrid email: Verify email sending in sandbox mode\n- S3 file upload: Use localstack or moto for S3 mock\n- OAuth: Test with provider's test/sandbox environment",
        height=100,
    )

    test_db_setup = st.text_area(
        "Test Database Setup Strategy",
        value=saved.get("test_db_setup", ""),
        placeholder="e.g.,\n- Use Docker testcontainers for isolated PostgreSQL\n- Run migrations before test suite\n- Each test class gets a fresh transaction (rollback after)\n- Seed data via factory functions (Factory Boy)\n- Parallel test execution with separate DB schemas",
        height=100,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="it_prev", use_container_width=True):
            save_step_data("integration_test", {
                "api_tests": api_tests, "db_tests": db_tests,
                "external_tests": external_tests, "test_db_setup": test_db_setup,
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="it_next", use_container_width=True):
            save_step_data("integration_test", {
                "api_tests": api_tests, "db_tests": db_tests,
                "external_tests": external_tests, "test_db_setup": test_db_setup,
            })
            next_step()
            st.rerun()


def step_e2e_test():
    """Step 4: E2E / system test plan."""
    st.subheader("4. E2E / System Test Plan")
    st.info(
        "**What we need:** End-to-end test scenarios that simulate real user "
        "journeys through the complete system."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**E2E Test Example (Playwright):**

```python
# test_e2e_order_flow.py
class TestOrderFlow:
    def test_complete_purchase_flow(self, page):
        # 1. User logs in
        page.goto("/login")
        page.fill("#email", "user@example.com")
        page.fill("#password", "password123")
        page.click("button[type=submit]")
        expect(page).to_have_url("/dashboard")

        # 2. Browse and add product
        page.goto("/products")
        page.click("text=Add to Cart >> nth=0")
        expect(page.locator(".cart-count")).to_have_text("1")

        # 3. Checkout
        page.goto("/checkout")
        page.fill("#card-number", "4242424242424242")
        page.click("button:has-text('Place Order')")

        # 4. Verify order confirmation
        expect(page).to_have_url(re.compile(r"/orders/\\w+"))
        expect(page.locator(".order-status")).to_have_text("Confirmed")
```

**Critical E2E Flows to Test:**
- User registration -> email verification -> first login
- Product search -> add to cart -> checkout -> payment
- Admin: product CRUD operations
- Error recovery: payment failure -> retry
        """)

    saved = get_step_data("e2e_test")

    critical_flows = st.text_area(
        "Critical User Flows to Test *",
        value=saved.get("critical_flows", ""),
        placeholder="e.g.,\nFlow 1: New User Onboarding\n  1. Visit homepage\n  2. Click Sign Up\n  3. Fill registration form\n  4. Verify email\n  5. Complete profile setup\n  6. See dashboard\n\nFlow 2: Complete Purchase\n  1. Login\n  2. Search for product\n  3. Add to cart\n  4. Proceed to checkout\n  5. Enter payment details\n  6. Confirm order\n  7. Receive confirmation email",
        height=200,
    )

    e2e_tool = st.selectbox(
        "E2E Testing Tool",
        options=["Playwright", "Cypress", "Selenium", "Puppeteer", "Other"],
        index=["Playwright", "Cypress", "Selenium", "Puppeteer", "Other"].index(
            saved.get("e2e_tool", "Playwright")
        ),
    )

    performance_tests = st.text_area(
        "Performance / Load Tests",
        value=saved.get("performance_tests", ""),
        placeholder="e.g.,\n- Load test: 1,000 concurrent users for 10 minutes\n- Stress test: Ramp up to 5,000 users, find breaking point\n- Endurance test: 500 users for 1 hour\n- API benchmark: < 200ms p95 response time\n- Tool: k6, Locust, or Apache JMeter",
        height=100,
    )

    security_tests = st.text_area(
        "Security Tests",
        value=saved.get("security_tests", ""),
        placeholder="e.g.,\n- SQL injection: Test all input fields\n- XSS: Test stored and reflected XSS\n- CSRF: Verify token validation\n- Authentication bypass attempts\n- Authorization: Verify role-based access\n- Rate limiting: Verify brute force protection\n- Tool: OWASP ZAP, Burp Suite",
        height=100,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="e2e_prev", use_container_width=True):
            save_step_data("e2e_test", {
                "critical_flows": critical_flows, "e2e_tool": e2e_tool,
                "performance_tests": performance_tests, "security_tests": security_tests,
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="e2e_next", use_container_width=True):
            save_step_data("e2e_test", {
                "critical_flows": critical_flows, "e2e_tool": e2e_tool,
                "performance_tests": performance_tests, "security_tests": security_tests,
            })
            next_step()
            st.rerun()


def step_test_cases():
    """Step 5: Define specific test cases."""
    st.subheader("5. Test Cases")
    st.info(
        "**What we need:** Specific, detailed test cases with clear inputs, "
        "expected outputs, and pass/fail criteria."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Test Case Template:**

| Field | Description |
|-------|-------------|
| **TC-ID** | Unique identifier |
| **Title** | Short descriptive name |
| **Category** | Unit / Integration / E2E |
| **Precondition** | Required setup |
| **Input** | Test data / actions |
| **Expected Result** | What should happen |
| **Priority** | High / Medium / Low |

**Example Test Cases:**

| TC-ID | Title | Input | Expected | Priority |
|-------|-------|-------|----------|----------|
| TC-001 | Valid login | email="user@test.com", pw="Pass123!" | 200 OK + JWT token | High |
| TC-002 | Invalid email format | email="not-email" | 400 + validation error | High |
| TC-003 | Empty password | email="user@test.com", pw="" | 400 + "password required" | High |
| TC-004 | Account locked | 5 failed attempts | 423 + "account locked" | Medium |
| TC-005 | SQL injection | email="'; DROP TABLE--" | 400 + sanitized error | High |
        """)

    saved = get_step_data("test_cases")

    num_test_cases = st.number_input(
        "How many test cases to define?",
        min_value=1, max_value=30,
        value=saved.get("num_test_cases", 5),
        key="tdd_num_tc",
    )

    test_cases = []
    for i in range(int(num_test_cases)):
        with st.expander(f"Test Case TC-{i+1:03d}", expanded=(i == 0)):
            existing = saved.get("test_cases", [{}] * 30)
            existing_item = existing[i] if i < len(existing) else {}

            tc_title = st.text_input(
                "Title *",
                value=existing_item.get("title", ""),
                placeholder="e.g., Successful user registration with valid data",
                key=f"tc_title_{i}",
            )
            tc_category = st.selectbox(
                "Category",
                options=["Unit", "Integration", "E2E", "Performance", "Security"],
                index=["Unit", "Integration", "E2E", "Performance", "Security"].index(
                    existing_item.get("category", "Unit")
                ),
                key=f"tc_cat_{i}",
            )
            tc_precondition = st.text_input(
                "Precondition",
                value=existing_item.get("precondition", ""),
                placeholder="e.g., Database is seeded with test data, user is not registered",
                key=f"tc_pre_{i}",
            )
            tc_input = st.text_area(
                "Input / Steps *",
                value=existing_item.get("input", ""),
                placeholder='e.g.,\nPOST /api/v1/auth/register\nBody: {"email": "new@test.com", "password": "Str0ngP@ss!", "name": "Test User"}',
                height=80,
                key=f"tc_input_{i}",
            )
            tc_expected = st.text_area(
                "Expected Result *",
                value=existing_item.get("expected", ""),
                placeholder='e.g.,\n- HTTP 201 Created\n- Response: {"success": true, "data": {"id": "...", "email": "new@test.com"}}\n- Verification email sent\n- User record exists in database',
                height=80,
                key=f"tc_expected_{i}",
            )
            tc_priority = st.selectbox(
                "Priority",
                options=["High", "Medium", "Low"],
                index=["High", "Medium", "Low"].index(
                    existing_item.get("priority", "High")
                ),
                key=f"tc_pri_{i}",
            )
            test_cases.append({
                "title": tc_title, "category": tc_category,
                "precondition": tc_precondition, "input": tc_input,
                "expected": tc_expected, "priority": tc_priority,
            })

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="tc_prev", use_container_width=True):
            save_step_data("test_cases", {
                "num_test_cases": int(num_test_cases), "test_cases": test_cases
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="tc_next", use_container_width=True):
            save_step_data("test_cases", {
                "num_test_cases": int(num_test_cases), "test_cases": test_cases
            })
            next_step()
            st.rerun()


def step_test_data():
    """Step 6: Test data and environment."""
    st.subheader("6. Test Data & Environment")
    st.info(
        "**What we need:** Define test data requirements, test environment setup, "
        "and fixture management."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Test Data Strategy:**

```python
# factories.py (using Factory Boy)
class UserFactory(factory.Factory):
    class Meta:
        model = User

    email = factory.Sequence(lambda n: f"user{n}@test.com")
    name = factory.Faker("name")
    role = "user"
    is_active = True

class OrderFactory(factory.Factory):
    class Meta:
        model = Order

    user = factory.SubFactory(UserFactory)
    status = "pending"
    total_amount = factory.Faker("pydecimal", left_digits=3, right_digits=2)
```

**Test Environment Setup:**
- Docker Compose with test services
- Database seeding scripts
- Environment variables for test configuration
- CI/CD integration with test stage
        """)

    saved = get_step_data("test_data")

    test_data_strategy = st.text_area(
        "Test Data Strategy *",
        value=saved.get("test_data_strategy", ""),
        placeholder="e.g.,\n- Use Factory Boy for generating test data\n- Seed data: 10 users, 50 products, 20 orders\n- Test fixtures in conftest.py\n- Separate test database (isolated from dev)\n- Reset DB state before each test class\n- Use faker for realistic random data",
        height=120,
    )

    test_environment = st.text_area(
        "Test Environment Setup *",
        value=saved.get("test_environment", ""),
        placeholder="e.g.,\n- Local: Docker Compose (app + PostgreSQL + Redis)\n- CI: GitHub Actions with service containers\n- Staging: Separate AWS environment mirroring production\n- E2E: Dedicated test environment with mock external services\n\nRequired Services:\n- PostgreSQL 15 (test database)\n- Redis 7 (test cache)\n- LocalStack (AWS service mocks)",
        height=130,
    )

    test_config = st.text_area(
        "Test Configuration",
        value=saved.get("test_config", ""),
        placeholder="e.g.,\n- pytest.ini / pyproject.toml configuration\n- Test environment variables (.env.test)\n- Coverage report settings (min 80%)\n- Parallel test execution settings\n- Test timeout: 30 seconds per test\n- Retry flaky tests: max 2 retries",
        height=100,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="td_prev", use_container_width=True):
            save_step_data("test_data", {
                "test_data_strategy": test_data_strategy,
                "test_environment": test_environment,
                "test_config": test_config,
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192", key="td_next", use_container_width=True):
            save_step_data("test_data", {
                "test_data_strategy": test_data_strategy,
                "test_environment": test_environment,
                "test_config": test_config,
            })
            next_step()
            st.rerun()


def step_acceptance_criteria():
    """Step 7: Define acceptance criteria."""
    st.subheader("7. Acceptance Criteria")
    st.info(
        "**What we need:** Define what 'done' looks like - the criteria for "
        "accepting the software as tested and ready."
    )

    with st.expander("Examples & Guidance", expanded=False):
        st.markdown("""
**Acceptance Criteria Format (Given-When-Then):**

```
Feature: User Login

  Scenario: Successful login
    Given a registered user with email "user@test.com"
    When the user submits valid credentials
    Then the system returns a JWT token
    And the user is redirected to the dashboard

  Scenario: Failed login - wrong password
    Given a registered user with email "user@test.com"
    When the user submits an incorrect password
    Then the system returns a 401 error
    And the failed attempt counter increments

  Scenario: Account lockout
    Given a user with 4 failed login attempts
    When the user fails a 5th login attempt
    Then the account is locked for 30 minutes
    And a notification email is sent
```

**Release Criteria:**
- All High-priority test cases pass
- Code coverage >= 80%
- No Critical or High severity bugs open
- Performance benchmarks met
- Security scan shows no Critical vulnerabilities
        """)

    saved = get_step_data("acceptance_criteria")

    acceptance_scenarios = st.text_area(
        "Acceptance Criteria / Scenarios *",
        value=saved.get("acceptance_scenarios", ""),
        placeholder="Define acceptance criteria in Given-When-Then format:\n\nFeature: User Registration\n  Given a new visitor\n  When they submit a valid registration form\n  Then an account is created\n  And a verification email is sent\n  And they see a success message\n\nFeature: Product Search\n  Given a logged-in user\n  When they search for 'laptop'\n  Then matching products are displayed\n  And results are sorted by relevance\n  And pagination is applied (20 per page)",
        height=200,
    )

    release_criteria = st.text_area(
        "Release Criteria (Go/No-Go) *",
        value=saved.get("release_criteria", ""),
        placeholder="e.g.,\nGo Criteria:\n- All High-priority test cases: PASS\n- Code coverage: >= 80%\n- No Critical severity bugs\n- No High severity bugs (or accepted risk)\n- Performance: p95 < 500ms\n- Security scan: No Critical/High vulnerabilities\n- Load test: Support 1,000 concurrent users\n\nNo-Go Criteria:\n- Any Critical bug unresolved\n- Code coverage < 70%\n- p95 response time > 2 seconds",
        height=150,
    )

    defect_management = st.text_area(
        "Defect Management Process",
        value=saved.get("defect_management", ""),
        placeholder="e.g.,\n- Bug tracking: GitHub Issues with labels\n- Severity levels: Critical, High, Medium, Low\n- Critical: Fix within 24 hours (blocks release)\n- High: Fix within 1 sprint\n- Medium: Fix within 2 sprints\n- Low: Backlog\n- Bug report template: Steps to reproduce, expected vs actual, screenshots",
        height=120,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\u2190  Previous", key="ac_prev", use_container_width=True):
            save_step_data("acceptance_criteria", {
                "acceptance_scenarios": acceptance_scenarios,
                "release_criteria": release_criteria,
                "defect_management": defect_management,
            })
            prev_step()
            st.rerun()
    with col2:
        if st.button("Next  \u2192  Review", key="ac_next", use_container_width=True):
            save_step_data("acceptance_criteria", {
                "acceptance_scenarios": acceptance_scenarios,
                "release_criteria": release_criteria,
                "defect_management": defect_management,
            })
            next_step()
            st.rerun()


def step_review():
    """Step 8: Review all TDD data."""
    st.subheader("8. Review & Generate")
    st.success("You've completed all TDD interview steps! Review below.")

    data = st.session_state.interview_data

    ts = data.get("test_strategy", {})
    with st.expander("1. Test Strategy", expanded=True):
        st.markdown(f"**Project:** {ts.get('project_name', 'N/A')}")
        st.markdown(f"**Approach:** {', '.join(ts.get('test_approach', []))}")
        if ts.get("test_frameworks"):
            st.markdown(f"**Frameworks:**\n{ts['test_frameworks']}")

    ut = data.get("unit_test", {})
    with st.expander("2. Unit Test Plan"):
        if ut.get("modules_to_test"):
            st.markdown(ut["modules_to_test"])

    it = data.get("integration_test", {})
    with st.expander("3. Integration Test Plan"):
        if it.get("api_tests"):
            st.markdown(it["api_tests"])

    e2e = data.get("e2e_test", {})
    with st.expander("4. E2E Test Plan"):
        st.markdown(f"**Tool:** {e2e.get('e2e_tool', 'N/A')}")
        if e2e.get("critical_flows"):
            st.markdown(e2e["critical_flows"])

    tc = data.get("test_cases", {})
    with st.expander("5. Test Cases"):
        for case in tc.get("test_cases", []):
            if case.get("title"):
                st.markdown(f"- [{case.get('priority', '')}] **{case['title']}** ({case.get('category', '')})")

    td = data.get("test_data", {})
    with st.expander("6. Test Data & Environment"):
        if td.get("test_data_strategy"):
            st.markdown(td["test_data_strategy"])

    ac = data.get("acceptance_criteria", {})
    with st.expander("7. Acceptance Criteria"):
        if ac.get("release_criteria"):
            st.markdown(ac["release_criteria"])

    st.divider()

    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("\u2190  Previous", key="tdd_review_prev", use_container_width=True):
            prev_step()
            st.rerun()
    with col2:
        edit_step = st.selectbox(
            "Jump to step:",
            options=list(range(len(TDD_STEPS) - 1)),
            format_func=lambda x: TDD_STEPS[x],
            key="tdd_review_jump",
        )
        if st.button("Go to Step", key="tdd_review_goto", use_container_width=True):
            from utils.state import go_to_step
            go_to_step(edit_step)
            st.rerun()
    with col3:
        if st.button("Generate TDD Document", key="tdd_review_gen", type="primary", use_container_width=True):
            st.session_state.interview_complete = True
            st.rerun()


TDD_STEP_FUNCTIONS = [
    step_test_strategy,
    step_unit_test,
    step_integration_test,
    step_e2e_test,
    step_test_cases,
    step_test_data,
    step_acceptance_criteria,
    step_review,
]


def render_tdd_interview():
    """Main entry point for TDD interview."""
    render_progress()
    st.divider()

    current = st.session_state.current_step
    if current < len(TDD_STEP_FUNCTIONS):
        TDD_STEP_FUNCTIONS[current]()
    else:
        st.session_state.interview_complete = True
        st.rerun()
