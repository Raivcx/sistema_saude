from datetime import datetime

#função que define data e horario atual.
def agora():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#cria cadastro de atendente
def criar_cliente(id_cliente, nome, telefone, prioridade, ativo=True):
    return {
        "id": id_cliente,
        "nome": nome,
        "telefone": telefone,
        "prioridade": prioridade,
        "ativo": ativo,
    }

#cria novo cadastro de atendente
def criar_atendente(id_atendente, nome):
    return {
        "id": id_atendente,
        "nome": nome,
        "disponivel": True,
    }

#cria novo atendimento
def criar_atendimento(id_atendimento, cliente_id, prioridade):
    return {
        "id": id_atendimento,
        "cliente_id": cliente_id,
        "atendente_id": None,
        "prioridade": prioridade,
        "status": "aguardando",
        "data_abertura": agora(),
        "data_inicio": None,
        "data_finalizacao": None,
        "duracao": None,
    }
