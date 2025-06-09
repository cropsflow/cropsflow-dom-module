import pytest
from cropsflow_dom.html_dom.pipes.html_textcontent_pipe import HTMLTextContentPipe
from cropsflow_dom.html_dom.services.html_service import HtmlService
from cropsflow_dom.html_dom.html_context import HTMLTaskContext


@pytest.fixture
def html_content():
    return """
    <html>
        <body>
            <div class="note">  Hello World  </div>
            <span id="target">Some text content</span>
        </body>
    </html>
    """


@pytest.fixture
def html_service():
    return HtmlService()


@pytest.fixture
def context(html_content, html_service):
    return HTMLTaskContext(html_service.parse(html_content))


def test_text_pipe_with_css_and_trim(html_service, context):
    pipe = HTMLTextContentPipe(html_service)
    options = {'css': '.note', 'trim': True}
    pipe.accumulate(context, options)
    assert pipe.get_data() == "Hello World"


def test_text_pipe_with_css_and_no_trim(html_service, context):
    pipe = HTMLTextContentPipe(html_service)
    options = {'css': '.note', 'trim': False}
    pipe.accumulate(context, options)
    assert pipe.get_data() == "  Hello World  "


def test_text_pipe_with_xpath(html_service, context):
    pipe = HTMLTextContentPipe(html_service)
    options = {'xpath': '//span[@id="target"]'}
    pipe.accumulate(context, options)
    assert pipe.get_data() == "Some text content"


def test_text_pipe_with_no_match_uses_default(html_service, context):
    pipe = HTMLTextContentPipe(html_service)
    options = {'css': '.non-existent', 'default': 'Fallback'}
    pipe.accumulate(context, options)
    assert pipe.get_data() == "Fallback"


def test_text_pipe_with_no_selector_uses_context_element(html_service, context):
    pipe = HTMLTextContentPipe(html_service)
    options = {}
    pipe.accumulate(context, options)
    assert "Hello World" in pipe.get_data() or "Some text content" in pipe.get_data()


def test_text_pipe_with_xpath_over_css(html_service, context):
    pipe = HTMLTextContentPipe(html_service)
    options = {
        'css': '.note',
        'xpath': '//span[@id="target"]',
        'trim': True
    }
    pipe.accumulate(context, options)
    assert pipe.get_data() == "Some text content"


def test_text_pipe_empty_element_and_default(html_service, context):
    pipe = HTMLTextContentPipe(html_service)
    options = {
        'xpath': '//not-found',
        'default': 'EmptyFallback'
    }
    pipe.accumulate(context, options)
    assert pipe.get_data() == "EmptyFallback"
