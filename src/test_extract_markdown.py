import unittest
# from textnode import TextNode, TextType
from extract_markdown import extract_markdown_images, extract_markdown_links

class TestExtractMarkdown(unittest.TestCase):
    def test_extract_markdown_image_bad_desc(self):
        text = "This is text with an ![](https://i.imgur.com/zjjcJKZ.png)"
        expected = []
        matches = extract_markdown_images(text)
        self.assertListEqual(expected, matches)

    def test_extract_markdown_image_no_desc(self):
        text = "This is text with an !(https://i.imgur.com/zjjcJKZ.png)"
        expected = []
        matches = extract_markdown_images(text)
        self.assertListEqual(expected, matches)

    def test_extract_markdown_image_bad_path(self):
        text = "This is text with an ![image]()"
        expected = []
        matches = extract_markdown_images(text)
        self.assertListEqual(expected, matches)

    def test_extract_markdown_image_no_path(self):
        text = "This is text with an ![image]"
        expected = []
        matches = extract_markdown_images(text)
        self.assertListEqual(expected, matches)

    def test_extract_markdown_image(self):
        text = "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        expected = [("image", "https://i.imgur.com/zjjcJKZ.png")]
        matches = extract_markdown_images(text)
        self.assertListEqual(expected, matches)

    def test_extract_markdown_images(self):
        text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        expected = [("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")]
        matches = extract_markdown_images(text)
        self.assertEqual(expected,matches)

    def test_extract_markdown_link_bad_desc(self):
        text = "This is text with a link [](https://www.boot.dev)"
        expected = []
        matches = extract_markdown_links(text)
        self.assertEqual(expected,matches)

    def test_extract_markdown_link_no_desc(self):
        text = "This is text with a link (https://www.boot.dev)"
        expected = []
        matches = extract_markdown_links(text)
        self.assertEqual(expected,matches)

    def test_extract_markdown_link_bad_path(self):
        text = "This is text with a link [to boot dev]()"
        expected = []
        matches = extract_markdown_links(text)
        self.assertEqual(expected,matches)

    def test_extract_markdown_link_no_path(self):
        text = "This is text with a link [to boot dev]"
        expected = []
        matches = extract_markdown_links(text)
        self.assertEqual(expected,matches)

    def test_extract_markdown_link(self):
        text = "This is text with a link [to boot dev](https://www.boot.dev)"
        expected = [("to boot dev", "https://www.boot.dev")]
        matches = extract_markdown_links(text)
        self.assertEqual(expected,matches)

    def test_extract_markdown_links(self):
        text = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        expected = [("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")]
        matches = extract_markdown_links(text)
        self.assertEqual(expected,matches)

if __name__ == "__main__":
    unittest.main()


