from cropsflow.common.decorators import module

from .actions import XMLTextAction, XMLSelectAllAction, XMLAttributeAction


@module(
    declarations=[XMLAttributeAction, XMLSelectAllAction, XMLTextAction],
    exports=[XMLAttributeAction, XMLSelectAllAction, XMLTextAction]
)
class XMLModule:
    pass
