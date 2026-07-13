

function mostraCadastro() {

    const cadastro = document.getElementById("id_cadastro");
    const procura = document.getElementById("id_procura");

    if (cadastro) cadastro.classList.remove("d-none");
    if (procura) procura.classList.add("d-none");

}

function mostraProcura() {

    const cadastro = document.getElementById("id_cadastro");
    const procura = document.getElementById("id_procura");

    if (procura) procura.classList.remove("d-none");
    if (cadastro) cadastro.classList.add("d-none");

}


// ===============================
// EVENTOS DA PÁGINA
// ===============================

document.addEventListener("DOMContentLoaded", function () {

    // -------------------------
    // Botão Localizar
    // -------------------------

    const btnLocalizar = document.getElementById("btn-localizar");

    if (btnLocalizar) {
        btnLocalizar.addEventListener("click", mostraProcura);
    }


    // -------------------------
    // Botão Retornar
    // -------------------------

    const btnRetornar = document.getElementById("id_retornar");

    if (btnRetornar) {
        btnRetornar.addEventListener("click", mostraCadastro);
    }


    // -------------------------
    // Modal de Exclusão
    // -------------------------

   const modal_Excluir_produto = document.getElementById("modalExcluirproduto");

    if (modal_Excluir_produto) {

        modal_Excluir_produto.addEventListener("show.bs.modal", function (event) {

            const botao_produto = event.relatedTarget;

            const nome = botao_produto.getAttribute("data-nome");
            const url = botao_produto.getAttribute("data-url");

            const mensagem_produto = document.getElementById("mensagemExclusao");
            const btnExcluir_produto = document.getElementById("btnConfirmarExcluir");

            if (mensagem_produto) {
                mensagem_produto.innerHTML =
                    "Deseja realmente excluir o cliente <strong>" +
                    nome +
                    "</strong>?";
            }

            if (btnExcluir_cliente) {
                btnExcluir_produto.setAttribute("data-url", url);
            }

        });

    }


    // -------------------------
    // Confirmar Exclusão
    // -------------------------

    const btnConfirmarExcluir_cliente = document.getElementById("btnConfirmarExcluir");

    if (btnConfirmarExcluir_cliente) {

        btnConfirmarExcluir_cliente.addEventListener("click", function () {

            const url = this.getAttribute("data-url");

            if (url) {
                window.location.href = url;
            }

        });

    }

});