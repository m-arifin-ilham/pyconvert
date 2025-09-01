# app.py

import argparse
import markdown
import os

def markdown_to_html(input_path, output_path):
    """
    Converts a Markdown file to an HTML file.
    """
    try:
        with open(input_path, 'r', encoding='utf-8') as md_file:
            md_content = md_file.read()
    except FileNotFoundError:
        print(f"Error: The input file '{input_path}' was not found.")
        return

    html_content = markdown.markdown(md_content)

    with open(output_path, 'w', encoding='utf-8') as html_file:
        html_file.write(html_content)

    print(f"Successfully converted '{input_path}' to '{output_path}'.")

def main():
    """
    Parses command-line arguments and runs the conversion.
    """
    parser = argparse.ArgumentParser(description="Convert Markdown files to HTML.")
    parser.add_argument("input_path", help="Path to the input Markdown file.")
    parser.add_argument("output_path", help="Path to the output HTML file.")
    
    args = parser.parse_args()

    markdown_to_html(args.input_path, args.output_path)


if __name__ == "__main__":
    main()