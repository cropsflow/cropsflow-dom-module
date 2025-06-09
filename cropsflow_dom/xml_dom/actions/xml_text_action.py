from typing import Dict, Any

from cropsflow.common import Action, action, option, TaskContext

from ..xml_task_context import XMLTaskContext


@action(selector='html-attribute')
@option(key='xpath', meta_type=str, default=None)
class XMLTextAction(Action):
    async def run(self, context: XMLTaskContext, options: Dict[str, Any] = {}) -> TaskContext:
        xpath: str = options.get('xpath', None)
        self.set_data(context.get_text(xpath=xpath))
        await self.next()
