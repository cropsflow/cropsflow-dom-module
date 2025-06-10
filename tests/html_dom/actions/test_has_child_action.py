import pytest
from lxml import html

from cropsflow_dom.html_dom.actions.html_has_child_action import HTMLHasChildAction
from cropsflow_dom.html_dom import HTMLTaskContext
from cropsflow_dom.html_dom.services.html_service import HtmlService


@pytest.fixture
def html_service():
    return HtmlService()


@pytest.fixture
def html_content():
    return """
    <!DOCTYPE html>
    <html>
        <body>
            <div id="div1" class="item">Item 1</div>
            <div class="item">Item 2</div>
            <div class="item">Item 3</div>
        </body>
    </html>
    """


@pytest.fixture
def html_element(html_content: str, html_service: HtmlService):
    return html_service.parse(html_content)


@pytest.fixture
def context(html_element):
    return HTMLTaskContext(element=html_element)


@pytest.mark.asyncio
async def test_has_child_with_css_match(html_service, context):
    action = HTMLHasChildAction(html_service=html_service)
    context = await action.run(context, options={"css": ".item"})

    assert isinstance(context, HTMLTaskContext)
    assert context.element is not None


@pytest.mark.asyncio
async def test_has_child_with_xpath_match(html_service, context):
    action = HTMLHasChildAction(html_service=html_service)
    result = await action.run(context, options={"xpath": '//*[@id="div1"]'})

    assert isinstance(result, HTMLTaskContext)
    assert result.element.get("id") == "div1"


@pytest.mark.asyncio
async def test_has_child_with_no_match(html_service, context):
    action = HTMLHasChildAction(html_service=html_service)
    result = await action.run(context, options={"css": ".not-found"})

    assert result is context  # fallback to original context


@pytest.mark.asyncio
async def test_has_child_with_no_selectors(html_service, context):
    action = HTMLHasChildAction(html_service=html_service)
    with pytest.raises(Exception):
        result = await action.run(context, options={})