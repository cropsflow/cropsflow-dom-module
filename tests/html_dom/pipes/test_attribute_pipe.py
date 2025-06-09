import pytest
from cropsflow_dom.html_dom import HTMLTaskContext
from cropsflow_dom.html_dom.services.html_service import HtmlService
from cropsflow_dom.html_dom.pipes.html_attribute_pipe import HTMLAttributePipe


@pytest.fixture
def html_content():
    return """
    <html>
        <body>
            <div class="target" data-info="  value with spaces  "></div>
            <span id="unique" title="Hello World"></span>
        </body>
    </html>
    """


@pytest.fixture
def html_service():
    return HtmlService()


@pytest.fixture
def context(html_content, html_service):
    return HTMLTaskContext(html_service.parse(html_content))


def test_attribute_pipe_with_css_selector_and_trim(html_service, context):
    pipe = HTMLAttributePipe(html_service)
    options = {'name': 'data-info', 'css': '.target', 'trim': True}
    pipe.accumulate(context, options)
    assert pipe.get_data() == "value with spaces"


def test_attribute_pipe_with_css_selector_without_trim(html_service, context):
    pipe = HTMLAttributePipe(html_service)
    options = {'name': 'data-info', 'css': '.target', 'trim': False}
    pipe.accumulate(context, options)
    assert pipe.get_data() == "  value with spaces  "


def test_attribute_pipe_with_xpath_selector(html_service, context):
    pipe = HTMLAttributePipe(html_service)
    options = {'name': 'title', 'xpath': '//span[@id="unique"]'}
    pipe.accumulate(context, options)
    assert pipe.get_data() == "Hello World"


def test_attribute_pipe_with_no_match_but_default(html_service, context):
    pipe = HTMLAttributePipe(html_service)
    options = {'name': 'nonexistent', 'css': '.target', 'default': 'Default Value'}
    pipe.accumulate(context, options)
    assert pipe.get_data() == "Default Value"


def test_attribute_pipe_with_no_selector_uses_context_element(html_service, context):
    pipe = HTMLAttributePipe(html_service)
    options = {'name': 'data-info'}
    pipe.accumulate(context, options)
    # context.element is root <html>, it has no 'data-info'
    assert pipe.get_data() is None


def test_attribute_pipe_with_missing_attribute_and_no_default(html_service, context):
    pipe = HTMLAttributePipe(html_service)
    options = {'name': 'missing', 'css': '.target'}
    pipe.accumulate(context, options)
    assert pipe.get_data() is None


def test_attribute_pipe_with_both_selectors_prioritizes_xpath(html_service, context):
    pipe = HTMLAttributePipe(html_service)
    options = {
        'name': 'title',
        'css': '.target',
        'xpath': '//span[@id="unique"]'
    }
    pipe.accumulate(context, options)
    assert pipe.get_data() == "Hello World"
