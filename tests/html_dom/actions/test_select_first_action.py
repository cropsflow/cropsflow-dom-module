import pytest
import asyncio
from cropsflow_dom.html_dom import HTMLTaskContext
from cropsflow_dom.html_dom.services.html_service import HtmlService
from cropsflow_dom.html_dom.actions.html_select_first_action import HTMLSelectFirstAction


@pytest.fixture
def html_content():
    return """
    <html>
        <body>
            <div class="item">Item 1</div>
            <div class="item">Item 2</div>
            <div class="item">Item 3</div>
            <span id="unique">Hello</span>
        </body>
    </html>
    """


@pytest.fixture
def html_service():
    return HtmlService()


@pytest.fixture
def context(html_content, html_service):
    return HTMLTaskContext(html_service.parse(html_content))


@pytest.mark.asyncio
async def test_select_first_with_css_selector(html_service, context):
    action = HTMLSelectFirstAction(html_service)
    options = {'css': '.item'}
    result = await action.run(context=context, options=options)
    assert isinstance(result, HTMLTaskContext)
    assert result.element.text == 'Item 1'


@pytest.mark.asyncio
async def test_select_first_with_xpath_selector(html_service, context):
    action = HTMLSelectFirstAction(html_service)
    options = {'xpath': '//div'}
    result = await action.run(context, options)
    assert isinstance(result, HTMLTaskContext)
    assert result.element.text == 'Item 1'


@pytest.mark.asyncio
async def test_select_first_with_invalid_css(html_service, context):
    action = HTMLSelectFirstAction(html_service)
    options = {'css': '.not-exist'}
    result = await action.run(context, options)
    # Should return the same context if no elements found
    assert result is context


@pytest.mark.asyncio
async def test_select_first_with_invalid_xpath(html_service, context):
    action = HTMLSelectFirstAction(html_service)
    options = {'xpath': '//nothing'}
    result = await action.run(context, options)
    # Should return the same context if no elements found
    assert result is context


@pytest.mark.asyncio
async def test_select_first_with_no_selector(html_service, context):
    action = HTMLSelectFirstAction(html_service)
    options = {}  # No selectors
    result = await action.run(context, options)
    # Should return the same context if no elements specified
    assert result is context
