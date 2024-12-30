from typing import Dict, Any

from cropsflow.common import Action, action, option, TaskContext

from ..contexts import HTMLTaskContext


@action(selector='html-text')
@option(key='xpath', meta_type=str, default=None)
class HTMLTextAction(Action):
    async def run(self, context: HTMLTaskContext, options: Dict[str, Any] = {}) -> TaskContext:
        xpath: str = options.get('xpath', None)
        self.set_data(context.get_text(xpath=xpath))
        await self.next()
