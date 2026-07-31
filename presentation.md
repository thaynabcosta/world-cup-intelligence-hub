Para a contabilização de vitórias, foi utilizado o campo winner fornecido pela API, permitindo reconhecer partidas decididas nos pênaltis. Para a média de gols, foram considerados apenas os gols da partida, desconsiderando cobranças da disputa de pênaltis.

---
A aplicação extrai apenas os dados necessários para os casos de uso, evitando acoplar o processamento ao retorno completo da API.

---
 Primeiro transformei o retorno aninhado da API em registros tabulares. Depois apliquei as regras de limpeza sobre essa estrutura normalizada.

 -----

 "A coluna date ainda está como texto. Caso fosse necessário fazer análises temporais, eu converteria para datetime."

 ----
 A implementação foi pensada para trabalhar com diferentes edições da Copa do Mundo. Entretanto, durante o desenvolvimento, a API utilizada disponibilizou apenas os dados da edição de 2022 no plano gratuito.
 ---
 ----
 Os campos home_winner e away_winner apresentam valores nulos nos empates. Esses valores não foram tratados como erro, pois representam uma informação válida da regra de negócio.
 --
 Para contabilizar vitórias, foram utilizados os campos home_winner e away_winner fornecidos pela API, em vez de inferir o vencedor apenas pelo placar.

 -- Os gols da disputa de pênaltis não foram adicionados ao total de gols da competição.

--
A soma das vitórias foi comparada com a quantidade de partidas menos os empates, garantindo consistência entre os resultados.
---
A estrutura atual ainda será refatorada para reduzir o acoplamento entre os módulos e evitar execução automática durante imports.
