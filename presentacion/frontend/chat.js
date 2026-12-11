"use strict";

const nombres = {
  institucion: "Institución",
  cursos: "Cursos",
  inscripciones: "Inscripciones",
  horarios: "Horarios",
  calendario: "Calendario",
  certificaciones: "Certificaciones",
  fuera_de_alcance: "Fuera de alcance",
};

function elemento(etiqueta, clase, texto = "") {
  const nodo = document.createElement(etiqueta);
  nodo.className = clase;
  nodo.textContent = texto;
  return nodo;
}

function iniciarChat(formulario) {
  const compartida = formulario.dataset.compartida === "true";
  const pregunta = document.querySelector("#pregunta");
  const enviar = document.querySelector("#enviar");
  const conversacion = document.querySelector("#conversacion");
  const sugerencias = document.querySelector("#sugerencias");

  function mostrarMensaje({ tipo, remitente, texto, estado, categoria, fuentes = [] }) {
    const mensaje = elemento("article", `mensaje mensaje-${tipo}`);
    const burbuja = elemento("div", "burbuja");

    if (estado) {
      const metadatos = elemento("div", "metadatos");
      metadatos.append(elemento("span", "estado", estado));
      if (categoria) metadatos.append(elemento("span", "categoria", categoria));
      burbuja.append(metadatos);
    }

    burbuja.append(elemento("p", "mensaje-texto", texto));

    if (fuentes.length) {
      const detalle = elemento("div", "fuentes");
      const lista = elemento("ul", "lista-fuentes");
      for (const fuente of fuentes) {
        lista.append(elemento("li", "fuente", nombres[fuente]));
      }
      detalle.append(elemento("span", "fuentes-etiqueta", "Fuentes"), lista);
      burbuja.append(detalle);
    }

    mensaje.append(elemento("p", "remitente", remitente), burbuja);
    conversacion.append(mensaje);
    conversacion.scrollTop = Math.min(
      mensaje.offsetTop - 17,
      conversacion.scrollHeight - conversacion.clientHeight,
    );
    return mensaje;
  }

  function actualizarCompositor() {
    const texto = pregunta.value.trim();
    const excedeLimite = Array.from(texto).length > 4000;
    pregunta.setCustomValidity(excedeLimite ? "Usá hasta 4.000 caracteres por pregunta." : "");
    enviar.disabled = pregunta.readOnly || !texto;
  }

  pregunta.addEventListener("input", actualizarCompositor);

  for (const ejemplo of sugerencias.querySelectorAll("button")) {
    ejemplo.addEventListener("click", () => {
      pregunta.value = ejemplo.firstElementChild.textContent;
      actualizarCompositor();
      pregunta.focus();
    });
  }

  pregunta.addEventListener("keydown", (evento) => {
    if (evento.key === "Enter" && !evento.shiftKey && !evento.isComposing) {
      evento.preventDefault();
      if (!enviar.disabled) formulario.requestSubmit();
    }
  });

  formulario.addEventListener("submit", async (evento) => {
    evento.preventDefault();
    const texto = pregunta.value.trim();
    if (pregunta.readOnly || !texto) return;

    pregunta.readOnly = true;
    pregunta.value = "";
    actualizarCompositor();
    pregunta.focus({ preventScroll: true });
    sugerencias.hidden = true;
    mostrarMensaje({ tipo: "usuario", remitente: "Vos", texto });
    const pendiente = mostrarMensaje({
      tipo: "pendiente",
      remitente: "Asistente FAQ",
      texto: compartida ? "Guardando tu consulta…" : "Consultando la documentación…",
    });

    let error = "No se pudo conectar con el chat. Comprobá que el servidor siga abierto y volvé a enviar la pregunta.";
    try {
      const respuesta = await fetch(compartida ? "/api/inbox" : "/api/consultas", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: texto }),
      });
      const datos = await respuesta.json();
      if (respuesta.ok && compartida) {
        pendiente.remove();
        mostrarMensaje({
          tipo: "resolved",
          remitente: "Centro Horizonte",
          texto: "Tu pregunta quedó guardada para el procesamiento por lotes.",
          estado: "Consulta recibida",
        });
        error = null;
      } else if (respuesta.ok) {
        const resuelta = datos.status === "resolved";
        pendiente.remove();
        mostrarMensaje({
          tipo: datos.status,
          remitente: "Asistente FAQ",
          texto: resuelta ? datos.answer : datos.reason,
          estado: resuelta ? "Resuelta" : "Requiere revisión",
          categoria: nombres[datos.category],
          fuentes: datos.sources,
        });
        error = null;
      } else if (typeof datos.error === "string") {
        error = datos.error;
      }
    } catch {
      // Se muestra el mensaje de conexión y se devuelve la pregunta al campo.
    } finally {
      pregunta.readOnly = false;
      if (error) {
        pendiente.remove();
        pregunta.value = texto;
        mostrarMensaje({ tipo: "error", remitente: "Asistente FAQ", texto: error, estado: "Error técnico" });
      }
      actualizarCompositor();
    }
  });

  actualizarCompositor();
}

