import json
from datetime import date, datetime, timedelta
import calendar
import os
#from dateutil.relativedelta import relativedelta

def reescrever_json(d1):
    with open('data.json', 'w') as file:
        json.dump(d1, file, indent=4)

def abrir_json():
    with open('data.json', 'r') as file:
        data = json.load(file)
    return data

def dia_hoje():
    dia = date.today()
    return str(dia)

def calcular_dias_uteis(data_inicio, data_fim):
    dias_uteis = 0
    data_atual = data_inicio
    dias_que_faltam = 0
    while data_atual <= data_fim:
        if data_atual.weekday() < 5:  # Dias úteis são de segunda a sexta-feira (0 a 4)
            dias_uteis += 1
        if dias_uteis == 5:
            break
        dias_que_faltam += 1
        data_atual += timedelta(days=1)

    return dias_que_faltam

def proximo_mes(dia):
    dia = date.today()
    proximo_mes = dia + relativedelta(months=1)
    return proximo_mes


def mostrar_dados(d1):
    print("\n".join(f"{item}: {d1[item]}" for item in d1))
    print(f"Voce tem {dias.days} dias ate o pagamento e pode gastar {gasto_por_dia:.2f} por dia")

d1 = abrir_json()




#pega que dia é hoje
dia = date.today()

#atualiza o dia
if d1["dia de hoje"] != str(dia):
    d1["dia de hoje"] = str(dia)
    reescrever_json(d1)

#atualiza o proximo pagamento
if d1["proximo pagamento"] == str(dia):
    proximo_pagamento = input("Qual a data do proximo pagamento? ")
    pergunta = input(f"Você quer atualizar o próximo pagamento para {proximo_pagamento}? ")
    while pergunta.lower() != "sim":
        proximo_pagamento = input("Qual a data do proximo pagamento? ")
        pergunta = input(f"Você quer atualizar o próximo pagamento para {proximo_pagamento}? ")
    d1["proximo pagamento"] = proximo_pagamento

    saldo = int(input("Quanto voce recebeu no pagamento? "))
    pergunta = input(f"Você quer atualizar o saldo restante para {saldo}? ")
    while pergunta.lower() != "sim":
        saldo = int(input("Quanto voce recebeu no pagamento? "))
        pergunta = input(f"Você quer atualizar o saldo restante para {saldo}? ")
    d1["saldo restante"] += saldo
    reescrever_json(d1)

#perguntar o saldo restante caso não haja
if d1["saldo restante"] == 0:
    print("Voce nao tem saldo restante")
else:
    gasto = int(input("Quanto voce gastou hoje? "))
    pergunta = input(f"Você gastou {gasto} mesmo? ")
    while pergunta.lower() != "sim":
        gasto = int(input("Quanto voce gastou hoje? "))
        pergunta = input(f"Você gastou {gasto} mesmo? ")
    saldo_restante = int(d1["saldo restante"]) - gasto
    d1["saldo restante"] = (saldo_restante)
    reescrever_json(d1)

#atualiza o saldo restante caso seja negativo
if d1["saldo restante"] < 0:
    d1["saldo restante"] = 0
    reescrever_json(d1)

#quantos dias faltam para o pagamento
data_antes = date.fromisoformat(d1["proximo pagamento"])
dia_hoje = date.fromisoformat(d1["dia de hoje"])
dias = data_antes - dia_hoje


#calcular o gasto por dia
gasto_por_dia = int(d1["saldo restante"])/dias.days

mostrar_dados(d1)
x = input("Você quer rever os dados? (sim/não) ")

while x.lower() == "sim":
    mostrar_dados(d1)
    x = input("Você quer rever os dados? (sim/não) ")

#print("calculando dias uteis ate o pagamento: " + str(calcular_dias_uteis(dia_hoje, data_antes)))
