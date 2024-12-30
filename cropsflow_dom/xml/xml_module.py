from cropsflow.common.decorators import module

from cropsflow_dom.xml import XMLTextAction, XMLSelectAllAction, XMLAttributeAction


@module(
    declarations=[XMLAttributeAction, XMLSelectAllAction, XMLTextAction],
    exports=[XMLAttributeAction, XMLSelectAllAction, XMLTextAction]
)
class XMLModule:
    pass
