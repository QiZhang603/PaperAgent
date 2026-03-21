
class ResultDump(object):
    def __init__(self,output_path):
        self.output_path = output_path

    def dump(self,content):
        with open(self.output_path,'a',encoding='utf-8') as f:
            f.write("\n" + content + "\n")