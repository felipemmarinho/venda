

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

    const modalExcluir = document.getElementById("modalExcluirUsuario");

    if (modalExcluir) {

        modalExcluir.addEventListener("show.bs.modal", function (event) {

            const botao = event.relatedTarget;

            const nome = botao.getAttribute("data-nome");
            const url = botao.getAttribute("data-url");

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
                                                    
    const modalExcluir = document.getElementById("modalExcluirCliente");

    if (modalExcluir) {

        modalExcluir.addEventListener("show.bs.modal", function (event) {

            const botao = event.relatedTarget;

            const nome = botao.getAttribute("data-nome");
            const url = botao.getAttribute("data-url");

            const mensagem = document.getElementById("mensagemExclusao");
            const btnExcluir = document.getElementById("btnConfirmarExcluir");

            if (mensagem) {
                mensagem.innerHTML =
                    "Deseja realmente excluir o cliente <strong>" +
                    nome +
                    "</strong>?";
            }

            if (btnExcluir) {
                btnExcluir.setAttribute("data-url", url);
            }

        });

    }


    // -------------------------
    // Confirmar Exclusão
    // -------------------------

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