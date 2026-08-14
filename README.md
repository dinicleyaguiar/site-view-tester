# Pageview Lab

Laboratório local para estudar como um contador de pageviews funciona.

## 1. Instalação

No PowerShell:

```powershell
py -m pip install -r requirements.txt
py -m playwright install chromium
```

## 2. Iniciar o contador

```powershell
py app.py
```

Abra no navegador:

```text
http://127.0.0.1:5000
```

Cada carregamento registra um pageview no SQLite.

## 3. Executar o gerador de teste

Em outro PowerShell:

```powershell
py generator.py
```

Por padrão, ele executa 20 carregamentos.

Você pode alterar no arquivo:

```python
TOTAL = 20
INTERVALO = 0.5
```

## API

Total de visualizações:

```text
GET /api/stats
```

Registrar uma visualização:

```text
POST /api/pageview
```

Zerar o laboratório:

```text
POST /api/reset
```

Os dados ficam em:

```text
views.db
```
