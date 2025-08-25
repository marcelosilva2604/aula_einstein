# 🤖 ALLANA - Sistema de Machine Learning para Classificação Gestacional

## 📚 Projeto Educacional - Aula Einstein

Sistema de Machine Learning desenvolvido para ensinar conceitos de IA e programação para estudantes de medicina do Hospital Albert Einstein.

## 🎯 Objetivo

Demonstrar de forma prática como Machine Learning pode ser aplicado na medicina, usando classificação de idade gestacional como exemplo didático.

## 📁 Estrutura do Projeto

- **`criando.py`** - Script que gera 1 milhão de pacientes sintéticos balanceados
- **`pacientes_ml.csv`** - Dataset com dados sintéticos (1M registros)
- **`classificador_gestacional.py`** - Classificador simples baseado em regras
- **`machine_learning.ipynb`** - Notebook Jupyter com treinamento do modelo ALLANA
- **`allana_interativa.py`** - Interface interativa para usar o modelo treinado

## 🚀 Como Usar

### 1. Gerar Dataset (opcional - já incluído)
```bash
python3 criando.py
```

### 2. Treinar o Modelo
```bash
jupyter notebook machine_learning.ipynb
```
Execute todas as células para treinar e salvar o modelo.

### 3. Usar o Modelo Interativo
```bash
python3 allana_interativa.py
```

## 📊 Características do Modelo

- **Algoritmo**: Seleção automática via PyCaret (Random Forest, XGBoost, etc.)
- **Features**: Peso (kg) e Idade Gestacional (semanas)
- **Classes**: Prematuro, A Termo, Pós-termo
- **Dataset**: 1 milhão de registros balanceados (33% cada classe)

## 🛠 Requisitos

```bash
pip install pandas numpy scikit-learn pycaret matplotlib plotly
```

## 📈 Performance

O modelo alcança alta acurácia (>95%) na classificação gestacional, demonstrando a eficácia do Machine Learning em tarefas médicas bem definidas.

## 👨‍🏫 Conceitos Ensinados

1. **Preparação de Dados** - Dataset sintético balanceado
2. **Treinamento de Modelos** - Comparação automática de algoritmos
3. **Validação** - Divisão treino/teste
4. **Deployment** - Modelo salvo e reutilizável
5. **Interface** - Sistema interativo para predições

## ⚠️ Aviso

Este é um projeto **exclusivamente educacional**. Os dados são sintéticos e o modelo não deve ser usado para decisões médicas reais.

## 👥 Autor

Desenvolvido para as aulas de Machine Learning em Medicina do Hospital Albert Einstein.

---

*"Ensinando IA de forma prática e acessível para futuros médicos"* 🩺🤖