# GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

Projeto baseado no [DIO Agent oficial](https://github.com/digitalinnovationone/dio-agent), especializado em Segurança de Aplicações (AppSec).

## O que foi criado
- `skills/vulnerability-analysis/SKILL.md`: processo para analisar vulnerabilidades, avaliar riscos, recomendar correções e validar mitigação.
- `skills/vulnerability-analysis/README.md`: documentação da skill.
- `agent/knowledge/security-basics.md`: fundamentos de AppSec, SQL Injection, CWE, OWASP e MITRE ATT&CK.
- `agent/persona.md`: especialização do mentor em AppSec.
- `AGENTS.md`: registro da base de conhecimento e da skill.
- `appsec-lab/app_vulneravel.py`: login vulnerável, apenas para laboratório local.
- `appsec-lab/app.py`: versão corrigida com consulta parametrizada.
- `tests/test_sql_injection.py`: testes automatizados antes/depois.
- `docs/appsec-validation.md`: roteiro de validação e checklist de evidências.

## Abrir no Hermes
1. Instale o Hermes conforme a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Clone e entre na raiz:
   ```bash
   git clone https://github.com/wesleysamp4io/-GuardAI-Agente-Inteligente-para-Ciberseguran-a-e-An-lise-de-Vulnerabilidades.git
   cd -GuardAI-Agente-Inteligente-para-Ciberseguran-a-e-An-lise-de-Vulnerabilidades
   ```
3. Execute `hermes` nesse diretório para que o harness leia `AGENTS.md`, persona, conhecimento e skills. Veja a [documentação da CLI](https://hermes-agent.nousresearch.com/docs/user-guide/cli).

## Laboratório SQL Injection
Requer Python 3.10+. No PowerShell:
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py appsec-lab/app_vulneravel.py
```
Acesse `http://127.0.0.1:5000`. Credenciais fictícias: `aluno / dio123`. Use no usuário `' OR 1=1 -- ` e senha fictícia para observar a falha. A aplicação vulnerável aceita o login indevidamente.

Encerre o servidor e rode `py appsec-lab/app.py`. Repita a entrada: deve ser rejeitada. `aluno / dio123` deve continuar funcionando. O servidor escuta apenas em `127.0.0.1`; não o exponha à rede.

Na raiz, execute os testes: `pytest -q`.

## Prompt para testar
> Revise `appsec-lab/app_vulneravel.py` como código de laboratório autorizado. Identifique SQL Injection, explique a causa raiz, impacto e severidade, relacione CWE-89 e OWASP, avalie se ATT&CK se aplica e compare com `appsec-lab/app.py`. Não teste alvos externos.

## Evidências
Capture telas reais no Hermes/terminal: perguntas de escopo e autorização, análise do código vulnerável, revisão da correção e testes passando. Não inclua segredos ou dados pessoais.

## Referências
- [DIO Agent oficial](https://github.com/digitalinnovationone/dio-agent)
- [OWASP SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/)

CWE-89 classifica a fraqueza SQL Injection. T1190 só se aplica quando o cenário envolve aplicação exposta à internet; localhost não demonstra isso.
