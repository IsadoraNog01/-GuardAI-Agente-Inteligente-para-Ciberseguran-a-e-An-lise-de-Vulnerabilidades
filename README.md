# GuardAI Agente Inteligente para Ciberseguran a e An lise de Vulnerabilidades


# Etapa 1 - Registro de atividades
- Instalação e configuração do Hermes.
- Download e extração do repositório DIO Agent, disponibilizado pela Digital Innovation One no GitHub.
- Exploração da estrutura de diretórios e arquivos do agente.
- Reconhecimento dos arquivos de configuração e dos componentes responsáveis pelo comportamento do agente.

<img width="1739" height="957" alt="{FD4F5847-6590-46AD-BA9C-263DBFB50BEC}" src="https://github.com/user-attachments/assets/2ffe8d39-be1f-463f-a469-9ff06b2b350b" />

# Etapa 2 – Análise e correção de SQL Injection

Nesta etapa, foi desenvolvida uma aplicação em Python (app.py) com uma funcionalidade de login inicialmente vulnerável a SQL Injection, utilizando a concatenação direta dos dados informados pelo usuário na consulta SQL.

Com o auxílio do DIO Agent, foi realizada uma análise do código para identificar a vulnerabilidade, compreender seu funcionamento, avaliar os possíveis impactos e relacioná-la às referências de segurança, incluindo o MITRE ATT&CK.

Após a identificação da falha, o código foi corrigido por meio da implementação de consultas parametrizadas (Prepared Statements), impedindo que as entradas fornecidas pelo usuário fossem interpretadas como parte da instrução SQL.

Por fim, foi realizada uma nova análise com o agente para verificar a correção e confirmar a mitigação da vulnerabilidade.

<img width="1739" height="957" alt="{46907CCF-A4BC-446B-B249-AD6A9B2C13EF}" src="https://github.com/user-attachments/assets/f2f6317d-a660-47e2-9dfa-8d2a7694b13e" />

<img width="1738" height="950" alt="{E93E831F-533E-4CE2-9502-790041162C9E}" src="https://github.com/user-attachments/assets/c4b2581c-a60c-492e-9d70-08905d175d1f" />

<img width="1738" height="950" alt="{5DB7BC33-2D20-42D9-B4CB-9570E8D96676}" src="https://github.com/user-attachments/assets/65ae3466-71bf-4be0-a37d-135da3e69210" />

# Etapa 3 – Criação da Skill de Análise de Vulnerabilidades e Fundamentos de Segurança da Informação

Nesta etapa, foi desenvolvida uma nova skill denominada `vulnerability-analysis`, com o objetivo de especializar o DIO Agent na identificação, análise e mitigação de vulnerabilidades.

Foi criado o arquivo `SKILL.md`, contendo as orientações e etapas que o agente deve seguir durante uma análise de segurança, além de um `README.md` para documentar sua finalidade e utilização.

Também foi elaborada uma base de conhecimento sobre os fundamentos de Segurança da Informação, contemplando conceitos como vulnerabilidade, ameaça, risco, a tríade CID (Confidencialidade, Integridade e Disponibilidade) e boas práticas de segurança.

Por fim, foram realizados ajustes na personalidade do agente (`persona.md`) e no arquivo `AGENTS.md`, permitindo que ele reconheça quando utilizar a nova habilidade e conduza análises de maneira mais estruturada, contextualizada e orientada à segurança.

<img width="1731" height="882" alt="image" src="https://github.com/user-attachments/assets/38bb5ebb-2830-4006-b037-40ff69513d40" />


<img width="2099" height="949" alt="image" src="https://github.com/user-attachments/assets/95003e2b-8e6f-4b48-ba47-d67b9d8a9eaf" />


<img width="2101" height="950" alt="image" src="https://github.com/user-attachments/assets/081cde54-b8eb-46f7-8c64-564f4bd57aee" />


<img width="2104" height="931" alt="image" src="https://github.com/user-attachments/assets/f492b641-11ec-404b-9e63-e7f6defe6350" />


<img width="2100" height="935" alt="{B4D704F1-AC59-4D28-8D46-C5E16A83BB2F}" src="https://github.com/user-attachments/assets/a8689172-2e00-4c8f-bc65-6d7b9f6ac86b" />
