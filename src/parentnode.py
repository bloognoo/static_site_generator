from htmlnode import HTMLNode

class ParentNode(HTMLNode) :
    def __init__(self, tag:string, children:list(string),  props:dict(string,string)=None) :
        super().__init__(tag,None,children,props)

    def to_html(self):
        if self.tag == None :
            raise ValueError("all parentnodes must have a tag")
        if self.children == None :
            raise ValueError("all parentnodes must have children")
        
        childstr = ""
        for child in self.children :
            childstr += f"{child.to_html()}"
        # print(f"CHILDSTR: {childstr}")
        propstr = self.props_to_html()
        # print(f"PROPSTR: {propstr}")
        return f"<{self.tag}{propstr}>{childstr}</{self.tag}>"

    def __eq__(self, other:TextNode) :
        return self.tag == other.tag and self.value == other.value and self.children == other.children and self.props == other.props

    def __repr__(self) :
        return f"HTMLNode({self.tag}, {self.value}, {self.props_to_html()})"





