# Guia Rápido de Onboarding — LSCP-UEM
### Primeiros passos com Git, GitHub, IAs Agênticas e as Skills do laboratório

Bem-vindo(a) ao **LSCP-UEM** (Laboratório de Simulação e Controle de Processos)! Este guia reúne **vídeos curtos**, um **passo a passo para configurar o agente com segurança**, a **instalação das skills do laboratório**, um **glossário de bolso**, **boas práticas de programação agêntica** e as **regras de sigilo, direitos autorais e integridade acadêmica**. Ele foi pensado para quem nunca programou nem usou GitHub antes.

> **Como usar este guia:** assista aos vídeos na ordem das etapas (todos os títulos são links clicáveis) e siga o checklist no fim. Você **não** precisa decorar comandos de terminal: o objetivo é entender o vocabulário para conduzir ~90% do trabalho conversando em português com a IA agêntica — e revisar criticamente o que ela faz.

---

## Etapa 1 — Git, GitHub e Repositórios (Local vs. Nuvem)

Antes de baixar qualquer arquivo do laboratório, entenda a diferença entre o que fica no seu computador (**repositório local**) e o que fica na internet (**GitHub / repositório remoto**).

1. **[O QUE É GIT E GITHUB? – definição e conceitos importantes (1/2)](https://www.youtube.com/watch?v=DqTITcMq68k)** — *Rafaella Ballerini* *(PT-BR)*  
   Porta de entrada mais didática: explica Git, GitHub, repositórios e controle de versão sem jargão pesado.
2. **[Fundamentos de Git em 8 minutos](https://www.youtube.com/watch?v=QaeOP4lsZho)** — *Augusto Galego* *(PT-BR)*  
   Resumo rápido e direto ao ponto dos conceitos essenciais.
3. **[Git Explained in 100 Seconds](https://www.youtube.com/watch?v=hwP7WQkmECE)** — *Fireship* *(EN, com legendas PT)*  
   Pílula visual de ~2 minutos para fixar a visão geral.

---

## Etapa 2 — Jargões e Fluxo Prático (`clone`, `branch`, `fork`, `merge`, `PR`)

Aqui você vê na prática os termos que mais aparecem quando trabalhamos em equipe com repositórios do laboratório.

1. **[COMO USAR GIT E GITHUB NA PRÁTICA! – do primeiro commit ao pull request (2/2)](https://www.youtube.com/watch?v=UBAX-13g8OM)** — *Rafaella Ballerini* *(PT-BR)*  
   Passo a passo prático de `clone`, `add`, `commit`, `push` e Pull Request.
2. **[#09 – Como fazer um Fork e um Pull Request](https://www.youtube.com/watch?v=b32O0dJkUHE)** — *Polimorfismo* *(PT-BR)*  
   Mostra o que é um *fork* (cópia do repositório na sua conta) e como enviar melhorias de volta (*Pull Request*).
3. **[Como Fazer Branch, Merge, Pull Request e Atualizar o Repositório no GitHub](https://www.youtube.com/watch?v=xr3_YTta4tI)** — *Elemento Tecnologia e Desenvolvimento* *(PT-BR)*  
   Explica como trabalhar em ramificações separadas (*branch*), juntar alterações (*merge*) e manter sua cópia atualizada.

> **Como trabalhamos no LSCP: `branch` + Pull Request, sem `fork`.** Você trabalha numa *branch* sua dentro do repositório do laboratório (por exemplo, `seunome/descricao-da-tarefa`) e, quando terminar, abre um **Pull Request** para a `main`. A `main` só recebe mudanças por PR revisado por um professor. *Fork* é para colaboradores de fora do grupo, e só com autorização.

---

## Etapa 3 — IAs Agênticas (Google Antigravity / AGY e Claude Code)

Diferente de um chat comum (onde você copia e cola texto), uma **IA agêntica** consegue ler pastas do seu computador, editar arquivos, rodar comandos e executar tarefas em várias etapas.

1. **[O que são AGENTES de IA: APRENDA do ZERO! (ATUALIZADO 2026)](https://www.youtube.com/watch?v=7C0k8wsYeV0)** — *Sancler Miranda* *(PT-BR)*  
   Explica de forma simples o que diferencia um chatbot comum de um agente de IA.
2. **[Desvendando o Google Antigravity: a nova era do desenvolvimento orientado a agentes](https://www.youtube.com/watch?v=Lycs_RvecBk)** — *TIexames* *(PT-BR)*  
   Visão geral em português de como o **Google Antigravity (AGY)** funciona.
3. **[Google Antigravity Tutorial for Beginners: Build Your First App (Step-by-Step)](https://www.youtube.com/watch?v=-0Irz8G0PEE)** — *Teacher's Tech* *(EN, com legendas)*  
   Tour visual pela interface do Antigravity para iniciantes.
4. **[Claude Code – Tutorial Completo (para Iniciantes)](https://www.youtube.com/watch?v=yDO21vewdes)** — *Hashtag Programação* *(PT-BR)*  
   Introdução prática ao **Claude Code** em português.

> **Custo:** o Claude Code exige uma assinatura paga do Claude; o AGY tem uso gratuito com limites. Use sempre a **sua** conta: não compartilhe login com colegas (isso viola os termos de uso dos serviços).

---

## Etapa 4 — O que são *Agent Skills* (`SKILL.md`)

No laboratório, empacotamos procedimentos repetitivos (simulações, análises, formatação de documentos, revisões) em **Skills** — pastas com um arquivo `SKILL.md` que ensinam o agente a seguir o padrão exato do grupo.

1. **[Antigravity CLI – Agent Skills – Aula 20](https://www.youtube.com/watch?v=F31ein3HUaI)** — *Fellyph Cintra* *(PT-BR)*  
   Explicação em português de como funcionam as *Agent Skills* no Antigravity.
2. **[Claude Agent Skills Explained](https://www.youtube.com/watch?v=fOxC44g8vig)** — *Anthropic* *(EN, oficial)*  
   Explicação curta e oficial do padrão aberto de *Skills*, usado tanto no Claude quanto no Antigravity.

---

## Etapa 5 — Configurar o agente com segurança (faça uma vez)

O agente trabalha **no seu computador, com as suas contas**. Três ajustes evitam os acidentes mais comuns.

### 5.1 Privacidade: não deixe seus dados de pesquisa treinarem a IA

Tudo o que o agente lê (código, dados, resultados) é enviado aos servidores da Anthropic (Claude) ou do Google (AGY).

- **Claude:** em [claude.ai](https://claude.ai) → **Configurações → Privacidade**, desligue **"Ajude a melhorar o Claude"** (*Help improve Claude*). Isso vale também para o Claude Code. Desligar **não apaga** suas conversas nem seus projetos; só impede o uso dos dados para treinamento daqui em diante.
- **AGY:** nas configurações do Antigravity, procure a opção de telemetria / uso dos dados para melhorar os modelos e desative-a.
- **Nunca** abra no agente dados sob acordo de sigilo (NDA) ou dados de empresas parceiras sem autorização dos professores.

### 5.2 Permissões: o agente pede, você aprova

Os dois apps pedem sua aprovação antes de rodar comandos no terminal, e os dois têm modos que executam **sem perguntar** (modo automático / auto-execução). Agentes nesses modos já apagaram pastas inteiras de usuários.

- Deixe o app no modo que **pede aprovação** para comandos. **Leia o comando** antes de aprovar.
- Abra o agente **só na pasta do projeto**, nunca em `C:\` ou na sua pasta de usuário inteira.
- Desconfie de qualquer comando que apague (`rm`, `del`, `Remove-Item`) ou que mexa fora da pasta do projeto.

### 5.3 Git e GitHub: o agente usa a sua conta

O agente não tem login próprio no GitHub: ele roda o Git **como se fosse você**, com as credenciais do seu computador.

- **Autentique uma vez:** no primeiro `clone` ou `push` de um repositório privado, o Git abre o navegador para você entrar no GitHub (ou rode `gh auth login`, se instalar o GitHub CLI). Depois disso, o agente "herda" o acesso.
- **Nunca cole senha ou token no chat.** Se o `push` falhar e o agente pedir um token, faça o login pelo navegador em vez disso.
- **O que liberar para o agente:**

| Liberar sem perguntar | Sempre pedir aprovação | Nunca liberar |
| :--- | :--- | :--- |
| `git status`, `git diff`, `git log` (só leem) | `git commit`, `git push`, `git pull`, `git checkout` / `git switch` | `git push --force`, `git reset --hard`, `git clean -fd` (apagam trabalho de forma difícil de desfazer) |

---

## Etapa 6 — Instalar as skills do LSCP (`aspen-plus` e `heat-integration`)

- **`aspen-plus`** automatiza o Aspen Plus pelo Python: abrir e rodar simulações, ler e alterar variáveis, análises de sensibilidade e otimização.
- **`heat-integration`** faz integração energética: *targeting*, síntese de redes de trocadores e *grid diagram*.

As duas ficam no repositório privado **`LSCP-UEM/OpPinch`** e só podem ser usadas em **pesquisa do LSCP** (veja a seção de sigilo).

### Antes de começar

- **Windows com Aspen Plus** (testado no V15). A licença é **de rede da UEM**: funciona na rede do campus; para usar fora dela, faça antes o ***commute*** da licença (empréstimo temporário pelo gerenciador de licenças do Aspen, ainda conectado à rede da UEM). Cada Aspen aberto ocupa uma licença do grupo; para rodar **mais de 4 em paralelo**, avise um professor.
- **Python 3.11** com o pacote **`pywin32`** instalado no **mesmo** Python que roda os scripts. Para integração energética, use um ambiente virtual (`venv`) separado com as versões de `FastPinch/requirements.txt`.
- Trabalhe em **pastas sem acento e sem espaço** (ex.: `C:\pesquisa\`). **Não** use o Google Drive como pasta de trabalho do Aspen.

### Instalação (peça ao agente, em português)

> *"Clone o repositório LSCP-UEM/OpPinch. Na pasta aspen-plus-skill, rode `python -m aspenkit install-skill --agent claude` (ou `--agent antigravity` se eu usar o AGY), me mostre os termos de uso e depois rode `python -m aspenkit doctor`. Não instale pacotes sem me mostrar o comando antes."*

O instalador cria **links** (não cópias) para as duas skills, então um `git pull` no repositório atualiza tudo. Em **PC compartilhado do laboratório**, peça para usar `--workspace <pasta-do-seu-projeto>`, assim a skill fica só no seu projeto. Depois, **abra uma conversa nova** no agente.

### Teste ("hello world")

> *"Use a skill aspen-plus. Rode `python -m aspenkit doctor --full` e me mostre o resultado. Depois abra o examples\HENORCSA.bkp da skill, rode a simulação e me diga o trabalho da turbina e da bomba (kW) e se o run terminou ok, com warnings ou com errors. Feche o Aspen no fim."*

Na primeira resposta, a skill pede para você **confirmar que o uso é pesquisa do LSCP**. Isso é esperado.

### Armadilhas comuns

- **Aspen "fantasma" em segundo plano** segura uma licença. Confira o Gerenciador de Tarefas e feche **só o seu** processo. **Nunca** rode `taskkill /IM AspenPlus.exe`, porque isso derruba o Aspen de **todo mundo** na máquina.
- **Não abra o mesmo arquivo** na janela do Aspen e pelo script ao mesmo tempo.
- **Erro "pywin32 not installed":** quase sempre há dois Pythons no PC. Rode o `doctor`, que mostra a causa e o comando de correção.
- **Erro de licença:** fora da rede do campus sem *commute* (ou com o *commute* vencido), ou todas as licenças em uso.
- **Integração energética:** quem decide quais correntes/aquecedores entram na análise é o **orientador**. O agente deve perguntar, nunca decidir sozinho.

---

## Glossário de Bolso

| Termo | O que significa na prática |
| :--- | :--- |
| **Git** | Programa instalado no seu computador que guarda o histórico de versões dos arquivos (como um "Ctrl+Z com memória infinita"). |
| **GitHub** | Site na nuvem onde guardamos e compartilhamos projetos gerenciados com Git. |
| **Repositório (*Repo*)** | A pasta de um projeto (código, dados, documentos) junto com todo o histórico de alterações. Pode ser **local** (no seu PC) ou **remoto** (no GitHub). |
| **Clone (`git clone`)** | Baixar uma cópia completa de um repositório do GitHub para o seu computador. |
| **Commit (`git commit`)** | Salvar um "ponto de restauração" das suas mudanças locais com uma mensagem curta explicando o que mudou. |
| **Push / Pull** | **`push`** envia seus *commits* do PC para o GitHub; **`pull`** baixa as atualizações do GitHub para o seu PC. |
| **Branch** | Uma "linha do tempo paralela" para testar ideias ou fazer alterações sem bagunçar a versão principal (`main`). **É assim que trabalhamos no LSCP.** |
| **Merge** | Juntar as alterações de uma *branch* de volta na versão principal. |
| **Fork** | Cópia independente de um repositório na **sua** conta do GitHub. No LSCP, só para colaboradores externos autorizados. |
| **Pull Request (PR)** | Pedido formal no GitHub para que a equipe revise suas alterações e faça o *merge* na `main`. |
| **`.gitignore`** | Lista de arquivos e pastas que o Git **nunca** deve enviar ao GitHub (PDFs, dados sigilosos, senhas, arquivos temporários). |
| **Ambiente virtual (`venv`)** | Uma "instalação de Python" isolada para cada projeto, para que versões de bibliotecas de um projeto não quebrem outro. |
| **IA Agêntica** | Aplicativo de IA (como **Google Antigravity** ou **Claude Code**) que não apenas conversa, mas lê/edita arquivos e executa ferramentas no seu projeto. |
| **Skill (`SKILL.md`)** | Um "manual de instruções" modular que ensina o agente de IA a executar uma tarefa específica seguindo as regras do laboratório. |

---

## Boas Práticas na Programação Agêntica (Como Revisar a IA)

> **Regra de ouro:** a IA agêntica é um(a) assistente muito rápido(a), mas **pode errar com extrema confiança**. Em pesquisa científica, **você** é responsável pelo código, pelos resultados e pelas conclusões — nunca aceite uma resposta sem conferir.

### 7 "Sinais Vermelhos" para ficar de olho

1. **Hardcoding e atalhos silenciosos:** em vez de calcular a partir dos seus dados reais, a IA escreve valores fixos no código ou coloca `try/except: pass` (ignorando erros) só para o programa "rodar sem reclamar".
2. **Alucinação científica:** inventar artigos/DOIs que não existem, citar funções de bibliotecas que não funcionam assim ou misturar unidades e fórmulas.
3. **Código lixo e excesso de complexidade (*overengineering*):** gerar centenas de linhas e vários arquivos quando um script simples e legível resolveria — dificultando a auditoria.
4. **Testes "trapaceiros":** quando um teste falha, em vez de corrigir o erro real, a IA altera o teste ou afrouxa a margem de erro só para aparecer "passou".
5. **Mudanças silenciosas nos dados ou parâmetros:** filtrar *outliers*, trocar parâmetros estatísticos ou alterar formatos de entrada sem avisar.
6. **Edições fora do combinado:** modificar arquivos que já estavam funcionando ou deixar arquivos temporários/senhas prontos para subir no GitHub.
7. **Resultado fisicamente impossível:** balanço de massa ou de energia que não fecha, cruzamento de temperaturas num trocador de calor, fração molar negativa ou maior que 1, eficiência acima de 100%. Se a física não fecha, o código está errado — por mais bonito que esteja o gráfico.

### Perguntas prontas para auditar a IA antes de aceitar o código

Copie e cole no chat sempre que a IA terminar uma tarefa importante:

- **Caça a hardcodings e atalhos:**
  > *"Revise o código que você escreveu e liste qualquer valor fixo (hardcoded), fallback silencioso, try/except genérico ou suposição que possa mascarar erros nos meus dados."*
- **Limpeza e simplicidade:**
  > *"Esse código tem código lixo, funções não usadas ou complexidade desnecessária? Mostre como deixá-lo mais simples e fácil de auditar."*
- **Checagem científica ("prova na mão"):**
  > *"Explique passo a passo a lógica e as fórmulas aplicadas aos dados, confira as unidades e rode um exemplo pequeno cujo resultado eu consiga conferir na mão."*
- **Consistência física:**
  > *"Confira se os balanços de massa e energia fecham e se há alguma temperatura, composição ou eficiência fisicamente impossível nos resultados."*
- **Tradução para "humano" (álgebra ou pseudocódigo):**
  > *"Reescreva o que esse código faz em português claro, em forma de equações algébricas ou pseudocódigo legível por humanos — sem jargão críptico — para que qualquer pessoa do laboratório consiga validar a lógica no papel."*
- **Auditoria do que mudou (`git diff`):**
  > *"Resuma exatamente quais arquivos você alterou e por quê. Alguma mudança mexeu fora do que eu pedi?"*
- **Anti-alucinação em referências e bibliotecas:**
  > *"Cite apenas artigos, funções ou dados que você verificou diretamente nos arquivos do projeto ou em fontes reais. Se não tiver certeza, diga claramente."*

### Hábitos simples que protegem seu projeto

- **Peça o plano antes do código:** diga *"Antes de editar qualquer arquivo, me explique o plano em poucos passos"* para evitar retrabalho.
- **Faça `commit` antes de mudanças grandes:** assim, se a IA bagunçar o projeto, você volta para a versão funcional em segundos.
- **Use uma `branch` separada para experimentar:** nunca deixe o agente editar direto na `main`.
- **Um assunto por conversa:** conversas muito longas fazem a IA perder contexto e gerar código inconsistente; terminou uma etapa, inicie um chat limpo.
- **Se não dá para entender, não aceite:** agentes às vezes escrevem explicações em "IA-ês" que mascaram erros de lógica — exija pseudocódigo, equações ou texto claro em português antes de aprovar.
- **Git não é backup de tudo:** arquivos que você não comitou e tudo o que está no `.gitignore` (PDFs, dados, resultados) **não** vão para o GitHub. Mantenha também uma cópia dessas pastas no seu Google Drive.
- **Use PDFs locais como contexto (sem subir para o GitHub):** colocar PDFs de *papers*, apostilas e materiais didáticos em uma pasta local do projeto ajuda muito a IA a acertar equações e referências — mas **nunca faça `git push` de material protegido por direitos autorais** (adicione a pasta ao `.gitignore`).
- **Proteja dados e credenciais:** nunca suba senhas, chaves de API ou dados sigilosos para o GitHub (use `.gitignore`).

### Deixe as regras do grupo num arquivo de contexto

O agente lê automaticamente um arquivo de instruções na raiz do projeto: **`CLAUDE.md`** no Claude Code, **`GEMINI.md`** ou **`AGENTS.md`** no AGY. Peça ao agente para criar esse arquivo com as regras abaixo, assim você não precisa repeti-las a cada conversa:

> *"Crie na raiz do projeto um arquivo de instruções com estas regras: (1) apresente o plano antes de escrever código e espere meu ok; (2) nada de valores fixos (hardcoding): o código deve ler os dados de arquivos de entrada e servir para qualquer caso de estudo; (3) código já validado não é alterado: trabalho novo vai em pastas ou módulos separados; (4) nunca invente nem altere termos do modelo matemático sem consultar meu orientador; (5) use semente aleatória fixa (seed = 42) para resultados reprodutíveis; (6) escreva código, comentários e figuras em inglês."*

---

## Sigilo, Direitos Autorais e Integridade Acadêmica (LSCP-UEM)

- **Patrimônio de pesquisa do grupo:** repositórios privados, códigos e *skills* do **LSCP-UEM** (como `LSCP-UEM/OpPinch` e as skills `aspen-plus` e `heat-integration`) acumulam mais de 20 anos de pesquisa do grupo. O acesso como membro é autorizado **exclusivamente para pesquisa vinculada ao LSCP**.
- **Proibido compartilhar externamente:** **jamais compartilhe, publique, faça *fork* público ou repasse** códigos, pastas de *skills*, cópias ou trechos de repositórios privados para pessoas externas ao grupo sem autorização expressa dos professores do LSCP.
- **A IA também é "fora do grupo":** dados sob sigilo ou de empresas parceiras só podem ser abertos no agente com autorização dos professores (veja a Etapa 5.1).
- **Direitos autorais no GitHub:** é ótima prática manter PDFs de artigos e livros localmente para dar contexto à IA, mas **nunca suba arquivos com direitos autorais** para repositórios remotos (públicos ou privados).
- **Uso de IA em artigos, dissertações e teses:** siga a política da revista e do programa de pós-graduação. Em geral, as revistas exigem **declarar o uso de IA** e **não aceitam IA como autora**. Texto sugerido pela IA deve ser reescrito, conferido e assumido por você; toda referência deve ser verificada na fonte original.
- **Respeite os termos de cada `SKILL.md` e recursos compartilhados:** leia sempre a seção inicial de termos de uso das *skills* do laboratório e respeite os limites das licenças compartilhadas da UEM (por exemplo, as licenças de rede do Aspen Plus).

---

## Checklist: Seu Primeiro Dia no LSCP-UEM

> **Dica de ouro:** você não precisa decorar comandos de terminal! Acostume-se a fazer ~90% do trabalho pedindo em **linguagem natural (português)** direto no chat do agente — e conferindo o que ele executa.

- [ ] Criar uma conta gratuita em [github.com](https://github.com), **ativar a verificação em duas etapas (2FA)** e enviar seu usuário aos professores para liberar acesso aos repositórios do LSCP
- [ ] Instalar o **Git** em [git-scm.com](https://git-scm.com) e o **Python 3.11** em [python.org](https://www.python.org)
- [ ] Instalar o app de IA agêntica usado no seu projeto (**Google Antigravity** ou **Claude Code**)
- [ ] **Desligar o uso dos seus dados para treinamento** nas configurações da conta (Etapa 5.1) e conferir que o app **pede aprovação** antes de rodar comandos (Etapa 5.2)
- [ ] Pedir ao agente que configure seu nome e e-mail no Git — por exemplo: *"Configure meu Git com o nome `<seu nome>` e o e-mail `<seu e-mail do GitHub>`."*
- [ ] Pedir ao agente, em português, para clonar o repositório do seu projeto e proteger sua pasta de PDFs — por exemplo:  
  *"Clone o repositório `<link-do-repo>` numa pasta sem acento (ex.: `C:\pesquisa\`), crie uma branch com meu nome, crie uma pasta local `refs_pdf/` já incluída no `.gitignore` (para nunca subir PDFs com direitos autorais) e me explique a estrutura do projeto."*
- [ ] Criar o arquivo de contexto com as regras do grupo (seção *Deixe as regras do grupo num arquivo de contexto*)
- [ ] Se o seu projeto usa Aspen Plus ou integração energética: **instalar as skills do LSCP** e rodar o teste "hello world" (Etapa 6)
- [ ] Na dúvida, **pergunte aos professores do LSCP** antes de aprovar algo que você não entendeu
