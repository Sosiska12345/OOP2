class DocumentState:
    def chng(self, doc): pass

class DraftState(DocumentState):
    def chng(self, doc):
        print("Черновик -> На проверке")
        doc.state = ModerationState()

class ModerationState(DocumentState):
    def chng(self, doc):
        print("На проверке -> Опубликован")
        doc.state = PublishedState()

class PublishedState(DocumentState):
    def chng(self, doc):
        print("Уже опубликован")

class Document:
    def __init__(self): self.state = DraftState()
    def next(self): self.state.chng(self)

if __name__ == "__main__":
    doc = Document()
    doc.next()
    doc.next()
    doc.next()