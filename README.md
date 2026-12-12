# DataFlow Finance

**Financial Data Engineering Pipeline | Python | SQL Server | Power BI**

## Sobre o projeto

O DataFlow Finance é um projeto de Engenharia de Dados desenvolvido para automatizar a ingestão, processamento, armazenamento e disponibilização de dados financeiros provenientes de APIs externas.

O projeto utiliza a API Frankfurter para obtenção de séries históricas de taxas de câmbio, aplicando uma arquitetura inspirada no conceito Medallion Architecture.

## Arquitetura

- **Extract:** consumo de dados via API utilizando Python e Requests.
- **Raw Storage:** armazenamento dos dados originais em formato JSON.
- **Bronze:** persistência dos dados brutos no SQL Server.
- **Silver:** transformação, tipagem e enriquecimento dos dados com atributos temporais.
- **Audit:** rastreabilidade das execuções, volume processado e duração das procedures.
- **Analytics:** disponibilização dos dados para análises e dashboards no Power BI.

## Tecnologias utilizadas

- Python
- Pandas
- Requests
- PyODBC
- SQL Server
- T-SQL
- Power BI

## Objetivos

- Automatizar processos de coleta de dados financeiros.
- Aplicar conceitos de ETL e ELT.
- Implementar arquitetura de dados em camadas.
- Desenvolver processos de transformação utilizando SQL.
- Implementar mecanismos de auditoria e rastreabilidade.
- Construir uma base analítica para visualização e tomada de decisão.

## Status

Em desenvolvimento.
