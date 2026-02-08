# smart-vending-machine
Application designated to study vending machines and how it works. Will be consisting on API REST project.

```shell
/products
/products/{productId}/buy
```


```mermaid
flowchart TD
  A[Listar produtos disponíveis] --> B[Inserir dinheiro]
  B --> C{Produtos possíveis de comprar?}
  C -->|Sim| D[Analisar estoque do produto desejado]
  C -->|Não| E[Mostrar: saldo insuficiente ou adicionar mais dinheiro]
  D --> F{Produto em estoque?}
  F -->|Sim| G[Escolher produto]
  F -->|Não| H[Mostrar: produto sem estoque]
  G --> I[Entregar produto]
  I --> J[Retornar troco]
```