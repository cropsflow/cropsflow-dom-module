from typing import Dict, Any

from cropsflow import TaskContext, D
from cropsflow.common import Pipe, option, DataModel, pipe
from lxml import html

from ..contexts import HTMLTaskContext


@pipe(selector='html-attribute-pipe')
@option(key='name', meta_type=str, required=True)
@option(key='trim', meta_type=bool, default=True)
@option(key='xpath', meta_type=str, default=None)
@option(key='css', meta_type=str, default=None)
@option(key='default', meta_type=str, default=None)
class HTMLAttributePipe(Pipe[str]):

    def accumulate(self, context: HTMLTaskContext, options: Dict[str, Any] = {}, data: str = None, accessor: str = None) -> None:
        name: str = options.get('name')
        trim: str = options.get('trim', True)
        xpath_selector: str = options.get('xpath', None)
        css_selector: str = options.get('css', None)
        default: str = options.get('default', None)

        html_element: html.HtmlElement = None

        if css_selector is not None:
            html_element = context.find_elements_by_css(css_selector=css_selector)[0]
        if xpath_selector is not None:
            html_element = context.find_elements_by_xpath(xpath_selector=xpath_selector)[0]
        else:
            html_element = context.element

        if html_element:
            data: str = html_element.get(name) or default
            self.set_data(data if not trim or not data else data.strip())
        else:
            self.set_data(default)
