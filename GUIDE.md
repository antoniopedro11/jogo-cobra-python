# Guia para Subir o Projeto ao GitHub

## 🚀 Passo-a-Passo para Criar o Repositório no GitHub

### 1. Criar o Repositório no GitHub

1. **Acesse o GitHub**: https://github.com
2. **Faça login** na sua conta (ou crie uma se ainda não tiver)
3. **Clique no botão "+"** no canto superior direito
4. **Selecione "New repository"**
5. **Configure o repositório**:
   - **Repository name**: `jogo-cobra-python` (ou o nome que preferir)
   - **Description**: "Jogo da Cobra em Python com Pygame - Sistema de Níveis"
   - **Visibility**: Public (ou Private, como preferir)
   - **✓ Add a README file**: Marque esta opção
   - **✓ Add .gitignore**: Selecione "Python"
   - **✓ Choose a license**: Selecione "MIT License"
6. **Clique em "Create repository"**

### 2. Preparar o Projeto Localmente

Abra o terminal e navegue até a pasta do projeto:

```bash
cd jogo_cobra
```

### 3. Inicializar o Git e Fazer o Primeiro Commit

```bash
# Inicializar o repositório Git
git init

# Adicionar todos os arquivos
git add .

# Fazer o commit inicial
git commit -m "🚀 Primeiro commit - Jogo da Cobra com Sistema de Níveis"

# Verificar o status
git status
```

### 4. Conectar ao Repositório Remoto

**Opção A - HTTPS (recomendado para iniciantes):**

```bash
# Substitua "seu-usuario" pelo seu nome de usuário do GitHub
git remote add origin https://github.com/seu-usuario/jogo-cobra-python.git
```

**Opção B - SSH (se você já tem SSH configurado):**

```bash
# Substitua "seu-usuario" pelo seu nome de usuário do GitHub
git remote add origin git@github.com:seu-usuario/jogo-cobra-python.git
```

### 5. Fazer o Primeiro Push

```bash
# Enviar para o GitHub
git branch -M main
git push -u origin main
```

### 6. Verificar no GitHub

1. **Acesse o repositório** no GitHub
2. **Verifique se todos os arquivos** foram enviados corretamente
3. **Confira o README.md** para ver a documentação

## 📁 Arquivos do Projeto

O projeto contém:

- `main.py` - Arquivo principal (ponto de entrada)
- `game.py` - Lógica do jogo (cobra, comida, menus, níveis)
- `levels.py` - Sistema de níveis e mapas
- `config.py` - Configurações (cores, tamanhos, velocidades)
- `README.md` - Documentação do projeto
- `.gitignore` - Arquivos ignorados pelo Git
- `GUIDE.md` - Este guia

## 🎮 Como Jogar

1. **Executar**: `python3 main.py`
2. **Menu**: Pressione 1, 2 ou 3 para escolher a dificuldade
3. **Controles**: Use as setas do teclado para mover a cobra
4. **Objetivo**: Comer a comida para crescer e passar de nível
5. **Cuidado**: Não colida com paredes ou obstáculos!

## 🏆 Novas Funcionalidades

- **5 Níveis diferentes** com obstáculos desafiadores
- **Sistema de progressão** - Complete níveis para avançar
- **Obstáculos fixos** que variam em cada nível
- **Tela de vitória** ao completar todos os níveis
- **HUD melhorado** mostrando nível atual e nome do nível

## 🚀 Próximos Passos

- [ ] Adicionar sons e efeitos
- [ ] Implementar power-ups
- [ ] Criar modo multiplayer
- [ ] Adicionar estatísticas e recordes
- [ ] Melhorar gráficos e animações

## 📞 Suporte

Se precisar de ajuda, abra uma issue no repositório ou consulte a documentação do [Pygame](https://www.pygame.org/docs/).