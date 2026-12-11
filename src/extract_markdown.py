import re

def extract_markdown_images(markdown:string) -> tuple(string,string) :
    matches = re.findall(r"!\[(.+?)\]\((.+?)\)",markdown)
    # print(f"MATCHES: {matches}")
    return matches

def extract_markdown_links(markdown:string) -> tuple(string,string) :
    matches = re.findall(r"(?<!!)\[(.+?)\]\((.+?)\)",markdown)
    # print(f"MATCHES: {matches}")
    return matches
