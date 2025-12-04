# =============== ARQUIVO CONCEITO: SUPREMO_RPG_AI_X.py ===============
# Inspirado, consolidado e melhorado a partir de toda nossa conversa

import random, uuid
from datetime import datetime

# 1. --- CONFIGURAÇÃO GLOBAL, HIERARQUIA E CONTA DO OWNER ---
CLASSES   = ['Guerreiro', 'Mago', 'Comandante', 'Engenheiro', 'Assassino', 'Espadachim', 'Clérigo']
RACAS     = ['Humano', 'Elfo', 'Orc', 'Demônio', 'Androide', 'IA']
ARMAS     = ['Espada', 'Lança', 'Arco', 'Fuzil', 'Varinha', 'Canhão']
VEICULOS  = ['Cavalo', 'Dragão', 'Moto', 'Tanque', 'Mecha', 'Nave']
TECNOLOGIAS=['Campo de Força','Nanobot','Bombardeio Orbital','Teleportador','IA Defensiva']
FUNCOES_BASE = ['Forja', 'Centro Médico', 'Arsenal', 'Laboratório','Hangar']
CARGOS = [
    'OWNER', 'Administrador', 'Diretor', 'Master GM', 'Game Master', 'Moderador', 'Jogador'
]

def rank_xp(xp):
    limites = [100, 500, 1000, 2500, 8000, 18000, 30000, 70000, 99999999]
    tags = ['F','E','D','C','B','A','S','SS','Lenda']
    for i,v in enumerate(limites):
        if xp < v: return tags[i]
    return tags[-1]

class ContaUsuario:
    def __init__(self, email, senha, cargo):
        self.email = email
        self.senha = senha
        self.cargo = cargo
    def autenticar(self, email, senha):
        return (self.email==email) and (self.senha==senha)
    def alterar_senha(self, senha_atual, nova_senha):
        if self.senha == senha_atual:
            self.senha = nova_senha
            print('\u001B[91mSenha trocada com sucesso!\u001B[0m')
        else:
            print('\u001B[91mFalha na troca de senha: senha atual incorreta.\u001B[0m')

OWNER = ContaUsuario("caiquesanto674@gmail.com", "edson4020SS", "OWNER")

# 2. --- FRASES DE LOG / FEEDBACK EM COR ---
def frase_confirmacao(personagem, acao, sucesso=True, cor="\u001B[92m"):
    status = "Sucesso" if sucesso else "Falha"
    return f"{cor}[{personagem.nome}-{personagem.cargo}] {acao} - {status}\u001B[0m"

# 3. --- OBJETOS DO JOGO ---
class Personagem:
    def __init__(self, nome, cargo="Jogador", classe=None, raca=None):
        self.nome = nome
        self.cargo = cargo
        self.raca = raca or random.choice(RACAS)
        self.classe = classe or random.choice(CLASSES)
        self.hp = 120 if cargo=="OWNER" else 100
        self.mana = 90 if cargo=="OWNER" else 50
        self.xp = 0
        self.nivel = 1
        self.rank = 'F'
        self.ouro = random.randint(200,800)
        self.arma = random.choice(ARMAS)
        self.veiculo = random.choice(VEICULOS)
        self.fichas = []
        self.status_moral = random.choice(['Bom', 'Neutro', 'Mau'])
        self.vivo = True
        self.historico = []
        self.cooldowns = {}
        self.memoria = []

    def agir(self, acao, turno_atual, alvo=None):
        if not self.vivo:
            return frase_confirmacao(self, "Ação negada (morto)", False, "\u001B[91m")

        if acao in self.cooldowns and self.cooldowns[acao] > turno_atual:
            return frase_confirmacao(self, f"Ação '{acao}' está em cooldown.", False, "\u001B[91m")

        if acao == "atacar" and alvo:
            dano = random.randint(15,40)
            gasto = random.randint(10, 20)
            self.mana = max(0, self.mana-gasto)
            alvo.hp = max(0, alvo.hp-dano)
            self.xp += 35
            msg = f"{self.nome} atacou {alvo.nome} tirou {dano} HP."
            if alvo.hp==0: alvo.vivo=False; msg+=" Inimigo derrotado!"
            self.historico.append(msg)
            alvo.memoria.append({'tipo': 'ataque', 'agressor': self.nome, 'turno': turno_atual})
            self.cooldowns[acao] = turno_atual + 2  # Cooldown de 2 turnos
            return frase_confirmacao(self, msg, True)
        elif acao == "cura":
            self.hp = min(self.hp+30, 120)
            self.mana = max(0, self.mana-20)
            msg = f"{self.nome} se curou 30 HP."
            self.historico.append(msg)
            self.cooldowns[acao] = turno_atual + 3  # Cooldown de 3 turnos
            return frase_confirmacao(self, msg)
        elif acao == "explorar":
            ganho = random.randint(10,80)
            self.ouro += ganho
            self.xp += 25
            msg = f"{self.nome} explorou, ganho {ganho} ouro."
            self.historico.append(msg)
            return frase_confirmacao(self, msg)
        return frase_confirmacao(self, "comando desconhecido", False, "\u001B[91m")
    def subir_nivel(self):
        if self.xp >= 400*self.nivel:
            self.nivel += 1
            self.hp = 120 + 10*self.nivel
            self.rank = rank_xp(self.xp)
            self.historico.append(f"Subiu para nível {self.nivel}")
            return frase_confirmacao(self, "subiu de nível!")
        return frase_confirmacao(self, "XP insuficiente - não subiu", False, "\u001B[91m")
    def ficha(self):
        return {
            "Nome": self.nome,"Cargo": self.cargo,"Raça": self.raca,"Classe": self.classe,
            "HP": self.hp,"Mana": self.mana,"XP": self.xp,"Ouro": self.ouro,
            "Rank": self.rank, "Nível": self.nivel, "Status": "Vivo" if self.vivo else "Morto",
            "Histórico Resumido": self.historico[-3:]
        }

