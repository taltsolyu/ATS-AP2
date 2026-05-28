document.getElementById("form-compra").addEventListener("submit", async function (event) {
  event.preventDefault();

  const produtoId = document.getElementById("produto_id").value;
  const quantidade = document.getElementById("quantidade").value;
  const mensagem = document.getElementById("mensagem");

  const resposta = await fetch("/comprar", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ produto_id: produtoId, quantidade: quantidade })
  });

  const dados = await resposta.json();

  if (resposta.ok) {
    mensagem.textContent = dados.mensagem;
  } else {
    mensagem.textContent = dados.erro;
  }
});
