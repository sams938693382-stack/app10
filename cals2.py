class Telefon:
    def __init__(self, model, xotira):
        self.model = model
        self.xotira = xotira

    def add_xotira(self, gb):
        self.xotira += gb
        print(f" {gb}GB qoshildi")

    def info(self):
        print(f" {self.model}")
        print(f" Xotira: {self.xotira}GB")


tel = Telefon("Samsung", 64)

tel.add_xotira(32)
tel.add_xotira(64)

tel.info()