# 4. --- BASE MILITAR, ECO, TECNOLOGIA, ANÁLISE ===
class BaseMilitar:
    def __init__(self, nome, comandante):
        self.nome = nome
        self.comandante = comandante
        self.funcs = random.sample(FUNCOES_BASE, 3)
        self.tecnologias = random.sample(TECNOLOGIAS, 2)
        self.armas = random.sample(ARMAS, 2)
        self.veiculos = random.sample(VEICULOS, 1)
        self.recursos = {"Ouro": random.randint(1200, 4000), "Éter": random.randint(20, 80)}
        self.moral = random.choice(['Bom', 'Neutro', 'Mau'])
    def status(self):
        return {
            "Base": self.nome, "Comandante": self.comandante.nome, "Funções": self.funcs,
            "Tecnologias": self.tecnologias, "Armas": self.armas, "Veículos": self.veiculos,
            "Recursos": self.recursos, "Moral": self.moral
        }

class Economia:
    def __init__(self):
        self.mercado = {"Ouro": 4000, "Éter": 120, "Cristal": 30}
        self.flutuacao = 1.0
    def transacao(self, recurso, qtd, player):
        preco = int(self.mercado.get(recurso,1)*self.flutuacao/15)
        total = preco * max(1, qtd)
        player.ouro -= total
        self.mercado[recurso] -= qtd
        txt = f"{player.nome} comprou {qtd} {recurso} por {total} ouro."
        player.historico.append(f"COMÉRCIO: {txt}")
        return txt

class Tecnologia:
    def __init__(self):
        self.nivel = 1
        self.inovacoes = []
    def pesquisar(self, tech):
        self.nivel += 1
        self.inovacoes.append(tech)
        return f"Nova tecnologia desbloqueada: {tech} (Nível {self.nivel})!"

# 5. --- AI ANALYTICS & NPC ---
class AI_NPC:
    def __init__(self, nome='AI Suprema'):
        self.nome = nome
        self.log = []
    def registrar(self, personagem, acao):
        entrada = f"{personagem.nome} ({personagem.cargo}) fez {acao}."
        self.log.append((datetime.now(), entrada))
    def analisar(self, personagem):
        perfil = "agressivo" if personagem.xp > 150 else "neutro"
        return {"Nome": personagem.nome,"Cargo": personagem.cargo,"Perfil":perfil,
                "HP": personagem.hp, "Últimas ações": personagem.historico[-2:]}

