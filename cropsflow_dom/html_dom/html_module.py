from cropsflow.common.decorators import module

from cropsflow_dom.html_dom.actions import HTMLHasChildAction, HTMLSelectAllAction, HTMLSelectFirstAction
from cropsflow_dom.html_dom.pipes import HTMLAttributePipe, HTMLTextContentPipe
from cropsflow_dom.html_dom.services import HtmlService


@module(
    providers=[HtmlService],
    declarations=[
        HTMLHasChildAction,
        HTMLSelectAllAction,
        HTMLSelectFirstAction,
        HTMLAttributePipe,
        HTMLTextContentPipe
    ],
    exports=[
        HTMLHasChildAction,
        HTMLSelectAllAction,
        HTMLSelectFirstAction,
        HTMLAttributePipe,
        HTMLTextContentPipe
    ]
)
class HTMLModule:
    pass
