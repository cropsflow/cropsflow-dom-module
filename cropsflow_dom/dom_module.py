from cropsflow.common.decorators import module

from cropsflow_dom.html.html_module import HTMLModule
from cropsflow_dom.xml.xml_module import XMLModule


@module(
    imports=[HTMLModule, XMLModule],
    exports=[HTMLModule, XMLModule]
)
class DOMModule:
    pass
