let last = null;

function openItem(url, carpeta) {
    if (carpeta === "True") {
        window.location.href = "/ver/" + url;
        return;
    }

    // Abrir el visor lateral (usar clase 'visible' que usamos en las plantillas)
    document.getElementById("visor").classList.add("visible");
    document.getElementById("visor-frame").src = "/visor/" + url;
}

function openMenu(e, url, esCarpeta) {
    e.preventDefault();
    last = { url, esCarpeta: esCarpeta === "True" };

    const menu = document.getElementById("context-menu");
    const descargar = document.getElementById("context-menu-descargar");
    descargar.classList.toggle("disabled", last.esCarpeta);

    menu.style.left = e.pageX + "px";
    menu.style.top = e.pageY + "px";
    menu.style.display = "block";

    document.addEventListener("click", () => menu.style.display = "none");
}

function descargarSeleccion() {
    if (!last || last.esCarpeta) return;
    window.open(`/archivo/${last.url}?download=1`, "_blank");
}
