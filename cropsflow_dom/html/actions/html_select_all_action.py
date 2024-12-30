from typing import Dict, Any

from cropsflow.common import Action, action, option, TaskContext

from ..contexts import HTMLTaskContext
from cropsflow_dom.xml import XMLTaskContext


@action(selector='html-select_all')
@option(key='xpath', meta_type=str, default=None)
class HTMLSelectAllAction(Action):
    async def run(self, context: HTMLTaskContext, options: Dict[str, Any] = {}) -> TaskContext:
        xpath: str = options.get('xpath', None)
        for element in context.find_elements_by_xpath(xpath):
            await self.next(XMLTaskContext(element=element))
        await self.next()
