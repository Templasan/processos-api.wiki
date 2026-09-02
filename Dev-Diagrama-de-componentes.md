# Diagrama de componentes

Representação visual de como as partes do sistema se conectam — o complemento visual da [[Visão geral do sistema|Dev-Visao-geral-do-sistema]].

## O que incluir

- Cada componente/serviço principal, como uma caixa
- As conexões entre eles (chamada síncrona, fila assíncrona, evento) com a direção clara
- Fronteiras externas: onde o sistema conversa com [[Integrações externas|Dev-Integracoes-externas]]
- Banco(s) de dados e quem acessa cada um

## Como manter

Prefira uma ferramenta de diagrama versionável como texto (ex.: Mermaid, PlantUML) em vez de imagem estática — assim o diagrama pode ser revisado como código, dentro do próprio [[Code review|Dev-Code-review]], e não fica desatualizado silenciosamente. Se a mudança em código altera a forma como componentes se conectam, atualizar o diagrama faz parte da [[Definition of Done|Agil-Definition-of-Done]] daquela entrega.

---

[[Voltar: arquitetura|Dev-arquitetura]] | [[Inicio|Home]]
