# eco-cont-sandbox

Repositório de homologação. Serve só para testar, de ponta a ponta, uma rota automática de código: um agente
abre PRs a partir de ramos `ze/*` e uma pessoa revisa e aprova.

- Nada aqui é código de produção nem contém dado real.
- O `main` só muda por PR com 1 aprovação humana. Não há push direto, force push nem exclusão, e ninguém tem
  exceção à regra.
- GitHub Actions desligado.

Testes:

```
python3 -m unittest discover -s tests
```
