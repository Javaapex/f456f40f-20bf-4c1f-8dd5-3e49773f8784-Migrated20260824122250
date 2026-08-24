# test_beans.py
import pytest

# The Java beans are assumed to be importable via a Python-Java bridge
# (e.g., JPype, Py4J, or Jython).  For the purpose of these tests we import
# them directly.  If the bridge is not available the import will fail,
# causing the test suite to error – this is intentional so that the CI
# environment can surface missing dependencies.
try:
    from com.example.jsf import ContactBean, HelloBean, HomeBean
except Exception as exc:  # pragma: no cover
    pytest.fail(f"Failed to import Java beans: {exc}")


@pytest.fixture
def contact_bean():
    """Provide a fresh ContactBean instance for each test."""
    bean = ContactBean()
    # Ensure a clean state
    bean.setName(None)
    bean.setEmail(None)
    bean.setSubject(None)
    bean.setMessage(None)
    return bean


@pytest.fixture
def hello_bean():
    """Provide a fresh HelloBean instance for each test."""
    return HelloBean()


@pytest.fixture
def home_bean():
    """Provide a fresh HomeBean instance for each test."""
    return HomeBean()


# ----------------------------------------------------------------------
# ContactBean tests
# ----------------------------------------------------------------------
@pytest.mark.parametrize(
    "name,subject,expected",
    [
        ("Alice", "Feedback", "Thank you, Alice. Your message about 'Feedback' has been sent."),
        ("Bob", "", "Thank you, Bob. Your message about '' has been sent."),
        ("", "Inquiry", "Thank you, . Your message about 'Inquiry' has been sent."),
        (None, "Test", "Thank you, None. Your message about 'Test' has been sent."),
        ("Eve", None, "Thank you, Eve. Your message about 'None' has been sent."),
    ],
)
def test_contact_submit_builds_status_message(contact_bean, name, subject, expected):
    """`submit` should compose a status message based on name and subject."""
    contact_bean.setName(name)
    contact_bean.setSubject(subject)
    result = contact_bean.submit()
    # The method returns a navigation string; we assert it stays constant.
    assert result == "contact"
    # The bean should expose the composed message via `getStatusMessage`.
    # The Java bean does not have a getter for `statusMessage`, but we can
    # access the field directly via reflection if the bridge supports it.
    # Here we assume attribute access works.
    assert getattr(contact_bean, "statusMessage") == expected


def test_contact_submit_without_setting_fields(contact_bean):
    """Calling `submit` with all fields unset should not raise and produce a message."""
    result = contact_bean.submit()
    assert result == "contact"
    assert getattr(contact_bean, "statusMessage") == "Thank you, None. Your message about 'None' has been sent."


# ----------------------------------------------------------------------
# HelloBean tests
# ----------------------------------------------------------------------
@pytest.mark.parametrize(
    "name,expected_message",
    [
        ("Alice", "Hello Alice!"),
        ("", "Hello !"),
        (None, "Hello None!"),
    ],
)
def test_hello_say_hello_sets_message(hello_bean, name, expected_message):
    """`sayHello` should set `message` based on the current `name`."""
    hello_bean.setName(name)
    hello_bean.sayHello()
    assert hello_bean.getMessage() == expected_message


def test_hello_message_is_mutable(hello_bean):
    """Directly setting `message` should be reflected by the getter."""
    custom = "Custom greeting"
    hello_bean.setMessage(custom)
    assert hello_bean.getMessage() == custom


# ----------------------------------------------------------------------
# HomeBean tests
# ----------------------------------------------------------------------
def test_homebean_default_dashboard_message(home_bean):
    """The default dashboard message should be correctly initialised."""
    assert home_bean.getDashboardMessage() == "Welcome to the Application Dashboard!"


@pytest.mark.parametrize(
    "new_message",
    [
        "New Dashboard Message",
        "",
        "   ",  # whitespace only
        None,
    ],
)
def test_homebean_set_dashboard_message(home_bean, new_message):
    """`setDashboardMessage` should update the internal state, even with edge values."""
    home_bean.setDashboardMessage(new_message)
    # The getter should return exactly what was set (including None)
    assert home_bean.getDashboardMessage() == new_message