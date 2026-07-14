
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
