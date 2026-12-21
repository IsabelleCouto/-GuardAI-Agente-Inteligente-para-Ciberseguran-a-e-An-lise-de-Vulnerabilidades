# Fundamentos de segurança da informação e AppSec

Este material orienta análises defensivas. Ele não substitui normas internas, threat modeling, testes autorizados ou avaliação especializada.

## Conceitos essenciais

- **Ativo:** dado, sistema, serviço, dispositivo ou processo que possui valor para a organização.
- **Ameaça:** circunstância ou agente capaz de explorar uma fraqueza e causar dano.
- **Vulnerabilidade:** fraqueza em software, configuração, processo ou arquitetura que pode ser explorada.
- **Risco:** combinação da probabilidade de um evento e da consequência que ele pode causar.
- **Exploit:** técnica ou código que aproveita uma vulnerabilidade. A análise deve evitar instruções operacionais contra alvos sem autorização.
- **Mitigação:** medida que reduz a probabilidade ou o impacto.
- **Risco residual:** risco que permanece após a aplicação dos controles.

Uma vulnerabilidade não significa automaticamente que houve comprometimento. A análise deve considerar exposição, pré-condições, controles existentes e evidências.

## Tríade CIA

A tríade CIA descreve três propriedades fundamentais:

1. **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação. Exemplos de controles: autenticação, autorização, criptografia e gestão de segredos.
2. **Integridade:** dados e sistemas permanecem corretos e não são alterados indevidamente. Exemplos: validação, controle de acesso, assinaturas, logs protegidos e trilhas de auditoria.
3. **Disponibilidade:** serviços e dados permanecem acessíveis quando necessários. Exemplos: redundância, backups testados, monitoramento, capacidade e proteção contra abuso de recursos.

Uma falha pode afetar mais de uma propriedade ao mesmo tempo.

## Avaliação de risco

Avalie separadamente:

- **Impacto:** consequência plausível caso a falha seja explorada (baixo, médio, alto ou crítico).
- **Probabilidade:** chance contextual de exploração, considerando exposição, facilidade, pré-condições, privilégios necessários e controles existentes (baixa, média ou alta).
- **Severidade:** prioridade resultante da combinação entre impacto e probabilidade.

Use a matriz orientativa abaixo. Ela é uma convenção qualitativa para triagem, não uma pontuação CVSS.

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| Baixo | Baixa | Baixa | Média |
| Médio | Baixa | Média | Alta |
| Alto | Média | Alta | Crítica |
| Crítico | Alta | Crítica | Crítica |

Explique a justificativa da classificação. Se faltarem dados, marque a avaliação como preliminar e diga o que precisa ser confirmado.

## Referenciais: não confundir

- **CWE:** categoria/tipo de fraqueza (ex.: CWE-89 para SQL Injection).
- **CVE:** identificador de uma vulnerabilidade específica catalogada.
- **CVSS:** metodologia de pontuação técnica de severidade; não deve ser inventada sem vetores e evidências suficientes.
- **OWASP Top 10:** referência de categorias de riscos comuns em aplicações web.
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas observadas em comportamentos adversários. Só associe uma técnica quando o comportamento analisado realmente corresponder; ATT&CK não é uma taxonomia de vulnerabilidades.

## Boas práticas defensivas

- Use consultas parametrizadas e APIs seguras para acesso a dados.
- Valide entradas conforme regras de negócio e codifique saídas conforme o contexto.
- Aplique menor privilégio em contas, processos, serviços e banco de dados.
- Armazene segredos fora do código-fonte e faça rotação quando necessário.
- Mantenha dependências e sistemas atualizados com processo de mudança.
- Use autenticação forte, autorização no servidor e gestão segura de sessão.
- Desabilite serviços, portas, permissões e funcionalidades desnecessárias.
- Registre eventos relevantes sem armazenar senhas, tokens ou dados sensíveis.
- Faça backups e teste a restauração.
- Segmente ambientes e proteja dados de desenvolvimento.
- Inclua revisão de segurança no fluxo de pull request e antes da publicação.

## Princípios para uma análise responsável

1. Confirme autorização e escopo antes de testes ativos.
2. Prefira análise estática e laboratório isolado quando possível.
3. Preserve evidências mínimas, sem coletar dados pessoais desnecessários.
4. Não execute ações destrutivas nem teste disponibilidade em produção sem plano aprovado.
5. Recomende correções específicas e valide com testes que demonstrem o comportamento esperado.
