import re
import pymupdf4llm


class PdfReader:

    # initializing our pdf reader class
    def __init__(self, path="./claude_policy_example.pdf"):
        '''
            starting our class Reader which has to take the path of the pdf we want to read
        '''
        self.path = path
        self.markdown_text = ""

    # extracting from pdf to markdown
    def extract_markdown(self, output_path=None):
        '''
            converting the pdf into markdown (keeps headings, lists and tables)
            and saving it to a .md file if output_path is given
        '''
        md_text = pymupdf4llm.to_markdown(self.path)
        md_text = re.sub(r'[ \t]+\n', '\n', md_text)      # 1. remove trailing spaces on each line
        md_text = re.sub(r'\n{3,}', '\n\n', md_text)      # 2. collapse extra blank lines
        md_text = md_text.strip()
        print(f"Successfully extracted markdown. Total characters: {len(md_text)}")
        self.markdown_text = md_text

        if output_path:
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(md_text)
            print(f"Saved markdown to {output_path}")
        return md_text

    def extract_small_portion_of_the_pdf(self, min=0, max=None):
        '''
            showing a portion of the markdown to allow the user to see what it looks like
        '''
        if self.markdown_text == "":
            self.extract_markdown()
        return self.markdown_text[min:max]

    def get_paragraphs(self):
        '''
            returns a list of paragraphs (blocks separated by a blank line) from the markdown
        '''
        if self.markdown_text == "":
            self.extract_markdown()
        return [p.strip() for p in self.markdown_text.split('\n\n') if p.strip()]


###############
# example to Run to make sure the class is good
###############

#pdf_reader = PdfReader(path="./claude_policy_example.pdf")
#pdf_reader.extract_markdown(output_path="./claude_policy_example.md")
#print(pdf_reader.extract_small_portion_of_the_pdf(max=2000))
#print(pdf_reader.get_paragraphs()[:3])
