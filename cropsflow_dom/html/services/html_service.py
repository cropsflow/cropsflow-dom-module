from typing import Optional, List

from cropsflow.common import service, InjectionScope
from lxml import html


@service(scope=InjectionScope.TRANSIENT)
class HtmlService:
    @classmethod
    def get_element_by_id(self, element: html.HtmlElement, id: str) -> Optional[html.HtmlElement]:
        """Finds an element by its ID attribute."""
        return element.get_element_by_id(id)

    @classmethod
    def find_elements_by_tag(self, element: html.HtmlElement, tag_name: str) -> List[html.HtmlElement]:
        """Finds all elements with a specific tag."""
        return element.findall(f".//{tag_name}")

    @classmethod
    def find_elements_by_class(self, element: html.HtmlElement, class_name: str) -> List[html.HtmlElement]:
        """Finds all elements with a specific class name."""
        return element.xpath(f"//*[contains(concat(' ', normalize-space(@class), ' '), ' {class_name} ')]")

    @classmethod
    def find_elements_by_xpath(self, element: html.HtmlElement, xpath: str) -> List[html.HtmlElement]:
        """Finds elements using an XPath expression."""
        return element.xpath(xpath)

    @classmethod
    def find_elements_by_css(self, element: html.HtmlElement, css_selector: str) -> List[html.HtmlElement]:
        """Finds elements using a CSS selector."""
        return element.cssselect(css_selector)

    @classmethod
    def get_text(self, element: html.HtmlElement) -> str:
        """Extracts all text content from the HTML document."""
        return element.text_content()

    @classmethod
    def set_attribute(self, element: html.HtmlElement, xpath: str, attribute: str, value: str) -> None:
        """Sets an attribute for elements matching an XPath expression."""
        elements = self.find_elements_by_xpath(xpath)
        for el in elements:
            el.set(attribute, value)

    @classmethod
    def get_attribute(self, element: html.HtmlElement, xpath: str, attribute: str) -> Optional[str]:
        """Gets the value of an attribute from the first element matching an XPath expression."""
        element = self.find_elements_by_xpath(xpath)
        return element[0].get(attribute) if element else None

    @classmethod
    def remove_element(self, element: html.HtmlElement, xpath: str) -> None:
        """Removes elements matching an XPath expression."""
        elements = self.find_elements_by_xpath(xpath)
        for el in elements:
            el.getparent().remove(el)

    @classmethod
    def append_element(self, element: html.HtmlElement, parent_xpath: str, tag: str, text: Optional[str] = None, **attributes) -> html.HtmlElement:
        """Appends a new element to a parent element identified by an XPath expression."""
        parent = self.find_elements_by_xpath(parent_xpath)
        if not parent:
            raise ValueError("Parent element not found.")

        new_element = html.Element(tag, **attributes)
        if text:
            new_element.text = text
        parent[0].append(new_element)
        return new_element

    @classmethod
    def to_string(self, element: html.HtmlElement, pretty_print: bool = True) -> str:
        """Serializes the HTML content to a string."""
        return html.tostring(element, pretty_print=pretty_print, encoding="unicode")