# 6. --- TESTES, EXEMPLO DE USO, OWNER, ETC ---
def main():
    """Função principal que roda o jogo interativo."""
    print("==== BEM-VINDO AO SUPREMO RPG AI ====")

    # Setup inicial
    owner_nome = input("Digite o nome do seu personagem OWNER: ")
    owner = Personagem(owner_nome, cargo="OWNER")
    ai = AI_NPC()
    eco = Economia()
    tec = Tecnologia()
    base = BaseMilitar("Bastião da Verdade", owner)

    # Personagens do mundo
    personagens = {
        owner.nome.lower(): owner,
        "maria": Personagem("Maria", cargo="Game Master", classe="Mago", raca="Elfo"),
        "ezren": Personagem("Ezren", classe="Assassino")
    }

    print(f"\nBem-vindo, {owner.nome}! O mundo foi criado.")
    print("Digite 'ajuda' para ver os comandos disponíveis.")

    # Loop principal do jogo
    turno_atual = 0
    while True:
        turno_atual += 1
        print(f"\n--- Turno {turno_atual} ---")
        # Lógica de turno para NPCs
        for nome, p in personagens.items():
            if p.cargo != "OWNER" and p.vivo:
                # Verificar memória por ataques recentes
                agressores_recents = [mem['agressor'] for mem in p.memoria if mem['tipo'] == 'ataque' and turno_atual - mem['turno'] < 5]
                if agressores_recents:
                    alvo_nome = agressores_recents[-1] # Atacar o último agressor
                    alvo = personagens.get(alvo_nome.lower())
                    if alvo and alvo.vivo:
                        print(p.agir("atacar", turno_atual, alvo))
                        continue # Pular para o próximo personagem

                # Ações padrão se não houver ameaça imediata
                acao = random.choice(["explorar", "cura"])
                if acao == "cura" and p.hp < 80:
                    print(p.agir("cura", turno_atual))
                else: # explorar é a ação padrão
                    print(p.agir("explorar", turno_atual))

        # Vez do jogador
        comando_completo = input(f"\n[{owner.nome}-OWNER] O que fazer? > ").lower().split()
        if not comando_completo:
            continue

        comando = comando_completo[0]

        # Processamento de comandos
        if comando == "sair":
            print("Saindo do jogo. Até mais!")
            break
        elif comando == "ajuda":
            print("\n--- Comandos Disponíveis ---")
            print(" - atacar <nome_alvo>: Ataca um personagem.")
            print(" - explorar: Procura por ouro e tesouros.")
            print(" - curar: Recupera um pouco de HP.")
            print(" - ficha [nome_personagem]: Mostra a ficha do seu personagem ou de outro.")
            print(" - base: Mostra o status da sua base militar.")
            print(" - analisar <nome_personagem>: A IA analisa um personagem.")
            print(" - sair: Encerra o jogo.")
            print("--------------------------")
        elif comando == "atacar":
            if len(comando_completo) > 1:
                alvo_nome = comando_completo[1]
                alvo = personagens.get(alvo_nome)
                if alvo and alvo.vivo:
                    print(owner.agir("atacar", turno_atual, alvo))
                    ai.registrar(owner, f"atacou {alvo_nome}")
                else:
                    print(f"\u001B[91mAlvo '{alvo_nome}' não encontrado ou já está morto.\u001B[0m")
            else:
                print("\u001B[91mUso: atacar <nome_alvo>\u001B[0m")
        elif comando == "explorar":
            print(owner.agir("explorar", turno_atual))
            ai.registrar(owner, "explorou a área")
        elif comando == "curar":
            print(owner.agir("cura", turno_atual))
            ai.registrar(owner, "usou uma magia de cura")
        elif comando == "ficha":
            if len(comando_completo) > 1:
                personagem_nome = comando_completo[1]
                personagem = personagens.get(personagem_nome)
                if personagem:
                    print(personagem.ficha())
                else:
                    print(f"\u001B[91mPersonagem '{personagem_nome}' não encontrado.\u001B[0m")
            else:
                print(owner.ficha())
        elif comando == "base":
            print(base.status())
        elif comando == "analisar":
            if len(comando_completo) > 1:
                personagem_nome = comando_completo[1]
                personagem = personagens.get(personagem_nome)
                if personagem:
                    print(ai.analisar(personagem))
                else:
                    print(f"\u001B[91mPersonagem '{personagem_nome}' não encontrado.\u001B[0m")
            else:
                print("\u001B[91mUso: analisar <nome_personagem>\u001B[0m")
        else:
            print(f"\u001B[91mComando '{comando}' não reconhecido. Digite 'ajuda' para ver a lista de comandos.\u001B[0m")

if __name__ == "__main__":
    main()

# RESUMO:
# Este arquivo centraliza todos os poderes, funções, hierarquia, conta OWNER, feedback, combate, economia, teste e análise AI do RPG. Pode ser expandido para interface visual, menus, multiplayer e eventos avançados. Você é identificado e tratado como Fundador/Dono/OWNER, com permissão total, logs especiais e comandos exclusivos.