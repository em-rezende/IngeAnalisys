# Subir esta versão (1.9.2) para o GitHub

Roteiro para atualizar <https://github.com/em-rezende/IngeAnalisys> com o
estado atual desta pasta. O que importa não é só o código: **o ZIP**
(`dist/IngeAnalisys.zip`) e o **SHA-256 dele na ficha**
(`catalog/ingeanalisys.toml`) têm de ser os mesmos no commit da tag.

## 0. Antes de qualquer coisa

```powershell
cd "D:\PROGRAMACAO\ARK-Z PLUGIN INGETRAZO\(---) Ingetrazo-igz-analisys - REVISAR PR ]"
python scripts/build_zip.py --update-catalog   # recompila o ZIP e grava versão + hash na ficha
python scripts/check_plugin.py                 # tem de terminar com "All checks passed."
certutil -hashfile dist\IngeAnalisys.zip SHA256
```

O hash que aparecer aqui tem de ser **o mesmo** de `sha256` em
`catalog/ingeanalisys.toml` e de `catalog.json` do catálogo (depois de
publicar). Valor atual desta versão:

```
ae9ae67ea69199602b8660811123043a3cecba6a1c56622fc921761bc007f8c7
```

> `dist/` está no `.gitignore`, com a exceção `!dist/IngeAnalisys.zip` — o ZIP
> é versionado de propósito (é o arquivo que o catálogo baixa pela URL
> `raw.githubusercontent.com/em-rezende/IngeAnalisys/v1.9.2/dist/IngeAnalisys.zip`).
> Confirme no `git status` que ele **não** ficou ignorado.

## 1. Opção A — pelo navegador (sem Git)

É o caminho que já foi usado antes neste repositório.

1. Abra <https://github.com/em-rezende/IngeAnalisys> (branch `main`).
2. **Add file ▸ Upload files** e arraste os arquivos alterados, mantendo as
   pastas (arraste as pastas, não só os arquivos de dentro):
   - `README.md`, `README_es.md`, `README_ptBR.md`, `CREDITS.md`,
     `CHANGELOG.md`, `Manual.md`, `SUBIR_GITHUB.md`
   - `catalog/ingeanalisys.toml`
   - `IngeAnalisys/__init__.py`  ← só a docstring mudou (créditos)
   - `dist/IngeAnalisys.zip`     ← **o ZIP recompilado**
3. `Commit changes…` com uma mensagem, por exemplo:
   `Docs 1.9.2: créditos (issue #2), READMEs e Manual coerentes com o código; ZIP recompilado`.
4. Crie a **tag** no commit que acabou de fazer:
   **Releases ▸ Draft a new release** ▸ *Choose a tag* ▸ digite `v1.9.2` ▸
   *Create new tag* ▸ *Publish release*. (A tag basta para o `raw` funcionar;
   a release sem arquivos anexados também serve.)
5. Confira: abra
   `https://raw.githubusercontent.com/em-rezende/IngeAnalisys/v1.9.2/dist/IngeAnalisys.zip`
   e compare o SHA-256 com o do passo 0.

## 2. Opção B — com Git

A pasta de trabalho **não** tem `.git` hoje; o repositório do GitHub tem
histórico (a versão antiga do código). Para não perder esse histórico, adote o
`main` remoto *sem* mexer nos arquivos locais:

```powershell
cd "D:\PROGRAMACAO\ARK-Z PLUGIN INGETRAZO\(---) Ingetrazo-igz-analisys - REVISAR PR ]"

# 1) identidade do Git (só se ainda não estiver configurada)
git config --global user.name  "Ezequiel M. Rezende"
git config --global user.email "SEU_ID+em-rezende@users.noreply.github.com"

# 2) ligar esta pasta ao repositório existente
git init -b main
git remote add origin https://github.com/em-rezende/IngeAnalisys.git
git fetch origin
git reset --mixed origin/main       # histórico remoto como HEAD; arquivos locais intactos

# 3) revisar o que vai mudar
git status
git diff --stat

# 4) commit, tag e push
git add -A
git commit -m "Docs 1.9.2: creditos (issue #2), READMEs e Manual coerentes com o codigo; ZIP recompilado"
git tag -a v1.9.2 -m "1.9.2"
git push origin main --tags
```

Se `git reset --mixed origin/main` reclamar (alguma versão antiga de Git), use
`git reset origin/main`. Nada do que está nesta pasta é perdido: `--mixed`
mexe no índice e no `HEAD`, não nos arquivos.

## 3. Publicar a ficha no catálogo (`ingetrazo-extensions`)

**Feito em 2026-12-29:** PR
[#713](https://github.com/ingelibre/ingetrazo-extensions/pull/713) — branch
`ingeanalisys-1.9.2` do fork `em-rezende/ingetrazo-extensions-igz-sunpath`,
com `extensions/ingeanalisys.toml` e `screenshots/ingeanalisys.jpg`. A
verificação automática passou; falta a leitura/aprovação de um mantenedor (a
partir daí o robô publica as próximas versões sozinho, por causa do
`author_url = em-rezende`).

Numa versão futura, o caminho é o mesmo:

1. Em <https://github.com/ingelibre/ingetrazo-extensions>:
   **Add file ▸ Create new file** em `extensions/` com o nome
   `ingeanalisys.toml` e cole o conteúdo de `catalog/ingeanalisys.toml`
   (se a ficha já existir, use o lápis **Edit this file** e troque só
   `version`, `download`, `sha256` e o que mais tiver mudado).
2. Suba `screenshots/ingeanalisys.jpg` para `screenshots/` daquele repositório
   (gerado por `python scripts/make_screenshot.py`, abaixo de 600 KB).
3. **Propose changes ▸ Create pull request**.
4. Se a PR só mexer nesta ficha e na captura, e vier da conta que está em
   `author_url` (`em-rezende`), o robô do catálogo publica sozinho quando a
   verificação passa limpa; se não, um mantenedor aprova.

Observação: o catálogo oficial já tem a ficha `analisis_sitio`, de
jufegofoto-cell (que, segundo o `LEEME_ACTUALIZAR.md` dela, a partir da 1.10.0
ficou sem «Mapa base y contexto (OSM)» e sem «Masas»). A nossa ficha é a
`ingeanalisys`; se quiser diferenciar na lista, mude `[name]` / `[summary]`
(por exemplo «Análise de Sítio (fork IngeAnalisys)»).
