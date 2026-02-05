from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("There is no tag")
        if self.children is None:
            raise ValueError("There are no children")
        
        children_result = ""
        for child in self.children:
            result = child.to_html()
            children_result += result

        if self.props:
            return f"<{self.tag}{self.props_to_html()}>{children_result}</{self.tag}>"
        else:
            return f"<{self.tag}>{children_result}</{self.tag}>"

        