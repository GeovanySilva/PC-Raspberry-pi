let seleccionado = null;

function select(nombre) {
    seleccionado = nombre;
}

async function nuevaCarpeta(ruta) {
    const nombre = prompt("Nombre de la carpeta:");
    if (!nombre) return;

    await fetch("/api/nueva_carpeta", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ruta, nombre})
    });

    location.reload();
}

async function borrar(ruta) {
    if (!confirm("¿Borrar?")) return;

    await fetch("/api/borrar", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ruta})
    });

    location.reload();
}

async function renombrar(ruta) {
    const nuevo = prompt("Nuevo nombre:");
    if (!nuevo) return;

    await fetch("/api/renombrar", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ruta, nuevo})
    });

    location.reload();
}

async function copiar(ruta) {
    await fetch("/api/copiar", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ruta, destino: ""})
    });
}

async function pegar(ruta) {
    await fetch("/api/pegar", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({destino: ruta})
    });

    location.reload();
}

async function cortar(ruta, destino) {
    await fetch("/api/cortar", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ruta, destino})
    });

    location.reload();
}
