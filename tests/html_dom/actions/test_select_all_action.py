import pytest
from lxml import html
from typing import Dict, Any
from unittest.mock import AsyncMock

from cropsflow_dom.html_dom.actions import HTMLSelectAllAction
from cropsflow_dom.html_dom.services.html_service import HtmlService
from cropsflow_dom.html_dom.html_context import HTMLTaskContext


@pytest.fixture
def html_content():
    return """
    <html>
        <body>
            <div class="item">Item 1</div>
            <div class="item">Item 2</div>
            <div class="item">Item 3</div>
        </body>
    </html>
    """


@pytest.fixture
def html_service():
    return HtmlService()


@pytest.fixture
def context(html_content, html_service):
    return HTMLTaskContext(element=html_service.parse(html_content))


@pytest.mark.asyncio
async def test_select_all_with_css_selector(context, html_service):
    action = HTMLSelectAllAction(html_service)
    action.next = AsyncMock()

    options: Dict[str, Any] = {'css': '.item'}
    result = await action.run(context, options)

    assert isinstance(result, HTMLTaskContext)
    assert action.next.call_count == 3

    # Verify each call used XMLTaskContext
    for call_args in action.next.call_args_list:
        assert isinstance(call_args.args[0], HTMLTaskContext)


@pytest.mark.asyncio
async def test_select_all_with_xpath_selector(context, html_service):
    action = HTMLSelectAllAction(html_service)
    action.next = AsyncMock()

    options: Dict[str, Any] = {'xpath': '//div[@class="item"]'}
    result = await action.run(context, options)

    assert isinstance(result, HTMLTaskContext)
    assert action.next.call_count == 3


@pytest.mark.asyncio
async def test_select_all_with_no_matches(context, html_service):
    action = HTMLSelectAllAction(html_service)
    action.next = AsyncMock()

    options: Dict[str, Any] = {'css': '.not-exist'}
    result = await action.run(context, options)

    assert isinstance(result, HTMLTaskContext)
    action.next.assert_not_called()


@pytest.mark.asyncio
async def test_select_all_with_both_selectors(context, html_service):
    action = HTMLSelectAllAction(html_service)
    action.next = AsyncMock()

    options: Dict[str, Any] = {
        'css': '.item',
        'xpath': '//div[@class="item"]'
    }
    result = await action.run(context, options)

    # CSS finds 3, XPath finds 3 → total of 6 if not deduped
    assert isinstance(result, HTMLTaskContext)
    assert action.next.call_count == 6


@pytest.mark.asyncio
async def test_run_with_no_selectors(context, html_service):
    action = HTMLSelectAllAction(html_service)
    action.next = AsyncMock()

    options = {}
    result = await action.run(context, options)

    assert isinstance(result, HTMLTaskContext)
    action.next.assert_not_called()
