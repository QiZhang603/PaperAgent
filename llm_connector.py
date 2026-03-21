from openai import OpenAI
from config import Config
class LLMConnector(object):
    def __init__(self):
        #把Config这个类给它实例化
        self.config = Config()
        #和大模型创立连接
        self.client = OpenAI(api_key=self.config.api_key, base_url=self.config.base_url)
        #管理内存
        self.short_memory = []
        self.long_memory = []

    #管理短期记忆的函数
    def clear_short_memory(self):
        self.short_memory = []
    
    #管理长期记忆的函数
    def update_long_memory(self,message):
        self.long_memory.append(message)
    
    #然后发起管理长短期记忆的函数
    #content是我们向大模型提的内容
    def request(self,content):
        self.short_memory.append({
            "role":"user",
            "content":content
        })
        #组装message
        messages = self.short_memory + self.long_memory
        #发送请求，参考官方文档“首次调用api”
        response = self.client.chat.completions.create(
            model = self.config.model,
            messages=messages,
            stream=False
        )
        resp_msg = response.choices[0].message
        #更新短期记忆
        self.short_memory.append(resp_msg)
        return resp_msg.content