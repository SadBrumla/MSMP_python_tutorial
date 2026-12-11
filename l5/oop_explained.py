class Pes:
    def __init__(self,jmeno,hlasitost):
        self.jmeno = jmeno
        self.hlasitost = hlasitost

    def stekni(self, ):
        print(self.hlasitost * "haf ")

rex = Pes(jmeno="Rex", hlasitost=5)
rex.stekni()