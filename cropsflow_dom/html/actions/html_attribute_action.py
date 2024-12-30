from typing import Dict, Any

from cropsflow.common import Action, action, option, TaskContext

from ..contexts import HTMLTaskContext


@action(selector='html-attribute')
@option(key='name', meta_type=str, default=None)
@option(key='xpath', meta_type=str, default=None)
class HTMLAttributeAction(Action):
    async def run(self, context: HTMLTaskContext, options: Dict[str, Any] = {}) -> TaskContext:
        name: str = options.get('name')
        xpath: str = options.get('xpath', None)
        self.set_data(context.get_attribute(attribute=name, xpath=xpath))
        await self.next()
