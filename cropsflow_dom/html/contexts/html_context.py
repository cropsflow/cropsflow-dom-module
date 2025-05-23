from dataclasses import dataclass

from cropsflow_dom.abstracts.dom_context import DOMTaskContext
from lxml import html

from dataclasses import dataclass
from typing import List, Optional, Union
from lxml import html


@dataclass
class HTMLTaskContext(DOMTaskContext[html.HtmlElement]):

    @staticmethod
    def fromstring(source: str) -> "HTMLTaskContext":
        """Parses an HTML string and returns an HTMLTaskContext."""
        return HTMLTaskContext(element=html.fromstring(source))

    @staticmethod
    def parse(path: str) -> "HTMLTaskContext":
        """Parses an HTML file and returns an HTMLTaskContext."""
        return HTMLTaskContext(element=html.parse(path).getroot())

    def get_element_by_id(self, id: str) -> Optional[html.HtmlElement]:
        """Finds an element by its ID attribute."""
        return self.element.get_element_by_id(id)

    def find_elements_by_tag(self, tag: str) -> List[html.HtmlElement]:
        """Finds all elements with a specific tag."""
        return self.element.findall(f".//{tag}") or []

    def find_elements_by_class(self, class_name: str) -> List[html.HtmlElement]:
        """Finds all elements with a specific class name."""
        return self.element.xpath(f"//*[contains(concat(' ', normalize-space(@class), ' '), ' {class_name} ')]") or []

    def find_elements_by_xpath(self, xpath: str) -> List[html.HtmlElement]:
        """Finds elements using an XPath expression."""
        return self.element.xpath(xpath) or []

    def find_elements_by_css(self, css_selector: str) -> List[html.HtmlElement]:
        """Finds elements using a CSS selector."""
        return self.element.cssselect(css_selector) or []

    def get_text(self) -> str:
        """Extracts all text content from the HTML document."""
        return self.element.text_content()

    def set_attribute(self, xpath: str, attribute: str, value: str) -> None:
        """Sets an attribute for elements matching an XPath expression."""
        elements = self.find_elements_by_xpath(xpath)
        for el in elements:
            el.set(attribute, value)

    def get_attribute(self, xpath: str, attribute: str) -> Optional[str]:
        """Gets the value of an attribute from the first element matching an XPath expression."""
        element = self.find_elements_by_xpath(xpath)
        return element[0].get(attribute) if element else None

    def remove_element(self, xpath: str) -> None:
        """Removes elements matching an XPath expression."""
        elements = self.find_elements_by_xpath(xpath)
        for el in elements:
            el.getparent().remove(el)

    def append_element(self, parent_xpath: str, tag: str, text: Optional[str] = None, **attributes) -> html.HtmlElement:
        """Appends a new element to a parent element identified by an XPath expression."""
        parent = self.find_elements_by_xpath(parent_xpath)
        if not parent:
            raise ValueError("Parent element not found.")

        new_element = html.Element(tag, **attributes)
        if text:
            new_element.text = text
        parent[0].append(new_element)
        return new_element

    def to_string(self, pretty_print: bool = True) -> str:
        """Serializes the HTML content to a string."""
        return html.tostring(self.element, pretty_print=pretty_print, encoding="unicode")
