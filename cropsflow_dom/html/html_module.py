from cropsflow.common.decorators import module

from cropsflow_dom.html import HTMLAttributeAction, HTMLSelectAllAction, HTMLTextAction


@module(
    declarations=[HTMLAttributeAction, HTMLSelectAllAction, HTMLTextAction],
    exports=[HTMLAttributeAction, HTMLSelectAllAction, HTMLTextAction]
)
class HTMLModule:
    pass
