import pdfplumber

class PDFLoader(object):
    def __init__(self,pdf_path):
        self.pdf_path = pdf_path
        self.buffer = None
    
    def load(self):
        if self.buffer:
            return self.buffer
        else:
            self.buffer = ""
            with pdfplumber.open(self.pdf_path) as pdf:
                for page in pdf.pages:
                    words = page.extract_words(keep_blank_chars=True, y_tolerance=0, x_tolerance = 1)
                    mid_x = (page.width/2)
                    left_words = []
                    right_words = []
                    for word in words:
                        x = int(word['x0'])
                        if x < mid_x:
                            left_words.append(word['text'])
                        else:
                            right_words.append(word['text'])
                    self.buffer += " ".join(left_words)
                    self.buffer += " ".join(right_words)
        return self.buffer