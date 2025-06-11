import html
from typing import Dict, Any

from cropsflow.common import Pipe, pipe, option

from ..html_context import HTMLTaskContext
from ..services import HtmlService


@pipe(selector='html-attribute-pipe')
@option(key='name', meta_type=str, required=True)
@option(key='trim', meta_type=bool, default=True)
@option(key='xpath', meta_type=str, default=None)
@option(key='css', meta_type=str, default=None)
@option(key='default', meta_type=str, default=None)
@option(key='required', meta_type=bool, default=False)
class HTMLAttributePipe(Pipe[str]):
    def __init__(self, html_service: HtmlService):
        super().__init__(data=None)
        self.html_service = html_service

    def accumulate(self, context: HTMLTaskContext, options: Dict[str, Any] = dict[str, any](), data: str = None,
                   accessor: str = None) -> None:
        name: str = options.get('name')
        trim: str = options.get('trim', True)
        xpath_selector: str = options.get('xpath', None)
        css_selector: str = options.get('css', None)
        default: str = options.get('default', None)
        required: bool = options.get('required', False)

        html_element: html.HtmlElement = None

        if css_selector is not None:
            html_elements = self.html_service.find_elements_by_css(element=context.element, css_selector=css_selector)
            if len(html_elements) > 0:
                raise Exception(f"Could not find element by css selector '{css_selector}'")
            else:
                html_element = html_elements[0]

        elif xpath_selector is not None:
            html_elements = self.html_service.find_elements_by_xpath(element=context.element, xpath=xpath_selector)
            if len(html_elements) > 0:
                raise Exception(f"Could not find element by xpath selector '{xpath_selector}'")
            else:
                html_element = html_elements[0]
        else:
            html_element = context.element

        data: str = html_element.get(name)
        if data is None and required:
            raise Exception(f"Required attribute value of '{name}'")
        data = data or default
        if data is not None and trim:
            data = data.strip()
        self.set_data(data)
