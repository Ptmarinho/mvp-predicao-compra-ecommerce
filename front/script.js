const URL_API = "http://127.0.0.1:5000/predicao";

// Campos que a tela mostra em outra unidade e que precisam ser convertidos para a API
const CAMPOS_EM_MINUTOS = ["administrative_duration", "informational_duration", "product_related_duration"];
const CAMPOS_EM_PERCENTUAL = ["bounce_rates", "exit_rates"];
const CAMPOS_INTEIROS = ["administrative", "informational", "product_related",
  "operating_systems", "browser", "region", "traffic_type"];

// Exemplos baseados nos perfis de sessão identificados no notebook (unidades da tela)
const EXEMPLOS = {
  decidido: {
    product_related: 30, product_related_duration: 20, administrative: 2, administrative_duration: 1,
    informational: 0, informational_duration: 0, bounce_rates: 0, exit_rates: 1.5, page_values: 40,
    month: "Nov", visitor_type: "Returning_Visitor", special_day: 0, weekend: false,
  },
  explorador: {
    product_related: 45, product_related_duration: 28, administrative: 4, administrative_duration: 2,
    informational: 2, informational_duration: 1.5, bounce_rates: 0.4, exit_rates: 1.9, page_values: 5,
    month: "May", visitor_type: "Returning_Visitor", special_day: 0, weekend: false,
  },
  rejeicao: {
    product_related: 1, product_related_duration: 0, administrative: 0, administrative_duration: 0,
    informational: 0, informational_duration: 0, bounce_rates: 20, exit_rates: 20, page_values: 0,
    month: "May", visitor_type: "Returning_Visitor", special_day: 0, weekend: false,
  },
};

const formulario = document.getElementById("formulario");
const botaoPrever = formulario.querySelector(".botao-prever");

function preencherExemplo(nome) {
  const exemplo = EXEMPLOS[nome];
  Object.entries(exemplo).forEach(([campo, valor]) => {
    const elemento = formulario.elements[campo];
    if (elemento.type === "checkbox") {
      elemento.checked = valor;
    } else {
      elemento.value = valor;
    }
  });
  esconder("resultado");
  esconder("erro");
}

function montarSessao() {
  const sessao = {};
  Array.from(formulario.elements)
    .filter((elemento) => elemento.name)
    .forEach((elemento) => {
      const { name: campo } = elemento;
      if (elemento.type === "checkbox") {
        sessao[campo] = elemento.checked;
      } else if (elemento.tagName === "SELECT") {
        sessao[campo] = elemento.value;
      } else {
        let valor = Number(elemento.value);
        if (CAMPOS_EM_MINUTOS.includes(campo)) valor *= 60;
        if (CAMPOS_EM_PERCENTUAL.includes(campo)) valor /= 100;
        if (CAMPOS_INTEIROS.includes(campo)) valor = Math.round(valor);
        sessao[campo] = valor;
      }
    });
  return sessao;
}

function exibirResultado({ compra, probabilidade, mensagem }) {
  const percentual = (probabilidade * 100).toFixed(1).replace(".", ",");
  const secao = document.getElementById("resultado");
  secao.classList.toggle("resultado--compra", compra);
  secao.classList.toggle("resultado--sem-compra", !compra);
  document.getElementById("resultado-classe").textContent = compra ? "Previsão: vai comprar" : "Previsão: não vai comprar";
  document.getElementById("barra-preenchimento").style.width = `${probabilidade * 100}%`;
  document.getElementById("barra-rotulo").setAttribute("aria-label", `Probabilidade de compra: ${percentual}%`);
  document.getElementById("resultado-probabilidade").textContent = `Probabilidade de compra: ${percentual}%`;
  document.getElementById("resultado-mensagem").textContent = mensagem;
  secao.hidden = false;
}

function exibirErro(texto) {
  const erro = document.getElementById("erro");
  erro.textContent = texto;
  erro.hidden = false;
}

function esconder(id) {
  document.getElementById(id).hidden = true;
}

function descreverErroValidacao(detalhes) {
  if (!Array.isArray(detalhes) || detalhes.length === 0) return "Dados inválidos.";
  return detalhes.map((item) => `${item.loc.at(-1)}: ${item.msg}`).join("; ");
}

async function prever(evento) {
  evento.preventDefault();
  esconder("resultado");
  esconder("erro");

  if (!formulario.checkValidity()) {
    exibirErro("Verifique os campos destacados: há valores fora da faixa permitida.");
    return;
  }

  botaoPrever.disabled = true;
  botaoPrever.textContent = "Calculando...";
  try {
    const resposta = await fetch(URL_API, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(montarSessao()),
    });
    const corpo = await resposta.json();
    if (!resposta.ok) {
      exibirErro(`A API recusou os dados. ${descreverErroValidacao(corpo)}`);
      return;
    }
    exibirResultado(corpo);
  } catch {
    exibirErro("Não foi possível conectar à API. Verifique se o back-end está rodando em http://127.0.0.1:5000.");
  } finally {
    botaoPrever.disabled = false;
    botaoPrever.textContent = "Prever intenção de compra";
  }
}

document.querySelectorAll(".botao-exemplo").forEach((botao) => {
  botao.addEventListener("click", () => preencherExemplo(botao.dataset.exemplo));
});
formulario.addEventListener("submit", prever);
