class SonlarniAjratish:
    def __init__(self, sonlar):
        self.sonlar = sonlar
        self.juft_sonlar = []
        self.toq_sonlar = []

    def ajratish(self):
        for son in self.sonlar:
            if son % 2 == 0:
                self.juft_sonlar.append(son)
            else:
                self.toq_sonlar.append(son)
        return self.juft_sonlar, self.toq_sonlar

    def qaytarish(self):
        return {
            "juft_sonlar": self.juft_sonlar,
            "toq_sonlar": self.toq_sonlar
        }

class AsosiyDastur:
    def __init__(self):
        self.sonlar = []

    def inputni_qabul_qilish(self):
        n = int(input("Sonlar sonini kiriting: "))
        for i in range(n):
            son = int(input(f"{i+1}-sonni kiriting: "))
            self.sonlar.append(son)
        return self.sonlar

    def boshlash(self):
        sonlar = self.inputni_qabul_qilish()
        ajratish = SonlarniAjratish(sonlar)
        ajratish.ajratish()
        natija = ajratish.qaytarish()
        print("Juft sonlar: ", natija["juft_sonlar"])
        print("Toq sonlar: ", natija["toq_sonlar"])

if __name__ == "__main__":
    dastur = AsosiyDastur()
    dastur.boshlash()