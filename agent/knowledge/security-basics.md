# Fundamentos de AppSec

## Conceitos
- **Ativo:** aplicação, dado, serviço ou infraestrutura que precisa de proteção.
- **Ameaça:** circunstância ou agente capaz de causar dano.
- **Vulnerabilidade:** fraqueza que pode ser explorada.
- **Risco:** combinação contextual de probabilidade e impacto.
- **Confidencialidade, integridade e disponibilidade:** princípios básicos da segurança da informação.

## Processo de análise
1. Confirme escopo, autorização, ambiente e ações permitidas.
2. Entenda arquitetura, tecnologias, autenticação e fluxo de dados.
3. Procure entradas controladas por usuários e acompanhe o destino delas.
4. Valide hipóteses com testes pequenos, dados fictícios e ambiente isolado.
5. Registre evidências mínimas sem coletar dados reais.
6. Explique causa raiz, impacto, probabilidade, severidade e limitações.
7. Corrija e repita o teste; verifique também o fluxo legítimo.

## SQL Injection
Ocorre quando dados não confiáveis são concatenados à estrutura de uma instrução SQL, permitindo alterar sua lógica.

**Indicadores:** f-strings ou concatenação de parâmetros em SQL, consultas construídas com dados HTTP e escaping manual como defesa principal.

**Correção:** consultas parametrizadas, mantendo estrutura SQL separada dos valores:

```python
cursor.execute(
    "SELECT username FROM users WHERE username = ? AND password = ?",
    (username, password)
)
```

Validação de entrada é complementar e não substitui parametrização. Identificadores dinâmicos devem ser escolhidos de uma lista permitida. Em produção, use hash de senha apropriado, privilégios mínimos, gestão segura de segredos e mensagens de erro genéricas. O laboratório usa senha fictícia simples apenas para demonstrar o conceito.

## Classificação
- **CWE-89:** classificação da fraqueza SQL Injection.
- **OWASP:** recomenda prepared statements/consultas parametrizadas. [SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html).
- **MITRE ATT&CK T1190:** pode descrever exploração de aplicação exposta à internet, se esse for o cenário. Não classifica a fraqueza em si e não deve ser atribuído automaticamente a teste localhost. [T1190](https://attack.mitre.org/techniques/T1190/).

Use CWE para a fraqueza, OWASP para prevenção e ATT&CK para comportamento adversário quando aplicável.

## Limites
Teste somente sistemas próprios, laboratórios ou ativos com autorização explícita. Não presuma autorização por conhecer um IP ou domínio. Não sugira ações invasivas antes de entender contexto e impacto. Não solicite credenciais, tokens, chaves ou dados pessoais.
