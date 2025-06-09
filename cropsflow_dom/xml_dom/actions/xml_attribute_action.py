from typing import Dict, Any

from cropsflow.common import Action, action, option, TaskContext

from ..xml_task_context import XMLTaskContext


@action(selector='xml-attribute')
@option(key='name', meta_type=str, default=None)
@option(key='xpath', meta_type=str, default=None)
class XMLAttributeAction(Action):
    async def run(self, context: XMLTaskContext, options: Dict[str, Any] = {}) -> TaskContext:
        name: str = options.get('name')
        xpath: str = options.get('xpath', None)
        self.set_data(context.get_attribute(attribute=name, xpath=xpath))
        await self.next()
