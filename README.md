### Como Executar

Este projeto utiliza Docker Compose para gerenciar todos os serviços. Certifique-se de ter o Docker instalado e rodando em sua máquina.

1.  Clone este repositório para o seu ambiente local.
2.  Navegue até o diretório do projeto no seu terminal.
3.  Execute o comando para subir todos os serviços e construir as imagens:

```bash
docker compose up --build -d

### Arquitetura do Projeto

O pipeline de dados segue a arquitetura ELT (Extract, Load, Transform), onde cada componente tem uma função clara:

`Web Scraping (Python)` -> `Orquestração (Airflow)` -> `Ingestão (PostgreSQL)` -> `Transformação (dbt)` -> `Visualização (Metabase)`

A arquitetura completa é orquestrada pelo Docker Compose, garantindo que o ambiente seja portátil e reproduzível.

### Resultado Final

O projeto resulta em um dashboard interativo no Metabase que visualiza os dados transformados pelo dbt.

![Dashboard de Análise](meu-dashboard.png)
