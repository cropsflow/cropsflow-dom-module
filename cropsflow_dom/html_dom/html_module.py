from cropsflow.common.decorators import module

from .actions import HTMLHasChildAction, HTMLSelectAllAction, HTMLSelectFirstAction
from .pipes import HTMLAttributePipe, HTMLTextContentPipe
from .services import HtmlService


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
