# Gerador de 1 milhão de pacientes para Machine Learning
# Feito para os alunos do Einstein aprenderem ML! 🤖🩺

import random
import csv
from datetime import datetime, timedelta

print("=== GERADOR DE PACIENTES PARA MACHINE LEARNING ===")
print("Criando 1 milhão de pacientes com dados realistas...")
print("Isso pode demorar alguns segundos! ⏳")
print()

# Lista de nomes brasileiros comuns
nomes = [
    "Ana", "Maria", "José", "João", "Pedro", "Lucas", "Gabriel", "Rafael", 
    "Daniel", "Bruno", "Carlos", "Fernando", "Roberto", "Paulo", "Marcos",
    "Juliana", "Camila", "Amanda", "Fernanda", "Patricia", "Carla", "Sandra",
    "Beatriz", "Larissa", "Mariana", "Leticia", "Natalia", "Renata", "Silvia",
    "Eduardo", "Rodrigo", "Ricardo", "André", "Felipe", "Diego", "Vinicius",
    "Thiago", "Leonardo", "Gustavo", "Henrique", "Matheus", "Caio", "Victor",
    "Isabella", "Sophia", "Valentina", "Alice", "Julia", "Helena", "Luiza",
    "Manuela", "Giovanna", "Laura", "Melissa", "Yasmin", "Lara", "Nicole"
]

sobrenomes = [
    "Silva", "Santos", "Oliveira", "Souza", "Rodrigues", "Ferreira", "Alves",
    "Pereira", "Lima", "Gomes", "Ribeiro", "Carvalho", "Almeida", "Lopes",
    "Monteiro", "Barbosa", "Cardoso", "Martins", "Costa", "Araújo", "Melo",
    "Cunha", "Rocha", "Nunes", "Moreira", "Mendes", "Freitas", "Ramos",
    "Azevedo", "Dias", "Castro", "Correia", "Pinto", "Vieira", "Duarte"
]

# Função para gerar data de nascimento aleatória (últimos 2 anos)
def gerar_data_nascimento():
    inicio = datetime.now() - timedelta(days=730)  # 2 anos atrás
    fim = datetime.now()
    data_aleatoria = inicio + timedelta(days=random.randint(0, 730))
    return data_aleatoria.strftime("%d/%m/%Y")

# Função para gerar idade gestacional realista (apenas .0 a .6)
def gerar_idade_gestacional_realista(categoria):
    if categoria == "prematuro":
        semanas_completas = random.randint(24, 36)
    elif categoria == "termo":
        semanas_completas = random.randint(37, 41)
    else:  # pos_termo
        semanas_completas = random.randint(42, 44)
    
    # Dias da semana: 0 a 6 dias (representados como .0 a .6)
    dias = random.randint(0, 6)
    return semanas_completas + (dias / 10)

# Função para gerar peso baseado na idade gestacional (mais realista)
def gerar_peso(idade_gestacional):
    if idade_gestacional < 30:
        # Muito prematuro: 500g a 1500g
        return round(random.uniform(0.5, 1.5), 2)
    elif idade_gestacional < 37:
        # Prematuro: 1000g a 2500g
        return round(random.uniform(1.0, 2.5), 2)
    elif idade_gestacional <= 41:
        # A termo: 2500g a 4000g
        return round(random.uniform(2.5, 4.0), 2)
    else:
        # Pós-termo: 3000g a 4500g
        return round(random.uniform(3.0, 4.5), 2)

# Função para classificar idade gestacional
def classificar_gestacao(semanas):
    if semanas < 37:
        return "prematuro"
    elif 37 <= semanas <= 41:
        return "termo"
    else:
        return "pos_termo"

# Criando o arquivo CSV
nome_arquivo = "pacientes_ml.csv"
print(f"Criando arquivo: {nome_arquivo}")

with open(nome_arquivo, 'w', newline='', encoding='utf-8') as arquivo:
    escritor = csv.writer(arquivo)
    
    # Cabeçalho do CSV
    escritor.writerow([
        'nome_completo', 
        'data_nascimento', 
        'peso_kg', 
        'idade_gestacional_semanas', 
        'classificacao'
    ])
    
    # Gerando 1 milhão de pacientes
    for i in range(1000000):
        # Progresso a cada 100.000 pacientes
        if (i + 1) % 100000 == 0:
            print(f"Gerados {i + 1:,} pacientes...")
        
        # Dados do paciente
        nome = random.choice(nomes)
        sobrenome = random.choice(sobrenomes)
        nome_completo = f"{nome} {sobrenome}"
        
        data_nasc = gerar_data_nascimento()
        
        # Idade gestacional com distribuição equilibrada para ML
        # 33% cada categoria para evitar desbalanceamento
        rand = random.random()
        if rand < 0.33:  # 33% prematuros
            idade_gestacional = gerar_idade_gestacional_realista("prematuro")
        elif rand < 0.66:  # 33% a termo
            idade_gestacional = gerar_idade_gestacional_realista("termo")
        else:  # 33% pós-termo
            idade_gestacional = gerar_idade_gestacional_realista("pos_termo")
        
        peso = gerar_peso(idade_gestacional)
        classificacao = classificar_gestacao(idade_gestacional)
        
        # Escrevendo no CSV
        escritor.writerow([
            nome_completo,
            data_nasc,
            peso,
            idade_gestacional,
            classificacao
        ])

print()
print("🎉 SUCESSO! Arquivo criado com 1 milhão de pacientes!")
print(f"📊 Arquivo salvo como: {nome_arquivo}")
print()
print("📈 Estatísticas (distribuição equilibrada para ML):")
print("   • 33% pacientes PREMATUROS (<37 semanas)")
print("   • 33% pacientes A TERMO (37-41 semanas)")
print("   • 33% pacientes PÓS-TERMO (>42 semanas)")
print("   • Formato médico correto: X.0 a X.6 (semanas + dias)")
print()
print("🤖 Pronto para Machine Learning!")
print("   Dataset equilibrado - sem problemas de desbalanceamento!")
print("   Agora seus alunos podem treinar modelos para:")
print("   - Predizer classificação baseada no peso")
print("   - Analisar padrões nos dados")
print("   - Praticar pandas, sklearn, etc.")
print("   - Testar diferentes algoritmos de ML")
