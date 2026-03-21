from pdf_loader import PDFLoader
from llm_connector import LLMConnector
from result_dump import ResultDump

class PaperAgent(object):
    def __init__(self,pdf_path,output_path):
        self.pdf_path = pdf_path
        self.output_path = output_path
        self.pdf_loader = PDFLoader(pdf_path)
        self.llm = LLMConnector()
        self.result_dump = ResultDump(output_path)

        #给大模型设置系统消息，让他知道自己的角色身份。
        self.llm.update_long_memory({
            "role":"system",
            "content":"你是一个学术论文助手，帮我理解和分析论文。所有的输出都采用 markdown 格式。"
        })
        #清洗后的文本
        self.polished_text = ""
        self.SEG_LEN = 5000
        self.SEG_COUNT = 4

        #对pdf做一个清洗。前**个字符
    def polish_pdf(self):
        #每次提取5000个字符，提取4段自然段，每段交给大模型polish
        #读取pdf
        raw_text = self.pdf_loader.load() 
        #分段
        segments = []
        for i in range(0,min(len(raw_text),self.SEG_LEN*self.SEG_COUNT),self.SEG_LEN):
            segments.append(raw_text[i:i+self.SEG_LEN])
        #对于每一个分段，需要交给大模型去polish 
        for seg in segments:
            #f-string
            res = self.llm.request(f"这是一段从pdf中提取的文本，可能存在不连贯或者识别错误，请你在尽可能不改变原文的前提下清洗它，注意上下文连贯，仅返回清洗后的文字即可{seg}")
            self.polished_text += res + "\n"
            print(f"润色结果:\n{res}")
            
    #写请求，选出研究问题
    def pick_research_questions(self):
        resp = self.llm.request("请你整理出这篇文章关注的研究问题，注意提炼问题的本质，这些问题为什么重要，存在什么困难？请输出至少10个可能的答案。")
        print(f"研究问题:\n{resp}")
        #有一个反思的过程
        resp = self.llm.request("请你结合原文选出上述可能中最贴切的三个。")
        print(f"最贴切的研究问题:\n{resp}")
        #把反思的结果加到长期记忆，在这之前要清空短期记忆
        self.llm.clear_short_memory()
        self.llm.update_long_memory({
            "role":"user",
            "content":f"经过分析，本文最重要的研究问题是:\n{resp}。"
        })
        self.result_dump.dump(f"#本文主要研究问题 \n\n{resp}")

    def pick_reasearch_methods(self):
        resp = self.llm.request("请你根据原文以及整理出的研究问题，提炼出这篇文章关于研究问题的解决方法")
        print(f"研究方法：\n{resp}")
        self.result_dump.dump(f"#本文关键研究方法 \n\n{resp}")

    #为上面的函数写一个调用方法
    def read_it(self):
        self.polish_pdf()
        self.pick_research_questions()
        self.pick_reasearch_methods()