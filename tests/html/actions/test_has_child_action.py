import pytest
from lxml import html

from cropsflow_dom.html.actions.html_has_child_action import HTMLHasChildAction
from cropsflow_dom.html import HTMLTaskContext
from cropsflow_dom.html.services.html_service import HtmlService


@pytest.fixture
def html_service():
    return HtmlService()


@pytest.fixture
def html_element():
    return html.fromstring("""
        <html>
            <body>
                <div class="target" id="div1"><span>Hello</span></div>
                <div class="not-target"><p>Other</p></div>
            </body>
        </html>
    """)


@pytest.fixture
def context(html_element):
    return HTMLTaskContext(element=html_element)


@pytest.mark.asyncio
async def test_has_child_with_css_match(html_service, context):
    action = HTMLHasChildAction(html_service=html_service)
    context = await action.run(context, options={"css": ".target"})

    assert isinstance(context, HTMLTaskContext)
    assert context.element.get("id") == "div1"


@pytest.mark.asyncio
async def test_has_child_with_xpath_match(html_service, context):
    action = HTMLHasChildAction(html_service=html_service)
    result = await action.run(context, options={"xpath": "//div[@id='div1']"})

    assert isinstance(result, HTMLTaskContext)
    assert result.element.get("id") == "div1"


@pytest.mark.asyncio
async def test_has_child_with_both_selectors(css_xpath_match=True, html_service=HtmlService()):
    html_str = """
        <html>
            <body>
                <div class="target" id="match1"><p>Text</p></div>
                <div id="fallback"><span>Alt</span></div>
            </body>
        </html>
    """
    element = html.fromstring(html_str)
    context = HTMLTaskContext(element=element)
    action = HTMLHasChildAction(html_service)

    result = await action.run(context, options={
        "css": ".target",
        "xpath": "//div[@id='fallback']"
    })

    # CSS runs first; XPath overrides if present
    assert isinstance(result, HTMLTaskContext)
    assert result.element.get("id") == "fallback"


@pytest.mark.asyncio
async def test_has_child_with_no_match(html_service, context):
    action = HTMLHasChildAction(html_service=html_service)
    result = await action.run(context, options={"css": ".not-found"})

    assert result is context  # fallback to original context


@pytest.mark.asyncio
async def test_has_child_with_no_selectors(html_service, context):
    action = HTMLHasChildAction(html_service=html_service)
    result = await action.run(context, options={})

    assert result is context
