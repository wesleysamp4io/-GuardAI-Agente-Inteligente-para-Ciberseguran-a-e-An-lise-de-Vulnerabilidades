# Validação do laboratório GuardAI / AppSec

## Objetivo
Comparar um login deliberadamente vulnerável com a versão corrigida por consulta parametrizada. Os testes usam SQLite, credenciais fictícias e banco temporário. O servidor local escuta somente em `127.0.0.1`.

## Reproduzir a falha
1. Instale dependências com `python -m pip install -r requirements.txt`.
2. Execute `python appsec-lab/app_vulneravel.py`.
3. Acesse `http://127.0.0.1:5000`.
4. No campo usuário, use `' OR 1=1 -- ` e uma senha fictícia. A versão vulnerável aceita indevidamente a autenticação.
5. Encerre o servidor.

A causa é a interpolação dos campos do formulário dentro da instrução SQL.

## Verificar a correção
1. Execute `python appsec-lab/app.py`.
2. Repita a mesma entrada: a resposta deve ser credenciais inválidas.
3. Teste `aluno / dio123`: o login legítimo deve continuar funcionando.
4. Na raiz, execute `pytest -q`.

## Interpretação
- Fraqueza: CWE-89 (SQL Injection).
- Correção: consulta parametrizada.
- MITRE ATT&CK T1190 pode contextualizar exploração de aplicação exposta à internet; o teste em localhost não prova exposição externa.

## Evidências
Capture telas reais do Hermes/terminal com o agente perguntando sobre autorização, análise do código vulnerável, explicação da consulta parametrizada e testes concluídos. Não inclua segredos ou dados pessoais.
