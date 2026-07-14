
class HTMLNode():
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def prop_to_html(self):
        if self.props is None:
            return ''
        html_string = ''
        for prop in self.props:
            html_string += ' ' + prop + '="' + self.props[prop] + '"'
        return html_string

    def __repr__(self):
        return f"HTML Tag: {self.tag}, HTML value: {self.value}, HTML children: {self.children}, HTML props: {self.props}"

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value is None:
            raise ValueError

        if self.tag is None:
            return self.value

        return f"<{self.tag}{self.prop_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"HTML Tag: {self.tag}, HTML value: {self.value}, HTML props: {self.props}"

