class HTMLNode :
    def __init__(self, tag:string=None, value:string=None, children:list[HTMLNode]=None, props:dict[string,string]=None) :
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self) :
        raise NotImplementedError()

    def props_to_html(self) :
        out = ""
        if self.props == None :
            return out
        for prop in self.props :
            out += f" {prop}=\"{self.props[prop]}\""
        return out

    def __eq__(self, other:TextNode) :
        return self.tag == other.tag and self.value == other.value and self.children == other.children and self.props == other.props

    def __repr__(self) :
        out = f"HTMLNode({self.tag}, {self.value}, {self.props_to_html()}"
        if self.children != None :
            for child in self.children :
                out += self.children[child]
        out += ")"
        return out

