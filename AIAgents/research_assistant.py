class Agnet:
    def __init__(self,llm,tools=None):
        self.llm = llm
        self.tools = tools or {}
        self.memory = []
        self.state={}
    
    def persive():
        #Process and understand input
        pass
    def reason():
        #Decide what action to execute
        pass
    def act():
        #Execute choosen action
        pass
    def run():
        #Main Execution Loop
        pass


def create_tool_system():
    tools={
        'url_fetch':url_fetch_function,
        'search':web_search_function,
        'text_summarizer':text_summarization_function,
    }
    return tools
