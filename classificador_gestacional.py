# Programa para classificar idade gestacional
# Feito para os alunos do Einstein aprenderem programação! 🩺

print("=== CLASSIFICADOR DE IDADE GESTACIONAL ===")
print("Vamos descobrir se o bebê é prematuro, a termo ou pós-termo!")
print()

# Loop infinito para os alunos brincarem
while True:
    print("-" * 50)
    
    # Pergunta a idade gestacional
    semanas = input("Digite a idade gestacional em semanas (ou 'sair' para parar): ")
    
    # Se quiser sair do programa
    if semanas.lower() == 'sair':
        print("Tchau! Foi divertido classificar bebês! 👶")
        break
    
    # Tenta converter para número
    try:
        semanas = float(semanas)
        
        # Classifica conforme as regras médicas
        if semanas < 37:
            print(f"🟡 {semanas} semanas = PREMATURO")
            print("   (Nascimento antes de 37 semanas)")
        
        elif semanas >= 37 and semanas <= 41:
            print(f"🟢 {semanas} semanas = A TERMO")
            print("   (Nascimento entre 37 e 41 semanas)")
        
        else:  # semanas > 41
            print(f"🔴 {semanas} semanas = PÓS-TERMO")
            print("   (Nascimento após 42 semanas)")
    
    except:
        print("❌ Ops! Digite apenas números, por favor!")
    
    print()
