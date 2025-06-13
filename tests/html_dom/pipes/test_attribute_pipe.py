import pytest
from cropsflow import Injector, InjectionScope
from cropsflow.core.testing import CropsFlowTesting

from cropsflow_dom.html_dom import HTMLModule
from cropsflow_dom.html_dom.pipes import HTMLAttributePipe
from cropsflow_dom.html_dom.html_context import HTMLTaskContext
from cropsflow_dom.html_dom.services import HtmlService


@pytest.fixture
def html_content():
    return """
    <!DOCTYPE html>
    <html>
        <body>
            <div class="target" data-info="  value with spaces  "></div>
            <span id="unique" title="Hello World"></span>
        </body>
    </html>
    """


@pytest.fixture
async def injector():
    return await CropsFlowTesting.create_test_module(imports=[HTMLModule])


@pytest.fixture
def pipe(injector: Injector):
    return injector.resolve(token=HTMLAttributePipe, scope=InjectionScope.TRANSIENT)


@pytest.fixture
def context(html_content):
    return HTMLTaskContext(element=HtmlService.parse(html_content))


def test_attribute_pipe_with_css_selector_and_trim(pipe, context):
    options = {'name': 'data-info', 'css': '.target', 'trim': True}
    pipe.accumulate(context=context, options=options)
    assert pipe.get_data() == "value with spaces"


def test_attribute_pipe_with_css_selector_without_trim(pipe, context):
    options = {'name': 'data-info', 'css': '.target', 'trim': False}
    pipe.accumulate(context, options)
    assert pipe.get_data() == "  value with spaces  "


def test_attribute_pipe_with_xpath_selector(pipe, context):
    options = {'name': 'title', 'xpath': '//span[@id="unique"]'}
    pipe.accumulate(context, options)
    assert pipe.get_data() == "Hello World"


def test_attribute_pipe_with_no_match_but_default(pipe, context):
    options = {'name': 'nonexistent', 'css': '.target', 'default': 'Default Value'}
    with pytest.raises(Exception):
        pipe.accumulate(context, options)


def test_attribute_pipe_with_no_selector_uses_context_element(pipe, context):
    options = {'name': 'data-info'}
    with pytest.raises(Exception):
        pipe.accumulate(context, options)
    # context.element is root <html>, it has no 'data-info'


def test_attribute_pipe_with_missing_attribute_and_no_default(pipe, context):
    options = {'name': 'missing', 'css': '.target'}
    with pytest.raises(Exception):
        pipe.accumulate(context, options)
