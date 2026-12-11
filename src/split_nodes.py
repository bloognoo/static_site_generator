from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter:str, text_type:TextType) -> list[TextNode]:
    new_nodes = [] 

    for old in old_nodes :
        if old.text_type != TextType.TEXT             :
            new_nodes.append(old)
        elif text_type == TextType.TEXT:
            new_nodes.append(old)
        else :
            ct = old.text.count(delimiter)
            if ct % 2 != 0 :
                raise Exception(f"Unpaired tags in text: {old.text}")
           
            frags = old.text.split(delimiter)

            for i in range(0, ct+1):
                if i%2 == 0:
                    # not delimited
                    new_nodes.append(TextNode(frags[i], TextType.TEXT))
                else :
                    new_nodes.append(TextNode(frags[i], text_type))

    return new_nodes

def split_nodes_image(old_nodes:list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old in old_nodes :
        images = []
        current_nodes = [old]
        images.expand(extract_markdown_images(old.text))

    for image in images :
        new_nodes.expand()
        
    images = extract_markdown_images(old) # or something
    
    return new_nodes

def split_nodes_link(old_nodes:list[TextNode]) -> list[TextNode]:
    new_nodes = [] 

    for old in old_nodes :
        if old.text_type != TextType.TEXT             :
            new_nodes.append(old)
        else :
            ct = old.text.count(delimiter)
            if ct % 2 != 0 :
                raise Exception(f"Unpaired tags in text: {old.text}")
           
            frags = old.text.split(delimiter)

            for i in range(0, ct+1):
                if i%2 == 0:
                    # not delimited
                    new_nodes.append(TextNode(frags[i], TextType.TEXT))
                else :
                    new_nodes.append(TextNode(frags[i], TextType.LINK))

    return new_nodes
