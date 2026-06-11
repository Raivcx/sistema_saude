#funções para ler numeros float escritos com , e .
#validação de numero inteiro com try
#interpreta s e n, como sim e não.

def ler_inteiro(mensagem):
    while True:
        valor = input(mensagem).strip()
        try:
            return int(valor)
        except ValueError:
            print("Digite um numero inteiro valido.")


def ler_float(mensagem):
    while True:
        valor = input(mensagem).strip().replace(",", ".")
        try:
            numero = float(valor)
            if numero <= 0:
                print("Digite um numero maior que zero.")
            else:
                return numero
        except ValueError:
            print("Digite um numero valido.")


def ler_sim_nao(mensagem):
    while True:
        valor = input(mensagem).strip().lower()
        if valor in ["s", "sim"]:
            return True
        if valor in ["n", "nao", "não"]:
            return False
        print("Digite s ou n.")
