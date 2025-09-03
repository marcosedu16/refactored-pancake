class Funcionario:
    def __init__(self, nome):
        self.nome = nome
    
    def mostrar_tarefas(self):
        print("Faz tarefas gerais.")

class Desenvolvedor:
    def __init__(self, linguagem):
        self.linguagem = linguagem
    
    def programar(self):
        print(f"Programando em {self.linguagem}.")

class Testador:
    def testar(self):
        print("Testando o sistema.")

class EngenheiroDeSoftware(Funcionario, Desenvolvedor):
    def __init__(self, nome, linguagem):
        # Inicializa ambas as classes pai
        Funcionario.__init__(self, nome)
        Desenvolvedor.__init__(self, linguagem)
    
    def mostrar_tarefas(self):
        # Mostra tarefas gerais do funcionário
        super(Funcionario, self).mostrar_tarefas()
        # E também a ação de programar
        self.programar()
    
    def auto_apresentar(self):
        print(f"Olá, sou {self.nome} e trabalho com {self.linguagem}!")

# Teste da classe EngenheiroDeSoftware
print("=== Teste do Engenheiro de Software ===")

# Criando um engenheiro de software
engenheiro = EngenheiroDeSoftware("Ana Silva", "Python")

# Testando a autoapresentação
engenheiro.auto_apresentar()  # Olá, sou Ana Silva e trabalho com Python!

# Testando mostrar_tarefas (deve mostrar ambas as tarefas)
print("\nTarefas do engenheiro:")
engenheiro.mostrar_tarefas()
# Saída esperada:
# Faz tarefas gerais.
# Programando em Python.

# Testando métodos individuais
print("\nMétodos específicos:")
engenheiro.programar()  # Programando em Python.

# Verificando atributos
print(f"\nAtributos:")
print(f"Nome: {engenheiro.nome}")
print(f"Linguagem: {engenheiro.linguagem}")

# Teste com outro engenheiro
print("\n" + "="*50)
engenheiro2 = EngenheiroDeSoftware("Carlos Santos", "Java")
engenheiro2.auto_apresentar()
engenheiro2.mostrar_tarefas()