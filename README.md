# 🐍 Jogo da Cobra em Python com Pygame

Um clássico jogo da cobra reimaginado com um sistema de níveis desafiadores!

## 🎮 Sobre o Jogo

Este é um jogo da cobra desenvolvido em Python usando a biblioteca Pygame. O projeto inclui:

- **Sistema de níveis**: 5 níveis diferentes com obstáculos desafiadores
- **Progressão**: Complete níveis para avançar e enfrentar desafios maiores
- **Dificuldades**: Fácil, Médio e Difícil
- **Interface amigável**: Menu intuitivo e telas de game over/vitória

## 🚀 Como Jogar

1. **Executar o jogo**:
   ```bash
   python3 main.py
   ```

2. **Menu**:
   - Pressione `1` para Fácil
   - Pressione `2` para Médio  
   - Pressione `3` para Difícil
   - Pressione `Q` para sair

3. **Controles**:
   - Use as **setas do teclado** para mover a cobra
   - **Cuidado** com as paredes e obstáculos!

4. **Objetivo**:
   - Coma a comida para crescer e ganhar pontos
   - Complete 50 pontos para passar de nível
   - Evite colidir com paredes ou obstáculos

## 🏆 Níveis Disponíveis

1. **Nível 1 - Início**: Obstáculos simples
2. **Nível 2 - Desafio**: Obstáculos em forma de cruz
3. **Nível 3 - Labirinto**: Obstáculos em forma de U
4. **Nível 4 - Complexo**: Obstáculos em forma de grade
5. **Nível 5 - Mestre**: Obstáculos em forma de X

## 📁 Estrutura do Projeto

```
jogo_cobra/
├── main.py          # Arquivo principal (ponto de entrada)
├── game.py          # Lógica do jogo (cobra, comida, menus, níveis)
├── levels.py        # Sistema de níveis e mapas
├── config.py        # Configurações (cores, tamanhos, velocidades)
├── README.md        # Documentação do projeto
├── .gitignore       # Arquivos ignorados pelo Git
├── GUIDE.md         # Guia para subir ao GitHub
└── setup_github.sh  # Script automatizado para GitHub
```

## 🛠️ Requisitos

- Python 3.6+
- Pygame

### Instalação

```bash
pip install pygame
```

## 🚀 Subir ao GitHub

### Opção 1: Usando o Script Automatizado

1. **Crie o repositório no GitHub** (acesse https://github.com/new)
2. **Execute o script** (substitua pelos seus dados):
   ```bash
   cd jogo_cobra
   ./setup_github.sh seu-usuario nome-repositorio
   ```

### Opção 2: Manualmente

1. **Crie o repositório no GitHub**
2. **Inicialize o Git**:
   ```bash
   cd jogo_cobra
   git init
   git add .
   git commit -m "🚀 Primeiro commit - Jogo da Cobra com Sistema de Níveis"
   ```
3. **Conecte ao GitHub**:
   ```bash
   git remote add origin https://github.com/seu-usuario/nome-repositorio.git
   ```
4. **Faça o push**:
   ```bash
   git branch -M main
   git push -u origin main
   ```

## 🎨 Screenshots

> *Em breve: Imagens do jogo em diferentes níveis*

## 🚀 Próximos Passos

- [ ] Adicionar sons e efeitos sonoros
- [ ] Implementar power-ups especiais
- [ ] Criar modo multiplayer
- [ ] Adicionar estatísticas e recordes globais
- [ ] Melhorar gráficos e animações
- [ ] Implementar IA para modo single-player avançado

## 📞 Suporte

Se encontrar problemas ou tiver sugestões:

1. **Abra uma issue** no repositório GitHub
2. **Consulte a documentação** do [Pygame](https://www.pygame.org/docs/)
3. **Contribua** com melhorias e correções

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

---

**Divirta-se jogando e contribuindo!** 🐍✨