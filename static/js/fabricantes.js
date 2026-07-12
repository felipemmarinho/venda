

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
                                                    
    const modalExcluir_fabricante = document.getElementById("modalExcluirfabricante");

    if (modalExcluir_fabricante) {

        modalExcluir_fabricante.addEventListener("show.bs.modal", function (event) {

            const botao_fabricante = event.relatedTarget;

            const nome = botao_fabricante.getAttribute("data-nome");
            const url = botao_fabricante.getAttribute("data-url");

            const mensagem = document.getElementById("mensagemExclusao");
            const btnExcluir = document.getElementById("btnConfirmarExcluir");

            if (mensagem) {
                mensagem.innerHTML =
                    "Deseja realmente excluir o usuário <strong>" +
                    nome +
                    "</strong>?";
            }

            if (btnExcluir) {
                btnExcluir.setAttribute("data-url", url);
            }

        });

    }                                                    


    const btnConfirmarExcluir = document.getElementById("btnConfirmarExcluir");

    if (btnConfirmarExcluir) {

        btnConfirmarExcluir.addEventListener("click", function () {

            const url = this.getAttribute("data-url");

            if (url) {
                window.location.href = url;
            }

        });

    }

});