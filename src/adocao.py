from abc import ABC, abstractmethod


class RegraTaxa(ABC):
    @abstractmethod
    def calcular(self, valor_base: float) -> float:
        pass


class AdocaoNormal(RegraTaxa):
    def calcular(self, valor_base: float) -> float:
        return float(valor_base)


class AdocaoPetIdoso(RegraTaxa):
    def calcular(self, valor_base: float) -> float:
        return 0.0


class AdocaoDupla(RegraTaxa):
    def calcular(self, valor_base: float) -> float:
        return round(float(valor_base) * 0.8, 2)


class SistemaAdocao:
    def __init__(self, regra: RegraTaxa):
        self.regra = regra
        self.adotados: list[str] = []

    def realizar_adocao(self, nome_pet: str, adotante: str, vacinado: bool, valor_base: float) -> dict:
        if not vacinado:
            raise ValueError("O pet ainda não foi vacinado!")

        if nome_pet in self.adotados:
            raise ValueError("Este pet já foi adotado!")

        self.adotados.append(nome_pet)
        valor_final = self.regra.calcular(valor_base)

        return {
            "pet": nome_pet,
            "adotante": adotante,
            "valor": valor_final,
            "status": "Adotado",
        }
