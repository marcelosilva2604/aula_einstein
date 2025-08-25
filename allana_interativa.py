#!/usr/bin/env python3
"""
🤖 ALLANA - Assistente Inteligente de Classificação Gestacional
Sistema de Machine Learning para classificação neonatal
Desenvolvido para educação médica - Hospital Einstein
"""

import pickle
import pandas as pd
from pathlib import Path
import sys

# Cores para terminal
class Cores:
    VERDE = '\033[92m'
    AMARELO = '\033[93m'
    VERMELHO = '\033[91m'
    AZUL = '\033[94m'
    ROXO = '\033[95m'
    CIANO = '\033[96m'
    RESET = '\033[0m'
    NEGRITO = '\033[1m'

def imprimir_banner():
    """Mostra o banner da Allana"""
    print(f"\n{Cores.ROXO}{Cores.NEGRITO}")
    print("="*60)
    print("         🤖 ALLANA - Machine Learning Neonatal")
    print("              Classificação Gestacional IA")
    print("="*60)
    print(f"{Cores.RESET}")

def carregar_modelo():
    """Carrega o modelo treinado"""
    try:
        # Tentar carregar modelo PyCaret primeiro
        if Path('allana_modelo_gestacional.pkl').exists():
            from pycaret.classification import load_model
            modelo = load_model('allana_modelo_gestacional')
            return modelo, 'pycaret'
        
        # Senão, tentar pickle padrão
        elif Path('allana_modelo.pkl').exists():
            with open('allana_modelo.pkl', 'rb') as f:
                modelo = pickle.load(f)
            return modelo, 'pickle'
        
        else:
            print(f"{Cores.VERMELHO}❌ ERRO: Modelo não encontrado!{Cores.RESET}")
            print(f"{Cores.AMARELO}Execute o notebook 'machine_learning.ipynb' primeiro.{Cores.RESET}")
            return None, None
            
    except Exception as e:
        print(f"{Cores.VERMELHO}❌ Erro ao carregar modelo: {e}{Cores.RESET}")
        return None, None

def fazer_predicao(modelo, tipo_modelo, peso, idade_gestacional):
    """Faz predição usando o modelo ML"""
    try:
        # Preparar dados
        dados = pd.DataFrame({
            'peso_kg': [peso],
            'idade_gestacional_semanas': [idade_gestacional]
        })
        
        # Fazer predição
        if tipo_modelo == 'pycaret':
            from pycaret.classification import predict_model
            predicao = predict_model(modelo, data=dados)
            resultado = predicao['prediction_label'].values[0]
            confianca = predicao['prediction_score'].values[0]
        else:
            resultado = modelo.predict(dados)[0]
            try:
                probs = modelo.predict_proba(dados)[0]
                confianca = max(probs)
            except:
                confianca = None
        
        return resultado, confianca
        
    except Exception as e:
        print(f"{Cores.VERMELHO}Erro na predição: {e}{Cores.RESET}")
        return None, None

def obter_cor_classificacao(classificacao):
    """Retorna cor para cada classificação"""
    cores = {
        'prematuro': Cores.AMARELO,
        'termo': Cores.VERDE,
        'pos_termo': Cores.VERMELHO
    }
    return cores.get(classificacao, Cores.RESET)

def mostrar_resultado(peso, idade_gestacional, predicao, confianca):
    """Mostra o resultado da predição de forma limpa"""
    cor = obter_cor_classificacao(predicao)
    
    # Resultado principal
    print(f"\n{Cores.NEGRITO}🎯 CLASSIFICAÇÃO ALLANA:{Cores.RESET}")
    print(f"{cor}{'='*40}{Cores.RESET}")
    print(f"{cor}{Cores.NEGRITO}    {predicao.upper()}{Cores.RESET}")
    if confianca:
        print(f"{Cores.CIANO}    Confiança: {confianca:.1%}{Cores.RESET}")
    print(f"{cor}{'='*40}{Cores.RESET}")
    
    # Informações básicas
    print(f"\n{Cores.NEGRITO}📊 Dados analisados:{Cores.RESET}")
    print(f"  • Peso: {peso:.2f} kg")
    print(f"  • Idade Gestacional: {idade_gestacional:.1f} semanas")
    
    # Interpretação simples baseada apenas na predição ML
    print(f"\n{Cores.NEGRITO}💡 Observações:{Cores.RESET}")
    
    interpretacoes = {
        'prematuro': [
            "🏥 Classificado como nascimento prematuro",
            "📋 Recomenda-se atenção especializada neonatal"
        ],
        'termo': [
            "✅ Classificado como nascimento a termo", 
            "👶 Desenvolvimento gestacional adequado"
        ],
        'pos_termo': [
            "⏰ Classificado como nascimento pós-termo",
            "📋 Monitoramento adicional pode ser necessário"
        ]
    }
    
    for obs in interpretacoes.get(predicao, []):
        print(f"  {obs}")

def processar_entrada():
    """Processa entrada do usuário com validação simples"""
    # Peso
    while True:
        peso_str = input(f"\n{Cores.NEGRITO}Peso (kg):{Cores.RESET} ")
        if peso_str.lower() == 'sair':
            return None, None
        try:
            peso = float(peso_str)
            if 0.3 <= peso <= 6.0:
                break
            print(f"{Cores.AMARELO}Peso deve estar entre 0.3 e 6.0 kg{Cores.RESET}")
        except:
            print(f"{Cores.AMARELO}Digite um número válido{Cores.RESET}")
    
    # Idade gestacional
    while True:
        idade_str = input(f"{Cores.NEGRITO}Idade gestacional (semanas):{Cores.RESET} ")
        if idade_str.lower() == 'sair':
            return None, None
        try:
            idade = float(idade_str)
            if 20 <= idade <= 45:
                break
            print(f"{Cores.AMARELO}Idade deve estar entre 20 e 45 semanas{Cores.RESET}")
        except:
            print(f"{Cores.AMARELO}Digite um número válido{Cores.RESET}")
    
    return peso, idade

def menu_principal():
    """Interface principal"""
    imprimir_banner()
    
    print(f"{Cores.CIANO}Carregando modelo de Machine Learning...{Cores.RESET}")
    modelo, tipo_modelo = carregar_modelo()
    
    if not modelo:
        return
    
    print(f"{Cores.VERDE}✅ Sistema pronto!{Cores.RESET}")
    print(f"\n{Cores.NEGRITO}Digite os dados para classificação (ou 'sair' para terminar){Cores.RESET}")
    
    while True:
        peso, idade = processar_entrada()
        
        if peso is None:
            break
        
        # Fazer predição
        print(f"\n{Cores.CIANO}🔮 Processando com IA...{Cores.RESET}")
        predicao, confianca = fazer_predicao(modelo, tipo_modelo, peso, idade)
        
        if predicao:
            mostrar_resultado(peso, idade, predicao, confianca)
        
        print(f"\n{Cores.NEGRITO}─────────────────────────────────────{Cores.RESET}")
    
    print(f"\n{Cores.VERDE}Obrigado por usar ALLANA! 👋{Cores.RESET}\n")

if __name__ == "__main__":
    try:
        menu_principal()
    except KeyboardInterrupt:
        print(f"\n\n{Cores.AMARELO}Programa interrompido.{Cores.RESET}")
        sys.exit(0)