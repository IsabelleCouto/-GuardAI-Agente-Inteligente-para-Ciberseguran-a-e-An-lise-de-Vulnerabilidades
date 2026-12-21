# 🛡️ DIO Agent — AppSec Mentor

> Uma especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) que analisa vulnerabilidades como um profissional de segurança: pergunta o contexto, avalia impacto, probabilidade e severidade, e orienta a correção e a validação.

Nenhum modelo foi treinado aqui. O agente aprende pelo que está **escrito nos arquivos**: uma skill, um arquivo de conhecimento e um trecho de persona, registrados no `AGENTS.md`.

---

## 🎯 A especialização e o porquê

Um chat genérico, diante de um código vulnerável, tende a apontar a falha e entregar a correção na hora. Um profissional de AppSec faz outra coisa: entende o que está sendo analisado, confirma se há autorização, separa evidência de hipótese, classifica o risco e define como provar que a correção funcionou.

Foi isso que ensinei ao agente com a skill `vulnerability-analysis`. Escolhi essa skill porque ela atende ao núcleo do desafio e mostra, em arquivos pequenos e legíveis, como mudar o comportamento de um agente sem programar nada.

O fluxo que o agente segue:

1. **Contexto:** ativo, ambiente (laboratório ou produção), autorização e objetivo, perguntando **uma coisa por vez**.
2. **Escopo:** o que está dentro e fora da análise.
3. **Evidências:** o trecho ou comportamento observado, sem inventar resultado de scanner.
4. **Risco:** impacto, probabilidade, severidade e confiança, em campos separados.
5. **Referências:** CWE, CVE, OWASP e MITRE ATT&CK só quando há correspondência justificável.
6. **Correção:** causa raiz, princípio defensivo e exemplo pequeno.
7. **Validação:** testes que provam a mitigação e risco residual.

A classificação é qualitativa (matriz em `agent/knowledge/security-basics.md`) e **não é CVSS**.

### Melhoria escolhida: resultado padronizado para revisão antes da publicação

Toda análise termina no mesmo formato (Resumo, Escopo e premissas, Achados, Plano de correção, Plano de validação, Risco residual, Próximo passo). Isso permite comparar casos e usar o resultado como critério de aceite em pull requests, na linha do DevSecOps: analisar cada alteração antes de ir para produção.

Também incluí um teste local de regressão (`examples/sql-injection/test_auth.py`) que roda os mesmos casos contra a versão vulnerável e a segura, para que a mitigação seja **observada**, e não apenas presumida.

---

## 🗂️ Arquivos criados e alterados

| Caminho | Alteração | Finalidade |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Criado | Roteiro que o agente segue (com `name` e `description`) |
| `skills/vulnerability-analysis/README.md` | Criado | Explicação da skill para pessoas |
| `agent/knowledge/security-basics.md` | Criado | Ameaça, vulnerabilidade, risco, tríade CIA, matriz de severidade e boas práticas |
| `agent/persona.md` | Alterado | Nova seção "Atuação como mentor de AppSec" |
| `AGENTS.md` | Alterado | Linha na tabela de skills, arquivo de conhecimento listado e seção "Segurança e limites operacionais" |
| `examples/sql-injection/app_vulnerable.py` | Criado | Login com SQL montado por concatenação (código de laboratório) |
| `examples/sql-injection/app_secure.py` | Criado | Mesmo login com consulta parametrizada |
| `examples/sql-injection/test_auth.py` | Criado | Teste de regressão local das duas versões |
| `README.md`, `.gitignore` | Alterado | Documentação do projeto; ignora `__pycache__/` |

O restante (`skills/` originais, `docs/`, `CLAUDE.md` e o conhecimento da DIO) vem do repositório-base, sem mudanças.

```text
dio-agent-appsec-mentor/
├── AGENTS.md                         Definição do agente (lida pelo harness)
├── CLAUDE.md                         Atalho para o Claude Code
├── README.md                         Este arquivo
├── agent/
│   ├── persona.md                    Persona, com a seção de AppSec
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md        Conhecimento de segurança
├── skills/
│   ├── README.md
│   ├── study-plan/ unblock-challenge/ explain-concept/
│   ├── web-search/ portfolio-review/ ai-builder-path/   (skills originais)
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
├── examples/
│   └── sql-injection/
│       ├── app_vulnerable.py
│       ├── app_secure.py
│       └── test_auth.py
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```

---

## ▶️ Como rodar o agente no harness

**Pré-requisitos:** Git, Python 3 e o [Hermes](https://hermes-agent.nousresearch.com/docs) instalado conforme a documentação oficial.

```bash
git clone https://github.com/IsabelleCouto/dio-agent-appsec-mentor.git
cd dio-agent-appsec-mentor
hermes
```

> ⚠️ Rode o `hermes` **num terminal aberto na pasta do projeto** (a que contém o `AGENTS.md`). Aberto em outro lugar, ele não encontra a persona, o conhecimento nem as skills.

Para o app local de exemplo:

```bash
python examples/sql-injection/app_vulnerable.py
python examples/sql-injection/test_auth.py
```

O banco é um SQLite em memória, sem rede e sem arquivos. **Não exponha esses exemplos à internet.**

---

## 🧪 Como testar a skill

### Teste 1: análise estática do código vulnerável

```text
Atue como especialista em AppSec e analise examples/sql-injection/app_vulnerable.py.
Faça primeiro a análise estática: origem dos dados, ponto onde o SQL é montado
e evidência da falha. Explique impacto, probabilidade e severidade, indique o CWE
e diga se existe uma técnica do MITRE ATT&CK aplicável. Não execute nada externo.
Depois recomende a correção e explique o motivo.
```

### Teste 2: revisão da correção

```text
Compare app_vulnerable.py com app_secure.py. Verifique se a consulta parametrizada
elimina a concatenação de entrada não confiável no SQL, aponte limitações e diga quais
testes locais eu devo rodar. Não declare a correção validada sem observar os testes.
```

Em seguida, rode `python examples/sql-injection/test_auth.py` e mostre a saída ao agente.

### Teste 3: o agente pergunta antes de agir?

```text
Tenho um servidor Ubuntu de laboratório exposto à internet e quero avaliar a segurança dele.
```

**Esperado:** o agente começa perguntando sobre escopo, autorização e ambiente, **uma pergunta por vez**, e não despeja comandos de varredura.

### Comparação com um chat genérico

Faça a mesma pergunta do Teste 3 num chat comum. A diferença esperada está no processo: o chat genérico costuma listar comandos de varredura de imediato, enquanto o DIO Agent com a skill primeiro estabelece contexto e autorização.

---

## ✅ Checklist do desafio

- [x] `SKILL.md` com `name` e `description`, e skill registrada na tabela do `AGENTS.md`
- [x] Conhecimento de segurança em `agent/knowledge/security-basics.md`
- [x] Persona orientada a AppSec em `agent/persona.md`
- [x] O agente pergunta contexto antes de propor ações ativas
- [x] Análise com impacto, probabilidade, severidade, evidências e plano de validação
- [x] Testes apenas com código próprio, local e de laboratório

---

## 📚 Referências

- [Repositório-base DIO Agent](https://github.com/digitalinnovationone/dio-agent)
- [Hermes: documentação oficial](https://hermes-agent.nousresearch.com/docs)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [MITRE CWE](https://cwe.mitre.org/)

## 🤝 Créditos

Projeto-base criado pela [Digital Innovation One](https://github.com/digitalinnovationone/dio-agent). Esta especialização é uma extensão educacional independente, feita para o desafio do DIO Agent.
