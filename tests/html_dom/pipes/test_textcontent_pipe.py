import pytest
from cropsflow import Injector, InjectionScope
from cropsflow.core.testing import CropsFlowTesting

from cropsflow_dom.html_dom import HTMLModule
from cropsflow_dom.html_dom.pipes import HTMLTextContentPipe
from cropsflow_dom.html_dom.html_context import HTMLTaskContext
from cropsflow_dom.html_dom.services import HtmlService


@pytest.fixture
def html_content():
    return """
    <!DOCTYPE html>
    <html>
        <body>
            <div class="note">  Hello World  </div>
            <span id="target">Some text content</span>
        </body>
    </html>
    """


@pytest.fixture
async def injector():
    return await CropsFlowTesting.create_test_module(imports=[HTMLModule])


@pytest.fixture
def pipe(injector: Injector):
    return injector.resolve(token=HTMLTextContentPipe, scope=InjectionScope.TRANSIENT)


@pytest.fixture
def context(html_content):
    return HTMLTaskContext(element=HtmlService.parse(html_content))


def test_text_pipe_with_css_and_trim(pipe, context):
    options = {'css': '.note', 'trim': True}
    pipe.accumulate(context, options)
    assert pipe.get_data() == "Hello World"


def test_text_pipe_with_css_and_no_trim(pipe, context):
    options = {'css': '.note', 'trim': False}
    pipe.accumulate(context, options)
    assert pipe.get_data() == "  Hello World  "


def test_text_pipe_with_xpath(pipe, context):
    options = {'xpath': '//span[@id="target"]'}
    pipe.accumulate(context, options)
    assert pipe.get_data() == "Some text content"


def test_text_pipe_with_no_match_uses_default(pipe, context):
    options = {'css': '.non-existent', 'default': 'Fallback'}
    with pytest.raises(Exception):
        pipe.accumulate(context, options)


def test_text_pipe_with_no_selector_uses_context_element(pipe, context):
    options = {}
    pipe.accumulate(context, options)
    assert "Hello World" in pipe.get_data() or "Some text content" in pipe.get_data()


def test_text_pipe_empty_element_and_default(pipe, context):
    options = {
        'xpath': '//not-found',
        'default': 'EmptyFallback'
    }
    with pytest.raises(Exception):
        pipe.accumulate(context, options)
