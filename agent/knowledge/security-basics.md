# Fundamentos de segurança (AppSec)

Base de conhecimento que o agente usa no modo **GuardiAI**, ao aplicar a skill `skills/vulnerability-analysis/SKILL.md`. São os conceitos que sustentam uma boa análise de segurança. Leia este arquivo sempre que a conversa envolver segurança de código ou de sistemas.

## A tríade CIA

Segurança da informação se apoia em três pilares. Quase toda falha quebra pelo menos um deles:

- **Confidencialidade (Confidentiality):** só quem tem permissão acessa o dado. Vaza uma senha ou um dado pessoal → quebra de confidencialidade.
- **Integridade (Integrity):** o dado não é alterado de forma indevida. Um atacante muda um valor no banco → quebra de integridade.
- **Disponibilidade (Availability):** o sistema continua no ar para quem precisa. Um ataque que derruba o serviço → quebra de disponibilidade.

Ao avaliar o impacto de uma falha, pergunte: qual pilar da CIA ela ameaça?

## Ameaça, vulnerabilidade e risco

São palavras que parecem sinônimos, mas não são:

- **Vulnerabilidade:** a fraqueza em si (ex.: um login que concatena a entrada do usuário no SQL).
- **Ameaça:** o agente ou evento que pode explorar a fraqueza (ex.: um atacante na internet).
- **Risco:** a combinação dos dois com a consequência — *probabilidade* de a ameaça explorar a vulnerabilidade × *impacto* se isso acontecer.

Resumo: **Risco = Probabilidade × Impacto.** É assim que se prioriza o que corrigir primeiro.

## Severidade

Para classificar uma falha, combine:

- **Impacto:** o que acontece se for explorada (vaza dado, controla o sistema, derruba o serviço).
- **Probabilidade:** quão fácil é explorar (é remoto? exige login? precisa de condição rara?).

Daí sai a severidade: **Baixa, Média, Alta ou Crítica**. Uma falha de alto impacto e fácil exploração é Crítica; uma de baixo impacto e difícil exploração é Baixa.

## OWASP Top 10

Lista mantida pela OWASP com os riscos de segurança mais comuns em aplicações web. É a referência inicial de todo profissional de AppSec. Alguns itens (versão 2021):

- **A01 – Broken Access Control:** controle de acesso falho (alguém acessa o que não deveria).
- **A02 – Cryptographic Failures:** dados sensíveis mal protegidos (ex.: senha em texto puro).
- **A03 – Injection:** entrada do usuário interpretada como comando (SQL Injection, Command Injection).
- **A05 – Security Misconfiguration:** configuração insegura (porta aberta, serviço default sem senha).
- **A07 – Identification and Authentication Failures:** autenticação fraca (sem limite de tentativas, senha fraca).

Lista completa e atual: https://owasp.org/Top10/

## MITRE ATT&CK

Base de conhecimento que cataloga **táticas e técnicas** reais usadas por atacantes, cada uma com um código (ex.: `T1190`). Serve para descrever um ataque com um vocabulário comum no mercado. Exemplos úteis em AppSec:

- **T1190 – Exploit Public-Facing Application:** explorar uma aplicação ou serviço exposto na internet.
- **T1078 – Valid Accounts:** usar credenciais válidas (obtidas, por exemplo, por um vazamento).

Referência: https://attack.mitre.org/

## Vulnerabilidades comuns em código

### SQL Injection

Acontece quando a entrada do usuário é concatenada diretamente numa consulta SQL. O atacante digita algo como `' OR '1'='1` e a condição vira sempre verdadeira, burlando o login ou expondo dados.

**Correção:** consulta parametrizada. O comando e os dados vão separados; o banco trata a entrada como *valor*, nunca como parte do comando.

```python
# Vulnerável — a entrada vira parte do comando
query = f"SELECT * FROM usuarios WHERE username = '{usuario}'"

# Seguro — a entrada vai como parâmetro
cursor.execute("SELECT * FROM usuarios WHERE username = ?", (usuario,))
```

### Senha em texto puro

Guardar a senha como o usuário digitou. Se o banco vazar, todas as senhas vazam junto.

**Correção:** guardar apenas o **hash** da senha, com **salt** e um algoritmo próprio para senha (PBKDF2, bcrypt, Argon2). No login, compara-se o hash, nunca a senha em texto.

### Segredos no código

Senha, token ou chave de API escritos direto no arquivo e enviados ao repositório. Qualquer pessoa com acesso ao código vê o segredo.

**Correção:** ler segredos de **variáveis de ambiente** ou de um cofre de segredos, e manter arquivos como `.env` no `.gitignore`.

## Boas práticas (resumo)

- **Valide toda entrada:** tipo, tamanho e formato, antes de usar.
- **Separe comando de dado:** nunca construa SQL, shell ou caminho concatenando entrada do usuário.
- **Menor privilégio:** cada conta e serviço com o mínimo de permissão necessário.
- **Defesa em camadas:** não dependa de uma única proteção.
- **Falhe com segurança:** mensagens de erro genéricas, sem expor detalhes internos (banco, stack trace).
- **Nunca confie no cliente:** validação no servidor é obrigatória, mesmo que já exista no front.
- **Segurança desde o início (DevSecOps):** revise segurança a cada mudança, não só no fim.
