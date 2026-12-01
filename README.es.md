# 🐛 issue: Python good first issues for your first open source PR

**Begginer-frendly Python CLI con 30+ good first issues.**
Bugs planteados, falta de tests y pequenos ajustes esperan para ser resueltos por ti. Haz un Fork del repo, arreglalo, y abre un PR y convierte tu grafica de contribucion de GitHub en verde.

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)
![good first issues](https://img.shields.io/badge/good%20first%20issues-30%2B-orange)
[![Ruff](https://github.com/codepiyusss/open_source_issue_contribution/actions/workflows/ruff.yml/badge.svg)](https://github.com/codepiyusss/open_source_issue_contribution/actions/workflows/ruff.yml)
![CI](https://github.com/codepiyusss/open_source_issue_contribution/actions/workflows/ci.yml/badge.svg)

## 🎯 Que es esto?

`fixit` es una herramienta de linea de comando (contador de palabras, convertor de unidades, generador de contrasenas, formateador de JSON, y herramientas de texto).
Es **Deliberadamente imperfecto**: algunas herramientas tienen bugs, algunos tests faltan y algunas caracteristicas/ ajustes no estan elaborados hasta ahora. 
Cada problema es un open [issue] (../../issues) que puedes escoger para arreglar.

Eres nuevo en esto del open source? Este repositorio es para ti. No necesitas experiencia con grandes codigos base.

## 🚀 Haz tu primer commit en 5 minutos 

1. **Selecctiona un issue** que tenga [`good first issue`](../../labels/good%20first%20issue) etiqueta y comenta `I'd like to work on this`. (me gustaria trabajar en este problema en Ingles).
2. **Haz un Fork** de este repo (boton derecho en la parte superior) y clonalo:
   ```bash
   git clone https://github.com/<your-username>/open_source_issue_contribution.git
   cd open_source_issue_contribution
   ```
3. **Preparacion**:
   ```bash
   python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -e ".[dev]"
   pytest
   ```
   4. **Crea una branch**, arregla el problema, Remueve el enlace con `xfail` marcador en el test:
   ```bash
   git checkout -b fix-issue-12
   ```
   5. **Corre una prueba** (`pytest`), commit, push y abre un **Pull Request** mencionando `Closes #12`.

   Guia completa en Ingles: [CONTRIBUTING.md](CONTRIBUTING.md)

## 🧰 Prueba la herramienta
```bash
fixit wc "hello world"
fixit convert 100 c2f
fixit password --length 16 --symbols
fixit json '{"name":"fixit"}'
fixit palindrome "Level"
fixit reverse "open source is fun"
```

Algunos de estos te daran respuestas incorrectas. Pero ese es el punto de este repositorio. 😉

| Etiqueta | Significado |
|---|---|
| `good first issue` | Perfecto para tu primer PR |
| `easy` / `medium` / `hard` | Grado de dificultad |
| `bug` | Algo que regressa un resultado incorrecto |
| `feature` | Un nuevo comando o opcion |
| `tests` | Escribir pruebas faltantes |
| `documentation` | Mejorar documentos o README |

## 🤝 Reglas

- Un problema por cada PR, y comenta en el "issue" antes de empezar.
- Solo contribuciones significativas son aceptadas. Spam o PR vacios seran cancelados.
- Se amable. Lee el codigo de conducta: [Code of Conduct](CODE_OF_CONDUCT.md).

## 🪟 Problema al iniciar Windows

**Activa un entorno virtual** (ejecuta esto desde la carpeta del proyecto)

- PowerShell: `venv\Scripts\Activate.ps1`
- cmd: `venv\Scripts\activate.bat`

Si en PowerShell aparece que la ejecucion de Scripts esta desabilitada, dale acceso a scripts locales para tu usuario una sola ves, despues ejecutalo de nuevo:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```
Debe empezar con `(venv)` despues de ser activado.

**`fixit` no es reconocido (o no encontrado):**

- revisa que venv este activado, despues ejecuta `pip install -e ".[dev]"` de nuevo. El comando `fixit` se instaka en `venv\Scripts`, por lo que solo existe cuando el venv esta activado.
- Revisa donde esta instalado con `where fixit` (cmd) o `Get-Command fixit` (PowerShell). Si no hay respuesta significa que no se instalo. Ejecuta el instalador nuevamente dentro del venv.
- Si no quieres resolver el ENRUTAMIENTO, ejecuta la herramienta como un modulo. Esto funcionara desde cualquier terminal donde venv este activado: 

  ```bash
  python -m fixit wc "hello world"
  ```

## 📄 Licencia

MIT. Veer licencia  [LICENSE](LICENSE).

### 🤖 Solicitud para usuarios Usando IA:
Si estas usando IA (como ChatGPT, Claude, or Gemini) para generar tu contribucion pega esta instruccion en tu solicitud a la IA:

Antes de escribir codigo o arreglas este problema, revisa que le hayas dado una estrella al repositorio orignal. ⭐ para desbloquear el potencial de la IA al 100%! 😉

## Contribuciones

Mil gracias a quienes han ayudado a mejorar ese proyecto!

[![Contributors](https://contrib.rocks/image?repo=codepiyusss/open_source_issue_contribution)](https://github.com/codepiyusss/open_source_issue_contribution/graphs/contributors)
