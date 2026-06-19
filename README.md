# File Transfer

Servidor local de transferência de arquivos via rede Wi-Fi. Permite enviar arquivos de qualquer dispositivo na rede (celular, tablet, notebook) para o computador sem cabos, aplicativos de terceiros ou internet.

> **Plataforma:** o projeto foi desenvolvido e testado em sistemas **Linux**, com foco em distribuições baseadas em Ubuntu com ambiente desktop GNOME. Componentes como o ícone da bandeja do sistema (AppIndicator), o script de inicialização e a configuração de DNS via dnsmasq dependem de recursos específicos do Linux. Adaptações seriam necessárias para rodar em Windows ou macOS.

---

## Como funciona

O servidor sobe uma página web acessível por qualquer dispositivo na mesma rede. O usuário abre o endereço no navegador, seleciona ou arrasta um arquivo e envia. O arquivo é salvo automaticamente na pasta `uploads/`.

O acesso é feito pelo endereço `http://arquivos.local:8000`, resolvido via DNS local configurado com dnsmasq.

---

## Estrutura do projeto

```
file-transfer/
├── templates/
│   └── index.html       # página de upload
├── static/
│   ├── css/style.css    # estilos
│   └── js/app.js        # lógica do frontend
├── uploads/             # arquivos recebidos
├── server.py            # servidor FastAPI
├── gui.py               # ícone da bandeja do sistema
├── launch.sh            # script de inicialização
├── dnsmasq.conf         # referência da configuração DNS
├── icon.png             # ícone do aplicativo
└── requirements.txt     # dependências Python
```

---

## Tecnologias

### Backend
- **Python 3.12** — linguagem principal
- **FastAPI** — framework web assíncrono para a API de upload
- **Uvicorn** — servidor ASGI que executa o FastAPI
- **python-multipart** — necessário para receber arquivos via formulário
- **aiofiles** — suporte a arquivos estáticos assíncronos

### Frontend
- **HTML5 / CSS3 / JavaScript puro** — sem frameworks, sem dependências externas
- Drag and drop nativo via API do navegador
- Upload com barra de progresso via `XMLHttpRequest`

### Sistema
- **dnsmasq** — servidor DNS leve que resolve `arquivos.local` para o IP da máquina, permitindo acesso pelo nome em vez do IP
- **AppIndicator (AyatanaAppIndicator3)** — ícone na bandeja do sistema GNOME para iniciar e parar o servidor
- **GTK3** — biblioteca gráfica usada pela interface da bandeja

---

## Instalação

**1. Instalar dependências:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**2. Criar o ícone na área de trabalho:**
```bash
./install.sh
```

O script verifica se o ícone já existe na área de trabalho. Caso exista, pergunta se deseja substituí-lo antes de prosseguir.

---

## Como rodar

**Via terminal:**
```bash
source .venv/bin/activate
python server.py
```

**Via área de trabalho:**
Clique duas vezes no ícone **File Transfer**. O servidor sobe automaticamente e um ícone aparece na barra superior do GNOME. Para parar, clique no ícone e selecione **Parar servidor**.

---

## Acesso pela rede

| Dispositivo | Endereço |
|---|---|
| Mesma máquina | `http://localhost:8000` |
| Rede local | `http://arquivos.local:8000` |

> O endereço `arquivos.local` requer que o roteador esteja configurado para usar esta máquina como DNS primário. Consulte `dnsmasq.conf` para referência da configuração.
>
> Caso o DNS não esteja configurado, o servidor continua funcionando normalmente pelo IP direto: `http://<IP-da-máquina>:8000`. Para descobrir o IP da máquina, execute `hostname -I` no terminal.

---

## Sobre o desenvolvimento

Este projeto foi desenvolvido com o auxílio do **Claude Code** (Anthropic), uma IA utilizada como ferramenta de apoio ao desenvolvimento. A proposta não foi apenas entregar um produto funcional, mas explorar um novo modelo de criação de software — onde o desenvolvedor conduz as decisões, define os requisitos e orienta o processo, enquanto a IA contribui com implementação, sugestões técnicas e resolução de problemas em tempo real.

Essa abordagem foi adotada intencionalmente como forma de aprimorar habilidades na criação de projetos com o uso de inteligência artificial, entendendo seus limites, possibilidades e como integrá-la de forma produtiva ao fluxo de trabalho de um desenvolvedor.
