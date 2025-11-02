from translate import Translator
from collections import defaultdict
from aiyandex import gpt

class TextAnalysis():   


    memory = defaultdict(list)


    def __init__(self, text, owner):
        TextAnalysis.memory[owner].append(self)
        self.text = text
        self.translation = self.__translate(self.text, "ru", "en")
        self.response = self.get_answer(self.text)


    def get_answer(self, text):
        res = gpt(text)
        return res


    def __translate(self, text, from_lang, to_lang):
        try:
            translator = Translator(from_lang=from_lang, to_lang=to_lang)
            translation = translator.translate(text)
            return translation
        except:
            return "Перевод не удался"