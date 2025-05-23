from typing import Dict, Any

from cropsflow.common import Action, action, option, TaskContext

from ..contexts import HTMLTaskContext
from cropsflow_dom.xml import XMLTaskContext


@action(selector='html-select_all')
@option(key='xpath', meta_type=str, default=None)
@option(key='css', meta_type=str, default=None)
class HTMLSelectAllAction(Action):
    async def run(self, context: HTMLTaskContext, options: Dict[str, Any] = {}) -> TaskContext:
        xpath_selector: str = options.get('xpath', None)
        css_selector: str = options.get('css', None)

        html_elements = []

        if css_selector is not None:
            html_elements = context.find_elements_by_css(css_selector=css_selector)
        if xpath_selector is not None:
            html_elements = context.find_elements_by_xpath(xpath_selector=xpath_selector)

        for element in html_elements:
            await self.next(XMLTaskContext(element=element))
