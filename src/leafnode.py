from htmlnode import HTMLNode

class LeafNode(HTMLNode) :
    def __init__(self, tag:string, value:string, props:dict(string,string)=None) :
        super().__init__(tag,value,[],props)

    def to_html(self):
        if self.value == None :
            raise ValueError("all leafnodes must have a value")
        if self.tag == None :
            return self.value
        
        propstr = self.props_to_html()
        # print(f"PROPSTR: {propstr}")
        return f"<{self.tag}{propstr}>{self.value}</{self.tag}>"

    def __eq__(self, other:TextNode) :
        return self.tag == other.tag and self.value == other.value and self.children == other.children and self.props == other.props

    def __repr__(self) :
        return f"HTMLNode({self.tag}, {self.value}, {self.props_to_html()})"




