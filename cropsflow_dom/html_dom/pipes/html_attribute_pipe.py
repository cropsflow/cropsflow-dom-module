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
class HTMLAttributePipe(Pipe[str]):
    def __init__(self, html_service: HtmlService):
        super().__init__(data=None)
        self.html_service = html_service

    def accumulate(self, context: HTMLTaskContext, options: Dict[str, Any] = dict[str, any](), data: str = None, accessor: str = None) -> None:
        name: str = options.get('name')
        trim: str = options.get('trim', True)
        xpath_selector: str = options.get('xpath', None)
        css_selector: str = options.get('css', None)
        default: str = options.get('default', None)

        html_element: html.HtmlElement = None

        if css_selector is not None:
            html_elements = self.html_service.find_elements_by_css(element=context.element, css_selector=css_selector)
            html_element = html_elements[0] if len(html_elements) > 0 else None
        elif xpath_selector is not None:
            html_elements = self.html_service.find_elements_by_xpath(element=context.element, xpath=xpath_selector)
            html_element = html_elements[0] if len(html_elements) > 0 else None
        else:
            html_element = context.element

        if html_element is not None:
            data: str = html_element.get(name) or default
            self.set_data(data if not trim or not data else data.strip())
        else:
            self.set_data(default)
