# Exemplos comentados: boa e ruim

## Exemplo ruim

> **Título:** Ajustar tela de login
>
> Arrumar o login que está com problema, o time de suporte reclamou.

Problemas: não diz qual é o problema, não tem persona, não tem "para quê", não tem critério de aceite testável. Impossível estimar ou revisar com confiança.

## Exemplo bom

> **Título:** Exibir mensagem de erro específica ao falhar login por senha incorreta
>
> **Como** usuário cadastrado
> **Quero** ver uma mensagem clara quando erro minha senha
> **Para** entender o que fazer, em vez de só ver "erro genérico"
>
> **Critérios de aceite:**
> - Dado um usuário cadastrado, quando ele digita e-mail correto e senha incorreta, então o sistema exibe "Senha incorreta. Tente novamente."
> - Dado um usuário cadastrado, quando ele erra a senha 5 vezes seguidas, então o sistema bloqueia novas tentativas por 15 minutos e exibe aviso disso.
>
> **Anexo:** print do erro genérico atual + link do chamado de suporte original

## O que muda

A versão boa tem escopo claro, motivo explícito, e critérios testáveis o bastante para o QA escrever caso de teste sem precisar perguntar nada a mais.

---

[[Voltar: Escrita de história de usuário|Agil-Escrita-de-historia-de-usuario]] | [[Inicio|Home]]
