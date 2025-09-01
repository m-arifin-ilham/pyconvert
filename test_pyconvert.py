# tests.py

import pytest
import os
import tempfile
from app import markdown_to_html # This import will fail initially

@pytest.fixture
def temp_files():
    """
    Create a temporary markdown file and a temporary output file.
    """
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.md') as f:
        md_content = "# Hello World\n\nThis is a **test**."
        f.write(md_content)
        md_path = f.name
    
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.html') as f:
        html_path = f.name

    yield md_path, html_path

    os.remove(md_path)
    os.remove(html_path)

def test_markdown_to_html_conversion(temp_files):
    """
    Test if the function correctly converts a Markdown file to an HTML file.
    """
    md_path, html_path = temp_files
    
    markdown_to_html(md_path, html_path)
    
    assert os.path.exists(html_path)
    
    with open(html_path, 'r') as f:
        html_content = f.read()
    
    expected_html = "<h1>Hello World</h1>\n<p>This is a <strong>test</strong>.</p>"
    assert expected_html in html_content