function iniciarPanel(panel) {
  const boton = panel.querySelector("#procesar");
  const lista = panel.querySelector("#consultas");
  const estado = panel.querySelector("#estado-lotes");
  const formatoEjecucion = new Intl.DateTimeFormat("es-UY", {
    dateStyle: "medium",
    timeStyle: "medium",
    hourCycle: "h23",
  });
  let procesando = false;
  let solicitando = false;
  let disponible = false;
  let mensaje = "";
  let anterior;

  function mostrarEstado() {
    boton.disabled = !disponible || procesando || solicitando;
    boton.textContent = procesando || solicitando ? "Procesando…" : "Procesar por lotes";
    const texto = procesando || solicitando
      ? "El procesador está ejecutando los lotes."
      : mensaje || (disponible && !lista.children.length ? "Todavía no hay consultas recibidas." : "");
    if (estado.textContent !== texto) estado.textContent = texto;
  }

  function crearRegistro(consulta) {
    const estados = {
      pending: "Pendiente",
      resolved: "Resuelta",
      needs_review: "Requiere revisión",
      error: "Error técnico · se puede reintentar",
    };
    const registro = elemento("li", `consulta mensaje-${consulta.status}`);
    registro.append(
      elemento("span", "estado", estados[consulta.status]),
      elemento("p", "consulta-pregunta", consulta.question),
    );
    const resultado = consulta.answer || consulta.reason || consulta.error;
    if (resultado) registro.append(elemento("p", "consulta-resultado", resultado));
    if (consulta.sources.length) {
      const fuentes = consulta.sources.map((fuente) => nombres[fuente] || fuente).join(", ");
      registro.append(elemento("p", "consulta-fuentes", `Fuente: ${fuentes}`));
    }
    const ejecucion = new Date(consulta.updated_at ?? "");
    if (Number.isFinite(ejecucion.getTime())) {
      const detalle = elemento("p", "consulta-ejecucion", "Ejecutada: ");
      const fecha = elemento("time", "", formatoEjecucion.format(ejecucion));
      fecha.dateTime = consulta.updated_at;
      detalle.append(fecha);
      registro.append(detalle);
    }
    return registro;
  }

  async function actualizar() {
    try {
      const respuesta = await fetch("/api/lotes");
      const datos = await respuesta.json();
      if (!respuesta.ok) throw new Error(datos.error);
      disponible = true;
      procesando = datos.procesando;

      const consultas = JSON.stringify(datos.consultas);
      if (anterior !== consultas) {
        anterior = consultas;
        lista.replaceChildren(...datos.consultas.map(crearRegistro));
      }
      if (mensaje === "No se pudo actualizar el panel.") mensaje = "";
    } catch {
      disponible = false;
      procesando = false;
      mensaje = "No se pudo actualizar el panel.";
    } finally {
      mostrarEstado();
      setTimeout(actualizar, 1500);
    }
  }

  boton.addEventListener("click", async () => {
    solicitando = true;
    mostrarEstado();
    try {
      const respuesta = await fetch("/api/lotes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: "{}",
      });
      const datos = await respuesta.json();
      mensaje = respuesta.ok ? "Procesamiento finalizado." : datos.error;
    } catch {
      mensaje = "Se perdió la conexión con el procesador.";
    } finally {
      solicitando = false;
      mostrarEstado();
    }
  });

  actualizar();
}

const formulario = document.querySelector("#formulario");
if (formulario) iniciarChat(formulario);
const panel = document.querySelector("#panel-lotes");
if (panel) iniciarPanel(panel);

const carga = document.querySelector("#carga-zip");
if (carga) {
  const archivo = carga.querySelector("#archivo-zip");
  const boton = carga.querySelector("button");
  const estado = document.querySelector("#estado-carga");

  carga.addEventListener("submit", async (evento) => {
    evento.preventDefault();
    const zip = archivo.files[0];
    if (!zip || boton.disabled) return;

    boton.disabled = true;
    estado.textContent = "Cargando el ZIP…";
    try {
      const respuesta = await fetch("/cargar", {
        method: "POST",
        headers: { "Content-Type": "application/zip" },
        body: zip,
      });
      const datos = await respuesta.json();
      if (!respuesta.ok) {
        estado.textContent = datos.error;
        return;
      }
      const cambios = [];
      if (datos.base_reemplazada) cambios.push("Se reemplazó la base de conocimiento.");
      if (datos.consultas_cargadas) {
        cambios.push(`Se reemplazó el inbox. Archivos cargados: ${datos.consultas_cargadas}.`);
      }
      estado.textContent = cambios.join(" ") || "El ZIP no contenía archivos para reemplazar.";
      carga.reset();
    } catch {
      estado.textContent = "No se pudo completar la carga.";
    } finally {
      boton.disabled = false;
    }
  });
}
